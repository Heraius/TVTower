'TVTower Personal Edition - automated stress test mode
'
'Started via command line, e.g.:
'  TVTower -stresstest -stresstest-days=365 -stresstest-reload=10 -stresstest-seed=1234
'
'Options:
'  -stresstest              enable the mode (start new game, all 4 players AI)
'  -stresstest-days=N       quit after N game days (default 365)
'  -stresstest-reload=N     save and reload the game every N days (0 = never, default 10)
'  -stresstest-seed=N       randomizer base for the new game (default 1)
'  -stresstest-load=FILE    load this savegame instead of starting a new game
'                          (-stresstest-days then counts from the loaded day)
'  -stresstest-saveonly     only save every N days (no reload), like autosave
'  -stresstest-speed=N      world time factor (default: DEV_AI_GAME_SPEED from DEV.xml)
'  -stresstest-objcount     write live object counts per type after start/each load
'  -stresstest-economy      write economy measurements (daily finances per player,
'                          ad contracts, ad spots, productions, broadcasts) to
'                          "logfiles/stresstest_*.csv" - measurement only
'  -noaithreads             run AI without threads (diagnostics, see BUG-001)
'
'Writes one CSV line per game day to "logfiles/stresstest.csv".
'This file is included by main.bmx and only active if "-stresstest" is given.

