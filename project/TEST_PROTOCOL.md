# TEST_PROTOCOL.md

## Stresstest-Modus (Branch `experiment/stresstest`)

Start über die Kommandozeile, unter Windows per `TVTower_Stresstest.bat`:

| Option | Bedeutung |
|---|---|
| `-stresstest` | neues Spiel automatisch starten, alle 4 Spieler KI |
| `-stresstest-days=N` | nach N Spieltagen beenden (Standard 365) |
| `-stresstest-reload=N` | alle N Tage speichern + neu laden (0 = nie, Standard 10) |
| `-stresstest-saveonly` | nur speichern, nicht neu laden (wie Autosave) |
| `-stresstest-seed=N` | Zufallsstartwert der Spielwelt (Standard 1) |
| `-stresstest-speed=N` | Spieltempo (Standard: `DEV_AI_GAME_SPEED` = 1000) |
| `-stresstest-load=DATEI` | Spielstand laden statt neu starten |
| `-noaithreads` | KI ohne Threads (nur Diagnose, siehe T-02) |

Ausgabe: `logfiles/stresstest.csv`, eine Zeile pro Spieltag und Speicher-/Ladevorgang. Gemessen werden: Echtzeit, Spieltag, Datum, Spielobjekt-Speicher (GC), Prozessspeicher (RSS), Spitzenwert (nur Linux) und Spielstandgröße.

**Einschränkung [V]:** Die KI rechnet in Echtzeit-Sekunden. Bei Tempo 8000 trifft sie pro Spieltag etwa halb so viele Entscheidungen wie bei Tempo 1000, gemessen an den KI-Logzeilen. Für die Absturzsuche ist das akzeptabel, für Balancing-Aussagen nicht.

Zeitmaßstab: 1 Spieltag ≈ 11 s Echtzeit bei Tempo 8000; 120 Spieltage ≈ 10 Spieljahre (1985 → 1995).

## Testumgebung
Claude-Cloud, Linux x64, 2 Kerne, BlitzMax NG 1.03.4.11, virtueller Bildschirm (Xvfb, Software-OpenGL). Windows ist noch nicht getestet.

## Ergebnisse 12.12.2026

| ID | Lauf | Ergebnis |
|---|---|---|
| T-01 | Seed 1, KI-Threads an, 120 Tage, alle 10 Tage speichern+laden | **kein Absturz**, 11 Zyklen. Speicher 1,35 → 1,98 GB |
| T-02 | wie T-01, `-noaithreads` | Absturz Tag 50 beim Laden: „FindEngine(): engine not found“ → siehe BUG-004 |
| T-03 | Spielstand Tag 110 aus T-01 in frischem Prozess | GC 251–269 MB statt 486–492 MB, RSS 1,22 statt 2,00 GB bei gleichem Spielstand → **Speicherleck nachgewiesen** |
| T-04 | Seed 1, 60 Tage, ohne Neuladen | GC 215 → 266 MB, RSS 0,57 → 0,67 GB, normales Wachstum |
| T-05 | Seed 1, 20 Tage, alle 2 Tage speichern+laden | GC 216 → 415 MB, RSS 0,57 → 1,66 GB, Zuwachs mit jedem Laden |
| T-06 | Seed 1, 20 Tage, alle 2 Tage nur speichern | GC stabil (~286 MB); RSS springt beim 1. Speichern um +0,7 GB, danach ca. +5 MB je Speichern |
| T-07 | Spitze beim Speichern: Tag 2 vs. Tag 110 | 1,25 GB vs. 1,29 GB, wächst kaum mit dem Spielstand |
| T-08 | Seed 1 + 2, 60 Tage, mit BUG-002a-Korrektur | REMOVESCRIPT-Fehler: **0**. Beide Läufe brachen aber ab (Tag 51/37) mit Heap-Korruption (`corrupted double-linked list`, `malloc_consolidate(): invalid chunk size`) → BUG-001a |
| T-09 | Gegenprobe: Version von heute Mittag (ohne jede Korrektur), Seed 2, unter gdb | Absturz Tag 2, `double free or corruption` → **Fehler liegt im Originalcode**, nicht an der Korrektur |
| T-10 | Unter gdb mit Funktionsnamen, Originalcode, Seed 2/3 | Absturz Tag 1 (KI-Thread: GC-Finalizer → `SDL_FreeSurface`) und Tag 55 (Hauptthread: `SDL_FreeSurface` auf beschädigtem Speicher) |
| T-11 | Nur GC-Korrektur (BUG-001a), gdb, Seed 2 | SDL-Fehler weg; Absturz Tag 30 **beim Speichern** in `TPersist.SerializeObject` → BUG-001b |
| T-12 | GC-Korrektur + KI-Halt beim Speichern (BUG-001a+b), gdb, Seed 2 und 3, 70 Tage, alle 10 Tage speichern+laden | **beide ohne Absturz**, je 6 Zyklen, 0 REMOVESCRIPT-Fehler. KI-Halt dauert 3–9 ms |

