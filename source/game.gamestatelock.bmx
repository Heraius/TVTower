SuperStrict
'TVTower Personal Edition - BUG-001c
'Shared switch for the central game state lock (see TAiBase in
'game.ai.base.bmx). Kept in its own small module so that low level
'modules (programme licences, station map) can check it without
'importing the AI code.

Type TGameStateLock
	'True: AI threads only run while holding the game state lock, so
	'main thread and AI threads never execute game code at the same time.
	'Disabled via command line "-noaigamestatelock".
	Global enabled:Int = True

	'Code running in an AI thread may build shared caches itself if
	'the lock is active (the main thread cannot run at the same time).
	Function AIThreadMayBuildCaches:Int()
		Return enabled
	End Function
End Type