Type TStressTest
	Global enabled:Int = False
	Global targetDays:Int = 365
	Global reloadEveryDays:Int = 10
	Global seed:Int = 1
	Global speed:Int = -1
	Global loadFile:String = ""
	Global saveOnly:Int = False
	Global objCount:Int = False
	'Personal Edition (EXT-001 Handout 03): economy measurement
	Global economy:Int = False
	Global economyListenersRegistered:Int = False
	Global financeStream:TStream
	Global contractStream:TStream
	Global spotStream:TStream
	Global productionStream:TStream
	Global broadcastStream:TStream

	Const PHASE_WAIT_MENU:Int = 0
	Const PHASE_WAIT_RUNNING:Int = 1
	Const PHASE_RUNNING:Int = 2
	Const PHASE_SAVING:Int = 3
	Const PHASE_FINISHED:Int = 4
	Global phase:Int = PHASE_WAIT_MENU

	Global menuReadyMillis:Long = 0
	Global lastLoggedDay:Int = -1
	Global startDay:Int = 0
	Global startMillis:Long
	Global lastDayMillis:Long
	Global saveURI:String
	Global saveCount:Int
	Global loadCount:Int
	Global lastSaveSize:Long = 0
	Global logStream:TStream


	Function ParseArgs()
		For Local arg:String = EachIn AppArgs
			Local a:String = arg.ToLower()
			If a = "-stresstest"
				enabled = True
			ElseIf a = "-stresstest-objcount"
				objCount = True
				'must be enabled before objects get created
				CountObjectInstances = True
			ElseIf a = "-stresstest-economy"
				economy = True
			ElseIf a = "-stresstest-saveonly"
				saveOnly = True
			ElseIf a = "-noaithreads"
				THREADED_AI_DISABLED = True
			ElseIf a.StartsWith("-stresstest-days=")
				targetDays = Max(1, Int(a[17..]))
			ElseIf a.StartsWith("-stresstest-reload=")
				reloadEveryDays = Max(0, Int(a[19..]))
			ElseIf a.StartsWith("-stresstest-seed=")
				seed = Int(a[17..])
			ElseIf a.StartsWith("-stresstest-load=")
				loadFile = arg[17..]
			ElseIf a.StartsWith("-stresstest-speed=")
				speed = Max(1, Int(a[18..]))
			EndIf
		Next
		If enabled
			TLogger.Log("StressTest", "Enabled. days=" + targetDays + " reload=" + reloadEveryDays + " seed=" + seed + " speed=" + speed + " aiThreads=" + (Not THREADED_AI_DISABLED), LOG_INFO)
		EndIf
	End Function


	Function Log(phaseText:String, note:String = "")
		If Not logStream
			CreateDir("logfiles")
			logStream = WriteStream("utf8::logfiles/stresstest.csv")
			If Not logStream Then Return
			logStream.WriteLine("realSeconds;dayRun;gameDate;event;gcMemKB;processRssKB;peakRssKB;secondsForDay;saves;loads;lastSaveKB;note")
		EndIf

		Local now:Long = MilliSecs()
		Local line:String = ((now - startMillis) / 1000) + ";"
		line :+ GetWorldTime().GetDaysRun() + ";"
		line :+ GetWorldTime().GetFormattedDate(GetWorldTime().GetTimeGone(), "y-m-d h:i") + ";"
		line :+ phaseText + ";"
		line :+ (GCMemAlloced() / 1024) + ";"
		line :+ GetProcessRssKB() + ";"
		line :+ GetProcessPeakRssKB() + ";"
		line :+ ((now - lastDayMillis) / 1000.0) + ";"
		line :+ saveCount + ";" + loadCount + ";" + (lastSaveSize / 1024) + ";"
		line :+ note
		'Personal Edition (BUG-001c): time the main thread waited for the
		'game state lock since the last log line
		line :+ " lockWaitMs=" + TAIBase._gameStateLockWaitMillis + " lockWaits=" + TAIBase._gameStateLockWaits + " lockMaxWaitMs=" + TAIBase._gameStateLockMaxWaitMillis
		TAIBase._gameStateLockWaitMillis = 0
		TAIBase._gameStateLockWaits = 0
		TAIBase._gameStateLockMaxWaitMillis = 0
		logStream.WriteLine(line)
		logStream.Flush()
		'also mirror to console so a crash log contains the last state
		Print "[STRESSTEST] " + line
	End Function


	Function GetProcessRssKB:Long()
		?linux
		Local f:TStream = ReadFile("/proc/self/statm")
		If f
			Local parts:String[] = f.ReadLine().Split(" ")
			f.Close()
			If parts.length > 1 Then Return Long(parts[1]) * 4 'pages of 4 KB
		EndIf
		?
		Return -1
	End Function


	'highest memory use of the process so far (Linux: VmHWM)
	Function GetProcessPeakRssKB:Long()
		?linux
		Local f:TStream = ReadFile("/proc/self/status")
		If f
			'/proc files report size 0, so Eof() is unreliable - read a fixed number of lines
			For Local i:Int = 0 Until 80
				Local l:String = f.ReadLine()
				If l.StartsWith("VmHWM:")
					f.Close()
					Return Long(l[6..].Replace("kB","").Trim())
				EndIf
			Next
			f.Close()
		EndIf
		?
		Return -1
	End Function


	'BUG-003 analysis: count live objects per type (after a full collection)
	Function WriteObjectCounts(tag:String)
		If Not objCount Then Return
		For Local i:Int = 0 Until 3
			GCCollect()
			TMainThreadFinalizers.Process()
		Next
		Local size:Int = 4096 * 256
		Local buf:Byte Ptr = MemAlloc(Size_T(size))
		.DumpObjectCounts(buf, size, 0)
		Local txt:String = String.FromCString(buf)
		MemFree(buf)
		Local f:TStream = WriteStream("utf8::logfiles/objcount_" + StringHelper.RSetChar(GetWorldTime().GetDaysRun(), 4, "0") + "_" + tag + ".txt")
		If f
			f.WriteString(txt)
			f.Close()
		EndIf
	End Function


	Function EnsureTestConditions()
		'no ingame help windows (they pause the game)
		IngameHelpWindowCollection.showHelp = False
		'no regular autosaves interfering with our own save/load cycle
		GameConfig.autoSaveIntervalHours = 0

		'player 1 is controlled by the AI too
		Local p1:TPlayer = GetPlayer(1)
		If p1 And (Not p1.IsLocalAI() Or Not p1.playerAI)
			TDebugScreenPage_Misc.Dev_SetPlayerAI(1, True)
		EndIf
		TAiBase.AiRunning = True

		Local timeFactor:Int = speed
		If timeFactor <= 0 Then timeFactor = GameRules.devConfig.GetInt(New TLowerString.Create("DEV_AI_GAME_SPEED"), 1000)
		GetGame().SetGameSpeed(timeFactor)
	End Function


	'called once per update cycle from the main loop
	Function Update()
		If Not enabled Then Return

		Select phase
			Case PHASE_WAIT_MENU
				'wait until all (deferred) resources are loaded - like a
				'human who sees the menu and then clicks "start"
				If GetGame().gamestate <> TGame.STATE_MAINMENU Or Not RURC.FinishedLoading()
					menuReadyMillis = 0
					Return
				EndIf
				If menuReadyMillis = 0 Then menuReadyMillis = MilliSecs()
				If MilliSecs() - menuReadyMillis > 3000
					startMillis = MilliSecs()
					lastDayMillis = startMillis
					If loadFile
						ScreenMainMenu.PrepareGameObject()
						If Not TSaveGame.Load(loadFile, "", False, False)
							TLogger.Log("StressTest", "Could not load savegame ~q" + loadFile + "~q", LOG_ERROR)
							TApp.ExitApp = True
						EndIf
					Else
						ScreenMainMenu.PrepareGameObject()
						'same as the "start game" button in the settings screen
						GetGame().mission = Null
						GameRules.devConfig = GameRules.devConfigBackup.Copy()
						GetGame().SetRandomizerBase(seed)
						GetGame().SetGamestate(TGame.STATE_PREPAREGAMESTART)
					EndIf
					phase = PHASE_WAIT_RUNNING
				EndIf

			Case PHASE_WAIT_RUNNING
				If GetGame().gamestate = TGame.STATE_RUNNING
					EnsureTestConditions()
					startDay = GetWorldTime().GetDaysRun()
					RegisterEconomyListeners()
					Log("start", "seed=" + seed + " aiThreads=" + (Not THREADED_AI_DISABLED) + " loaded=" + loadFile)
					WriteObjectCounts("start")
					lastLoggedDay = GetWorldTime().GetDaysRun()
					lastDayMillis = MilliSecs()
					phase = PHASE_RUNNING
				EndIf

			Case PHASE_RUNNING
				If GetGame().gamestate <> TGame.STATE_RUNNING Then Return

				'keep the game from being paused by help windows
				If App.IsPausedBy(TApp.PAUSED_BY_INGAMEHELP | TApp.PAUSED_BY_MODALWINDOW)
					App.SetPausedBy(TApp.PAUSED_BY_INGAMEHELP | TApp.PAUSED_BY_MODALWINDOW, False)
					Log("unpause", "help/modal window paused the game")
				EndIf

				Local day:Int = GetWorldTime().GetDaysRun()
				If day <> lastLoggedDay
					lastLoggedDay = day
					Log("day")
					LogEconomyDay(GetWorldTime().GetDay() - 1)
					lastDayMillis = MilliSecs()

					If day - startDay >= targetDays
						LogEconomyLicences()
						Log("finished", "target of " + targetDays + " days reached")
						phase = PHASE_FINISHED
						TApp.ExitApp = True
					ElseIf reloadEveryDays > 0 And day Mod reloadEveryDays = 0
						saveURI = "savegames/stresstest-day" + StringHelper.RSetChar(day, 4, "0") + "." + GameConfig.GetSavegameExtension()
						TSaveGame.PrepareAutoSave(saveURI)
						phase = PHASE_SAVING
					EndIf
				EndIf

			Case PHASE_SAVING
				'the main loop saves as soon as "toSaveNow" is set
				If Not TSaveGame.toSaveNow
					saveCount :+ 1
					lastSaveSize = FileSize(saveURI)
					Log("saved", saveURI)
					If saveOnly
						'nothing more to do
					ElseIf TSaveGame.Load(saveURI, "", False, False)
						loadCount :+ 1
						EnsureTestConditions()
						Log("loaded", saveURI)
						WriteObjectCounts("loaded")
					Else
						Log("loadfailed", saveURI)
					EndIf
					lastDayMillis = MilliSecs()
					phase = PHASE_RUNNING
				EndIf
		End Select
	End Function

	'=== ECONOMY MEASUREMENT (EXT-001 Handout 03) ===
	'only writes files, never changes game values

	Function OpenEconomyCSV:TStream(fileName:String, header:String)
		CreateDir("logfiles")
		Local s:TStream = WriteStream("utf8::logfiles/" + fileName)
		If s Then s.WriteLine(header)
		Return s
	End Function


	Function CSVText:String(s:String)
		Return s.Replace(";", ",").Replace("~n", " ")
	End Function


	Function RegisterEconomyListeners()
		If Not economy Or economyListenersRegistered Then Return
		economyListenersRegistered = True
		EventManager.registerListenerFunction(GameEventKeys.AdContract_OnFinish, onEconomyAdContract)
		EventManager.registerListenerFunction(GameEventKeys.AdContract_OnFail, onEconomyAdContract)
		EventManager.registerListenerFunction(GameEventKeys.Broadcast_Advertisement_BeginBroadcasting, onEconomyAdSpot)
		EventManager.registerListenerFunction(GameEventKeys.Production_Finalize, onEconomyProduction)
		EventManager.registerListenerFunction(GameEventKeys.Broadcast_Programme_FinishBroadcasting, onEconomyBroadcast)
	End Function


	'all licences of all players at the end of the run
	Function LogEconomyLicences()
		If Not economy Then Return
		Local s:TStream = OpenEconomyCSV("stresstest_licences.csv", "day;player;receivers;licenceID;title;genre;blocks;isCustomProduction;isEpisode;subLicences;timesBroadcasted;broadcastLimit;qualityRaw;quality;topicality;maxTopicality;price;sellPrice;tradeable")
		If Not s Then Return
		For Local playerID:Int = 1 To 4
			Local pc:TPlayerProgrammeCollection = GetPlayerProgrammeCollection(playerID)
			If Not pc Then Continue
			For Local l:TProgrammeLicence = EachIn pc.GetProgrammeLicences()
				Local line:String = GetWorldTime().GetDay() + ";" + playerID + ";" + GetStationMap(playerID).GetReceivers() + ";"
				line :+ l.GetID() + ";" + CSVText(l.GetTitle()) + ";" + l.GetGenre() + ";" + l.GetBlocks() + ";" + l.IsCustomProduction() + ";" + l.IsEpisode() + ";" + l.GetSubLicenceCount() + ";"
				line :+ l.GetTimesBroadcasted(playerID) + ";" + l.GetBroadcastLimit() + ";" + l.GetQualityRaw() + ";" + l.GetQuality() + ";" + l.GetTopicality() + ";" + l.GetMaxTopicality() + ";"
				line :+ l.GetPrice(playerID) + ";" + l.GetSellPrice(playerID) + ";" + l.IsTradeable()
				s.WriteLine(line)
			Next
		Next
		s.Close()
	End Function


	'one line per player for the given (finished) day
	Function LogEconomyDay(day:Int)
		If Not economy Then Return
		If Not financeStream
			financeStream = OpenEconomyCSV("stresstest_finance.csv", "day;player;money;credit;receivers;population;image;programmeLicences;customProductions;adContracts;scripts;productionConcepts;income_ads;income_callerRevenue;income_sponsorshipRevenue;income_programmeLicences;income_scripts;income_stations;income_misc;income_grantedBenefits;income_balanceInterest;income_creditTaken;income_total;expense_programmeLicences;expense_stations;expense_scripts;expense_productionstuff;expense_penalty;expense_rent;expense_news;expense_newsagencies;expense_stationfees;expense_misc;expense_creditInterest;expense_drawingCreditInterest;expense_creditRepayed;expense_total")
			If Not financeStream Then Return
		EndIf

		For Local playerID:Int = 1 To 4
			Local f:TPlayerFinance = GetPlayerFinance(playerID, day)
			Local pc:TPlayerProgrammeCollection = GetPlayerProgrammeCollection(playerID)
			If Not f Or Not pc Then Continue

			Local customProductions:Int = 0
			For Local l:TProgrammeLicence = EachIn pc.GetProgrammeLicences()
				If l.IsCustomProduction() Then customProductions :+ 1
			Next

			Local line:String = day + ";" + playerID + ";" + f.money + ";" + f.credit + ";"
			line :+ GetStationMap(playerID).GetReceivers() + ";" + GetStationMapCollection().GetPopulation() + ";"
			line :+ GetPublicImage(playerID).GetAverageImage() + ";"
			line :+ pc.GetProgrammeLicenceCount() + ";" + customProductions + ";" + pc.GetAdContractCount() + ";" + pc.GetScriptCount() + ";" + pc.GetProductionConceptCount() + ";"
			line :+ f.income_ads + ";" + f.income_callerRevenue + ";" + f.income_sponsorshipRevenue + ";" + f.income_programmeLicences + ";" + f.income_scripts + ";" + f.income_stations + ";" + f.income_misc + ";" + f.income_granted_benefits + ";" + f.income_balanceInterest + ";" + f.income_creditTaken + ";" + f.income_total + ";"
			line :+ f.expense_programmeLicences + ";" + f.expense_stations + ";" + f.expense_scripts + ";" + f.expense_productionstuff + ";" + f.expense_penalty + ";" + f.expense_rent + ";" + f.expense_news + ";" + f.expense_newsagencies + ";" + f.expense_stationfees + ";" + f.expense_misc + ";" + f.expense_creditInterest + ";" + f.expense_drawingCreditInterest + ";" + f.expense_creditRepayed + ";" + f.expense_total
			financeStream.WriteLine(line)
		Next
		financeStream.Flush()
	End Function


	Function onEconomyAdContract:Int(triggerEvent:TEventBase)
		Local contract:TAdContract = TAdContract(triggerEvent.GetSender())
		If Not contract Or contract.owner <= 0 Then Return False
		If Not contractStream
			contractStream = OpenEconomyCSV("stresstest_contracts.csv", "day;player;receivers;result;contractID;title;spots;spotsSent;minAudience;totalMinAudience;targetGroup;genre;profit;penalty;daysToFinish;daySigned;fixedPrice;infomercialProfit")
			If Not contractStream Then Return False
		EndIf

		Local result:String = "finished"
		If triggerEvent.GetEventKey() = GameEventKeys.AdContract_OnFail Then result = "failed"
		Local owner:Int = contract.owner

		Local line:String = GetWorldTime().GetDay() + ";" + owner + ";" + GetStationMap(owner).GetReceivers() + ";" + result + ";"
		line :+ contract.GetID() + ";" + CSVText(contract.GetTitle()) + ";"
		line :+ contract.GetSpotCount() + ";" + contract.GetSpotsSent() + ";" + contract.GetMinAudience(owner) + ";" + contract.GetTotalMinAudienceForPlayer(owner) + ";"
		line :+ contract.GetLimitedToTargetGroup() + ";" + contract.GetLimitedToProgrammeGenre() + ";"
		line :+ contract.GetProfit(owner) + ";" + contract.GetPenalty(owner) + ";" + contract.GetDaysToFinish() + ";" + contract.daySigned + ";"
		line :+ contract.base.fixedPrice + ";" + contract.GetInfomercialProfit(owner)
		contractStream.WriteLine(line)
		contractStream.Flush()
		Return True
	End Function


	'every ad spot: success state and the programme it followed
	Function onEconomyAdSpot:Int(triggerEvent:TEventBase)
		Local ad:TAdvertisement = TAdvertisement(triggerEvent.GetSender())
		If Not ad Or Not ad.contract Or ad.owner <= 0 Then Return False
		If Not spotStream
			spotStream = OpenEconomyCSV("stresstest_spots.csv", "day;hour;player;contractID;state;audience;programmeLicenceID;programmeIsCustomProduction")
			If Not spotStream Then Return False
		EndIf

		Local data:TData = triggerEvent.GetData()
		Local audience:Int = -1
		Local audienceResult:TAudienceResult = TAudienceResult(data.Get("audienceData"))
		If audienceResult And audienceResult.Audience Then audience = Int(audienceResult.Audience.GetTotalSum())
		Local licenceID:Int = -1
		Local custom:Int = 0
		Local programme:TProgramme = TProgramme(GetBroadcastManager().GetCurrentProgrammeBroadcastMaterial(ad.owner))
		If programme And programme.licence
			licenceID = programme.licence.GetID()
			custom = programme.licence.IsCustomProduction()
		EndIf

		spotStream.WriteLine(data.GetInt("day") + ";" + data.GetInt("hour") + ";" + ad.owner + ";" + ad.contract.GetID() + ";" + ad.state + ";" + audience + ";" + licenceID + ";" + custom)
		Return True
	End Function


	Function onEconomyProduction:Int(triggerEvent:TEventBase)
		Local production:TProduction = TProduction(triggerEvent.GetSender())
		If Not production Or Not production.productionConcept Then Return False
		Local concept:TProductionConcept = production.productionConcept
		Local licence:TProgrammeLicence = TProgrammeLicence(triggerEvent.GetData().Get("programmelicence"))
		If Not productionStream
			productionStream = OpenEconomyCSV("stresstest_productions.csv", "day;player;receivers;licenceID;title;genre;blocks;isEpisode;isLive;scriptPrice;castCost;productionCost;totalCost;productionHours;focusPoints;scriptOutcome;scriptReview;scriptSpeed;scriptPotential;outcome;review;speed;quality;licencePrice;broadcastLimit")
			If Not productionStream Then Return False
		EndIf

		Local owner:Int = concept.owner
		Local line:String = GetWorldTime().GetDay() + ";" + owner + ";"
		If owner > 0 Then line :+ GetStationMap(owner).GetReceivers()
		line :+ ";"
		If licence
			line :+ licence.GetID() + ";" + CSVText(licence.GetTitle()) + ";" + licence.GetGenre() + ";" + licence.GetBlocks() + ";" + (licence.licenceType = TVTProgrammeLicenceType.EPISODE) + ";"
		Else
			line :+ ";;;;;"
		EndIf
		line :+ concept.script.IsLive() + ";" + concept.script.GetPrice() + ";"
		line :+ concept.GetCastCost() + ";" + concept.GetProductionCost() + ";" + concept.GetTotalCost() + ";"
		line :+ ((production.endTime - production.startTime) / TWorldTime.HOURLENGTH) + ";" + concept.GetEffectiveFocusPoints() + ";"
		line :+ concept.script.GetOutcome() + ";" + concept.script.GetReview() + ";" + concept.script.GetSpeed() + ";" + concept.script.GetPotential() + ";"
		If licence And licence.data
			line :+ licence.data.GetOutcome() + ";" + licence.data.GetReview() + ";" + licence.data.GetSpeed() + ";" + licence.GetQuality() + ";" + licence.GetPrice(owner) + ";" + licence.GetBroadcastLimit()
		Else
			line :+ ";;;;;"
		EndIf
		productionStream.WriteLine(line)
		productionStream.Flush()
		Return True
	End Function


	'every finished programme broadcast (per programme, not per block)
	Function onEconomyBroadcast:Int(triggerEvent:TEventBase)
		Local programme:TProgramme = TProgramme(triggerEvent.GetSender())
		If Not programme Or Not programme.licence Or programme.owner <= 0 Then Return False
		If Not broadcastStream
			broadcastStream = OpenEconomyCSV("stresstest_broadcasts.csv", "day;hour;player;receivers;licenceID;title;genre;blocks;isCustomProduction;timesBroadcasted;broadcastLimit;quality;qualityRaw;topicality;maxTopicality;sellPrice;audience;quotePercent;wholeMarketPercent;outcomeTV")
			If Not broadcastStream Then Return False
		EndIf

		Local data:TData = triggerEvent.GetData()
		Local audienceResult:TAudienceResult = TAudienceResult(data.Get("audienceData"))
		Local licence:TProgrammeLicence = programme.licence
		Local owner:Int = programme.owner

		Local line:String = data.GetInt("day") + ";" + data.GetInt("hour") + ";" + owner + ";" + GetStationMap(owner).GetReceivers() + ";"
		line :+ licence.GetID() + ";" + CSVText(licence.GetTitle()) + ";" + licence.GetGenre() + ";" + licence.GetBlocks() + ";" + licence.IsCustomProduction() + ";"
		line :+ licence.GetTimesBroadcasted(owner) + ";" + licence.GetBroadcastLimit() + ";" + licence.GetQuality() + ";" + licence.GetQualityRaw() + ";" + licence.GetTopicality() + ";" + licence.GetMaxTopicality() + ";" + licence.GetSellPrice(owner) + ";"
		If audienceResult And audienceResult.Audience
			line :+ Int(audienceResult.Audience.GetTotalSum()) + ";" + audienceResult.GetAudienceQuotePercentage() + ";" + audienceResult.GetWholeMarketAudienceQuotePercentage() + ";"
		Else
			line :+ ";;;"
		EndIf
		If programme.data Then line :+ programme.data.GetOutcomeTV()
		broadcastStream.WriteLine(line)
		Return True
	End Function
End Type