**Bewertung T-09 bis T-12 [V]:** Unter gleichen Bedingungen (gdb, ASLR aus) stürzte der Originalcode 4 von 4 Mal ab (Tag 1, 2, 12, 55), die korrigierte Fassung 0 von 2 Mal in je 70 Tagen. Die Stichprobe ist klein. Das ist eine deutliche Verbesserung, **kein Beweis völliger Absturzfreiheit**. Unter Windows (DirectX) ist noch nichts getestet.

### Werkzeug: Abstürze mit Funktionsnamen
Release-Builds entfernen die Funktionsnamen (`post.bmk` → `strip`). Mit `bmk makeapp -v ...` erscheint im Log der `g++ ... ld.tmp`-Linkbefehl. Wiederholt man ihn mit anderem `-o`, entsteht dieselbe Version **mit** Namen. Testlauf unter gdb: `GDB=1 BIN=<datei> project/scripts/stresstest_linux.sh ...`. Hinweis: Die BlitzMax-Option `-gdb` erzeugte eine Version, die beim Start abstürzt, daher nicht benutzen.

In allen Läufen T-01 bis T-06 trat die Meldung „REMOVESCRIPT(): Trying to remove script not in player possession anymore“ auf, 7–17 Mal je Lauf. Das ist BUG-002a.

## Ergebnisse 12.12.2026 (abends) – Eigenproduktion / Besetzung

| ID | Lauf | Ergebnis |
|---|---|---|
| T-13 | **Debug-Build** (prüft jeden Listen- und Objektzugriff), alle Korrekturen, Seed 2, 60 Tage, alle 10 Tage speichern+laden | kein Absturz, **keine einzige Laufzeitfehlermeldung im BlitzMax-Code**. 119 Drehs, 4 Live-Drehs. Nebenbefunde: 1 Lua-Fehler im KI-Skript (`nan` nil, Zeile 2250, abgefangen), 3× „TPLAYERPROGRAMMEPLAN.REMOVEOBJECT: programmedDay/Hour invalid“ |
| T-14 | wie T-13, Seed 3 | kein Absturz, keine Laufzeitfehler, 95 Drehs |

**Abdeckung [V]:** Die KI-Spieler durchlaufen Produktionskonzept, automatische Besetzung (`TProgrammeProducer.ChooseCast` → `SetCast`), Kostenberechnung, Vorproduktion, Dreh, Live-Dreh (auch mit Unterbrechung laufender Produktionen), Produktionsabschluss, Erfahrungsgewinn und Laien-Aufstieg (`UpgradeInsignificantToCelebrity`).

**Nicht abgedeckt [V]:** die **Besetzungsoberfläche** des menschlichen Spielers (`game.screen.supermarket.production.bmx`: Auswahlliste, Filter, Drag & Drop, Tauschen, Rechtsklick-Entfernen, Datenblatt beim Überfahren, Wechsel zwischen Konzepten mit Übernahme der Besetzung). Die KI benutzt diese Oberfläche nie.

