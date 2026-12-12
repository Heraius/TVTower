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
					lastDayMillis = MilliSecs()

					If day - startDay >= targetDays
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
End Type
