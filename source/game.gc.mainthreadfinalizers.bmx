SuperStrict
'TVTower Personal Edition - BUG-001 (heap corruption / random crashes)
'
'Problem (verified with gdb, see project/BUG_TRACKER.md):
'The Boehm garbage collector runs object finalizers ("Method Delete()")
'in whatever thread happens to trigger a collection. TVTower runs each AI
'player in its own thread. When an AI thread allocates memory, pending
'finalizers of e.g. TSDLRenderImageFrame run in that AI thread and call
'SDL_DestroyTexture()/SDL_FreeSurface() while the main thread renders.
'SDL is not thread safe -> heap corruption ("double free or corruption",
'"corrupted double-linked list") and crashes at random times.
'
'Fix: switch the collector to "finalize on demand". Finalizers are then
'only queued by the collector and executed by the main thread, which calls
'TMainThreadFinalizers.Process() once per update cycle.
'
'Command line "-gcfinalizers-anythread" restores the original behaviour
'(for comparison tests only).

Extern
	Function GC_set_finalize_on_demand(value:Int)
	Function GC_invoke_finalizers:Int()
End Extern

Type TMainThreadFinalizers
	Global enabled:Int = False
	Global processedTotal:Long = 0

	Function Enable()
		For Local arg:String = EachIn AppArgs
			If arg.ToLower() = "-gcfinalizers-anythread" Then Return
		Next
		GC_set_finalize_on_demand(1)
		enabled = True
	End Function

	'must only be called from the main thread
	Function Process:Int()
		If Not enabled Then Return 0
		Local count:Int = GC_invoke_finalizers()
		processedTotal :+ count
		Return count
	End Function
End Type