## Ergebnisse 12.12.2026 (spät) – Fabians Spielstand „Universal Studio“ (v0.8.3.2, Spieltag 19, 08/1986)

| ID | Lauf | Ergebnis |
|---|---|---|
| T-15 | Alle bisherigen Korrekturen, Fabians Spielstand, Spieler 1 als KI | Abbruch Tag 25: `No free slot` → BUG-002b |
| T-16 | + Korrektur BUG-002b, gdb, 100 Tage, alle 10 Tage speichern+laden | kein „No free slot“ mehr. 71 Spieltage, 207 Drehs, 6 Live-Drehs, 8 Ladezyklen. Dann SIGSEGV in `SetRenderImage` (Tag 90, nach dem Laden) → BUG-001c |

## Ergebnisse 12./13.12.2026 (Nacht) – Spielzustands-Sperre und BUG-005

| ID | Lauf | Ergebnis |
|---|---|---|
| T-17 | gdb-Haltepunkte auf 17 SDL-Grafikfunktionen (nur außerhalb des Hauptthreads), alle Korrekturen bis BUG-002b, Seed 2, 28 Tage, 5 Ladezyklen | **0 Treffer**. Positivkontrolle mit `-gcfinalizers-anythread`: 10 Treffer → BUG-001a vollständig behoben, keine weiteren Grafikzugriffe aus KI-Threads |
| T-18 | Fabians Spielstand, Sperre v1, gdb | Abbruch Tag 59: `FillScoresFromString: Invalid serialized string ""` → BUG-005 (auch Ursache des SIGSEGV an Tag 90 in T-16) |
| T-19 | Sperre v1 ohne Fairness, 6 Tage | KI erhält nur ~2/3 Rechenzeit (4.017 vs. 6.067 Logzeilen) |
| T-20 | Sperre v2 mit Fairness | **Verklemmung** an Tag 2: KI-Thread wartet in `_GetLicencesGUID` auf den Hauptthread → behoben (Cache-Aufbau unter Sperre erlaubt) |
| T-21 | Sperre v3, 6 Tage | KI-Arbeit wie ohne Sperre (6.048 vs. 6.067), keine Verklemmung |
| T-22 | Sperre v4, Seed 2, gdb, 120 Tage, 11 Ladezyklen | **kein Absturz** (gleiche Konfiguration stürzte ohne Sperre an Tag 1, 2, 12, 30 ab) |
| T-23 | alle Korrekturen inkl. BUG-005, Fabians Spielstand, gdb, 120 Tage (Tag 19 → 139, 08/1986 → 08/1996), 12 Ladezyklen | **kein Absturz**, 345 Drehs, 17 Live-Drehs |
| T-24 | wie T-23, Seed 3, 120 Tage, 11 Ladezyklen | **kein Absturz**, 293 Drehs, 9 Live-Drehs |
| T-25 | Sperre v5 (nur bei anstehender Aufgabe, ein Ereignis pro Sperre), 1 Spieltag Tempo 1000 | Wartezeit Hauptthread 13,2 s → **1,5 s** pro Spieltag, längste Einzelwartezeit 110 → **57 ms**, KI-Arbeit unverändert |
| T-26 | **Endstand v5** (alle Korrekturen), gdb: Fabians Spielstand 120 Tage (Tag 19 → 139) und Seed 2 120 Tage, je 11–12 Ladezyklen | **beide ohne Absturz** |

## Windows-Build (13.12.2026)
- `TVTower_Win64.exe` per Cross-Kompilierung unter Linux erzeugt (siehe `BUILD_SETUP.md`). PE32+ x86-64 GUI, braucht nur Windows-System-DLLs.
- **[V]** Alle Korrekturen enthalten (Textprüfung der .exe: `-stresstest`, `-noaigamestatelock`, `-gcfinalizers-anythread`, „No free slot: “-Diagnose, „Saving: AI threads halted“).
- **Nicht getestet:** Ausführung unter Windows (Wine stürzt in der Claude-Umgebung beim Start ab). → erster Test durch Fabian.
