# BUG_TRACKER.md

Legende: **[V]** am Code/Issue verifiziert · **[H]** Hypothese, unbewiesen

## Quelle: offizieller Issue-Tracker (Suche am 12.12.2026)
56 Issues zu Absturz/Crash/Segfault gefunden. Davon für uns relevant:

| Issue | Status | Thema | Bezug |
|---|---|---|---|
| #1320 | **offen** | Multithreading: gleichzeitige Änderungen an Datenlisten → Segfault | BUG-001 |
| #1311 | **offen** | KI-Spiel hängt beim Autosave | BUG-001 |
| #1466 | **offen** | Absturz beim Aufruf eines bestimmten Tages im Programmplaner (v0.8.4) | BUG-001 |
| #709 | **offen** | Absturz `SetAudienceResult` mit 0 Blöcken (Sendeausfall) | BUG-001 |
| #1356 | geschlossen | Hard crash weit in der Zukunft (Jahr 2060) bei Produktionsende: „parentScript not existing“ | BUG-001 + 002 |
| #1330 | geschlossen | Absturz beim automatischen Zurückgeben eines Drehbuchs (Owner = -1) | BUG-002 |
| #1254 | geschlossen | Absturz bei KI-Bankrott mit unfertigem Serien-Drehbuch (Spieltag 201) | BUG-002 |
| #1413/#1417 | geschlossen | Reproduzierbarer Absturz / ungültige Lua-Objekte beim Laden | Spielstand |
| #1022 | geschlossen | Absturz beim Blättern in Serien mit >15 Folgen | BUG-002 |
| #672 | geschlossen | Absturz bei 9-teiliger Serie, Folge 9 | BUG-002 |

## BUG-001 – Late-Game-Abstürze
- **[V]** Jede KI läuft in einem eigenen Thread und greift auf dieselben Spielobjekte zu wie das Hauptprogramm (`game.ai.base.bmx:294`). Das offene Issue #1320 dokumentiert genau dadurch entstehende Segfaults.
- **[H]** Stärkster Kandidat: Mit wachsender Datenmenge im Late Game steigt die Wahrscheinlichkeit, dass KI-Thread und Hauptthread gleichzeitig dieselbe Liste ändern → zufällige, schwer reproduzierbare Abstürze.
- **[V]** Prüfwerkzeug vorhanden: `THREADED_AI_DISABLED`. Test-Idee: gleicher Langzeitlauf mit und ohne Threads – verschwinden die Abstürze ohne Threads, ist die Ursache eingegrenzt.
- **[V]** #1466: Log zeigt `RemoveBrokenObjects()` mit Tag 23826, danach „Getötet“ (Prozess vom Betriebssystem beendet).
- **[H]** „Getötet“ unter Linux deutet oft auf Speichermangel (OOM) hin – zu prüfen.
- **[V]** Programmplan-Arrays werden alte Tage abgeschnitten (`game.player.programmeplan.bmx:294 ff.`) → kein offensichtliches Wachstum hier.

## BUG-002 – Abstürze bei Eigenproduktionen
- **[V]** Das Spiel bricht an mehreren Stellen **absichtlich** ab (`Throw`), wenn Produktionsdaten inkonsistent sind:
  - `game.production.bmx:791` – Folge ohne Eltern-Drehbuch (#1356)
  - `game.production.bmx:810` – Eltern-Lizenz nicht erzeugbar
  - `game.production.bmx:1002`, `:1071` – Serien-/Episodenzuordnung widersprüchlich
  - `game.roomhandler.studio.bmx:826` – kein freier Studio-Slot
  - `game.programmeproducer.bmx:151`, `:268`
- **[V]** Insgesamt 46 solcher Abbruchstellen im Spielcode (ohne Bibliotheken).
- **[H]** Diese Stellen sind meist *Symptome*: Die eigentliche Ursache liegt früher (Drehbuch verliert Besitzer, Serie und Episoden geraten auseinander). Die Abbrüche selbst zu entfernen wäre Verschleierung (Regel 7) – Ziel ist, die Ursache zu finden.
- **[V]** #1254 ist im aktuellen Code abgesichert (`game.player.programmecollection.bmx:821–833`).

## Gemeinsame Ursache BUG-001/002?
Nicht belegt. Mögliche Verbindung **[H]**: Die KI produziert ebenfalls Serien – ein Thread-Konflikt während einer KI-Produktion würde in beiden Kategorien auftauchen.

## Ergebnisse Stresstest 12.12.2026 (Details: `TEST_PROTOCOL.md`)

### BUG-001a – Grafik wird im KI-Thread freigegeben (Heap-Korruption) → KORRIGIERT
- **[V] Ursache (gdb-Backtrace):** Die Speicherbereinigung (Boehm-GC) führt Destruktoren in dem Thread aus, der gerade eine Sammlung auslöst, häufig ein KI-Thread (z. B. aus `lua_tobbstring`). Dabei gibt `TSDLRenderImageFrame.Delete()` SDL-Texturen und -Surfaces frei, während der Hauptthread zeichnet. SDL ist nicht threadsicher → `double free or corruption` → zufällige Abstürze, auch deutlich später an ganz anderer Stelle.
- **Korrektur:** Branch `fix/gc-finalizers-main-thread`, neue Datei `source/game.gc.mainthreadfinalizers.bmx`. Der GC läuft im Modus „finalize on demand“, der Hauptthread arbeitet die Finalizer einmal pro Update ab. Das ist reiner Spielcode, BlitzMax bleibt unverändert. Vergleichsschalter: `-gcfinalizers-anythread`.
- **[H]** Unter Windows/DirectX 11 dürfte das genauso oder schlimmer wirken, weil das Freigeben von D3D-Ressourcen außerhalb des Render-Threads ebenfalls unzulässig ist. Sehr wahrscheinlich ein Hauptgrund für „zufällige Late-Game-Abstürze“: Je länger gespielt wird, desto mehr Bilder werden erzeugt und wieder verworfen.

### BUG-001b – KI ändert Daten während des Speicherns → KORRIGIERT
- **[V] Ursache:** `TGame.onSaveGameBeginSave` wartete nur auf leere KI-Warteschlangen. Die KI entnimmt ein Ereignis aber zuerst und bearbeitet es danach, ist also weiter aktiv. Absturz in `TPersist.SerializeObject` per gdb belegt. Passt zu den offenen Upstream-Issues #1320 und vermutlich #1311.
- **Korrektur:** Branch `fix/ai-halt-during-save`: `TAiBase.HaltThreads()` bzw. `ReleaseThreads()`, Speichern wartet, bis jeder KI-Thread seinen Schritt beendet hat (gemessen 3–9 ms, Abbruch nach 10 s).
- **Offen [H]:** Beim **Laden** könnte es eine ähnliche Lücke geben, denn die alten KI-Threads laufen eventuell noch, während neue Daten eingelesen werden. Noch nicht untersucht.

### BUG-001 – Gesamtstand
- **[V]** Der Thread-Verdacht ist **bestätigt**, in zwei konkreten Formen: BUG-001a und BUG-001b. Ein früher Lauf über 120 Tage ohne Absturz war Glück, denn die Fehler treten zufällig auf.
- **[V]** Beim Speichern/Laden entstehen zwei Speichereffekte, siehe BUG-003.

### BUG-002a – Serienfolge wird mit ungültigem Besitzer entfernt → KORRIGIERT
- **[V] Ursache:** In `TProduction` (Abschluss der Produktion, `game.production.bmx` ≈ Z. 592) wurde zuerst das Serien-Drehbuch entfernt. `GiveBackToScriptPool()` setzt dabei den Besitzer **aller Folgen** auf `OWNER_NOBODY` (`TScriptBase.SetOwner` vererbt an Unterdrehbücher). Das anschließende Entfernen der letzten Folge lief daher mit Besitzer -1.
- **[V] Folge heute:** Fehlermeldung im Log, 7–17× je Lauf. Ein Absturz bleibt aus, weil eine Sicherheitsabfrage greift. Dieselbe Konstellation war früher der Absturz #1330.
- **Korrektur:** Branch `fix/series-script-removal-order`: erst die Folge, dann die Serie entfernen. **[V]** `IsProduced()` der Serie bleibt dabei unverändert, weil `usedInProgrammeID` beim Zurückgeben nicht zurückgesetzt wird.
- Test: T-08.

### BUG-002b – Spielabbruch „No free slot“ bei Serien mit mehr als 8 Folgen → KORRIGIERT
- **[V] Reproduziert mit Fabians Spielstand** „Universal Studio“ (v0.8.3.2, 03.09.2025): Serie „Ein Mammutwerk – Die Trümmerfrauen von Kassel 1942-1955“ mit 11 Folgen, 8 Konzepte vorhanden (Maximum `maxProductionConceptsPerScript` = 8). Folge 9 → `Throw "No free slot"` in `RoomHandler_Studio.CreateProductionConcept` → Spielende.
- **[V] Ursache:** `CanCreateProductionConcept()` zählt bei einer Folge nur deren eigene Konzepte, die Studio-Plätze teilen sich aber alle Folgen der Serie (`GetNextStudioSlotByScript`). Die KI (`game.ai.bmx` ≈ Z. 1775) legt für **jede** Folge ein Konzept an, solange die Prüfung „erlaubt“ sagt.
- **[V]** Der Weg des menschlichen Spielers ist abgesichert, denn der Studio-Dialog prüft mit dem Serien-Drehbuch. **Jeder Computergegner mit einer Serie von mehr als 8 Folgen konnte aber das ganze Spiel beenden.**
- **Korrektur:** Branch `fix/series-concept-limit`: `CanCreateProductionConcept()` verlangt zusätzlich `GetNextStudioSlotByScript() >= 0`. Damit stimmen beide Prüfungen immer überein.
- Test T-16: Fabians Spielstand läuft danach 71 statt 6 Spieltage, ohne „No free slot“.

### BUG-001c – gleichzeitige Datenänderung durch KI-Threads → KORRIGIERT (Prüfung läuft)
- **[V]** Der SIGSEGV an Tag 90 (T-16) war eine **Folge von BUG-005**: Das Spiel brach per `Throw` ab und stürzte beim Herunterfahren noch einmal ab.
- **[V]** Mit gdb-Haltepunkten auf allen SDL-Grafikfunktionen geprüft: Nach der BUG-001a-Korrektur gibt es **keinen** Grafikaufruf mehr außerhalb des Hauptthreads (0 Treffer in 28 Tagen; Positivkontrolle mit altem Verhalten: 10 Treffer).
- **[V] Grundproblem:** KI-Threads verändern Spieldaten gleichzeitig mit dem Hauptthread, ohne gemeinsame Absicherung. Die Originalentwickler kannten das und haben Einzel-Notlösungen eingebaut (`_GetLicencesGUID` wartet auf den Hauptthread, `_GetAllAntennasLayer` wirft einen Fehler).
- **Korrektur:** Branch `fix/ai-gamestate-lock` (baut auf `fix/ai-halt-during-save` auf), neue Datei `source/game.gamestatelock.bmx`:
  - zentrale Sperre `TAiBase._gameStateMutex`: Der Hauptthread hält sie während Update und Render, ein KI-Thread während jedes Arbeitsschritts. Die KI rechnet weiter in eigenen Threads, ändert aber nie gleichzeitig.
  - `TAiBase.WaitForAI()`: Wo der Hauptthread auf die KI wartet (Speichern, KI stoppen, `DEV_SYNC_AI_ON_TIME`), gibt er die Sperre frei, sonst gäbe es eine Verklemmung.
  - Fairness: Wartende KI-Threads bekommen Vortritt. Ohne das bekam die KI nur etwa 2/3 ihrer Rechenzeit.
  - Mit aktiver Sperre bauen KI-Threads die Zwischenspeicher selbst. Das vorherige Warten auf den Hauptthread verklemmte nachweislich im Test.
  - `TAiBase.Stop`: 10 s statt 500 ms bis zum Abkoppeln eines Threads, sonst blieben Geister-KIs auf ausgetauschten Daten aktiv.
  - Vergleichsschalter `-noaigamestatelock`.
- **[V] Messung:** KI-Arbeit unverändert (6.048 vs. 6.067 Logzeilen in 6 Tagen), Spieltempo unverändert. Der Hauptthread wartet im Schnitt ca. 3 ms je Wartevorgang, **in Einzelfällen bis ~0,7 s** (lange KI-Denkschritte) → mögliches kurzes Ruckeln, im Windows-Test von Fabian beurteilen.

### BUG-005 – Spielabbruch bei Sportspiel ohne Tore (0:0) → KORRIGIERT
- **[V]** `TNewsEventSportMatch.GetMatchScore()` wirft `"FillScoresFromString: Invalid serialized string"`, wenn der gespeicherte Spielverlauf leer ist. Das ist bei jedem Spiel ohne Tore der Fall (Tore je Team zufällig 0–8, häufig 0). Ausgelöst z. B. beim Bericht mit Halbzeitstand (Fußball, Eishockey).
- **[V]** Zweimal mit Fabians Spielstand reproduziert (Tag 59 und Tag 90).
- **Korrektur:** Branch `fix/sports-zero-score`: Ein leerer Spielverlauf ist gültig und bedeutet „keine Tore“.

### Fabians Spielinstallation v0.8.3.2 (geprüft 12.12.2026)
- **[V]** Geänderte Datenbank (`database_people.xml`, `database_programmes.xml`, `database_roles.xml`): XML gültig, UTF-8, **alle Kennungen, Verweise und Werte identisch** mit dem Original, nur Namen/Titel getauscht (Originalnamen → Hauptfeld, Fantasienamen → `…_fake`, vom Spiel ignoriert). **Keine Absturzursache.**
- **[V]** `config/DEV.xml`: `DEV_KEYS` auf FALSE, harmlos.
- **[V]** Keine Absturzberichte vorhanden: Das Spiel überschreibt `logfiles/` bei jedem Start, und das letzte Log (08.11.2025) zeigt eine normale Sitzung.
- **[V]** Fabians Spielstand lädt in der aktuellen Version (Kompatibilitätsmodus).

### BUG-003 – Speicherleck beim Laden eines Spielstands (NEU)
- **[V]** Jedes Laden lässt ca. 10–30 MB Spielobjekte zurück, der Prozessspeicher wächst dauerhaft. Nach 11 Ladevorgängen: +220 MB Spielobjekte, +0,8 GB Prozessspeicher gegenüber einem frisch gestarteten Prozess mit identischem Spielstand.
- **[V]** Speichern allein: Spielobjekte stabil, der Prozessspeicher springt einmalig um ca. 0,7 GB (Arbeitspuffer) und bleibt so hoch.
- **[H]** Wer im Late Game oft lädt (z. B. nach Fehlentscheidungen), sammelt über eine Sitzung Speicher an. Eine **32-Bit-Version** (Win32-Startdateien existieren) wäre auf rund 2 GB begrenzt und würde dadurch deutlich früher abstürzen. → Bei Fabian klären, welche Version er spielt.
- **[H]** Mögliche Ursache: Alte Spielobjekte bleiben nach dem Laden über Ereignis-Listener oder Registries erreichbar. Noch nicht untersucht.
- **[V] 12.12. spät:** Die Objektzählung je Typ (`-stresstest-objcount`, BlitzMax `CountObjectInstances`) ist für die Analyse zu langsam: Das Laden dauerte über 7 Minuten statt ca. 6 s. → abgebrochen.
- **Bewertung:** Kein Absturzgrund in der 64-Bit-Version (ca. +25 MB je Ladevorgang). **Zurückgestellt**, bis die Absturzprüfung abgeschlossen ist.

### BUG-004 – Absturz beim Laden im Diagnosemodus `-noaithreads` (NEU, niedrige Priorität)
- **[V]** „FindEngine(): engine not found“ direkt nach dem Laden, nur mit `-noaithreads`.
- **[H]** Ein Problem des Diagnosemodus: Ohne Threads werden KI-Ereignisse sofort ausgeführt, und ein Aufruf erreicht danach noch die alte, bereits entfernte Lua-Engine. Im normalen Spiel (Threads an) ist der Fehler bisher nicht aufgetreten. Für Vergleichsläufe ohne Threads vorerst `-stresstest-reload=0` verwenden.

### BUG-002 – Prüfung Eigenproduktion / Besetzung (12.12.2026 abends)
- **[V]** Debug-Läufe T-13/T-14: Der Produktions- und Besetzungscode der KI läuft über 2×60 Tage ohne einen einzigen ungültigen Zugriff.
- **[V]** Bekannte Besetzungs-Abstürze im Upstream sind behoben und in unserem Stand enthalten: #153 (Segfault bei Laienauswahl, 2020), #796 (Division durch 0 mit Tab-Taste beim Überfahren einer Person, 2023), #965 (Einfrieren beim Tauschen von Darstellern, 2023), #1449 (Segfault im Supermarkt, behoben 10/2026), #1467 (Grenzprüfung `GetCastGroup`, behoben 10/2026).
- **[V]** Geprüft, kein Fehler: Laien-Liste mit leeren Plätzen (`EachIn` überspringt `Null`, per Testprogramm bestätigt); Aufstieg Laie → Prominenter behält dasselbe Objekt; Personenlisten und Ereigniswarteschlange sind mit Mutex geschützt; Rollenliste eines Drehbuchs ändert sich nach dem Erstellen nicht mehr.
- **[H]** Fabians frühe Abstürze beim Besetzen könnten (a) aus einer älteren Spielversion vor diesen Upstream-Korrekturen stammen und/oder (b) Folgen von BUG-001a sein: Die Besetzungsoberfläche erzeugt und verwirft viele Grafikobjekte, deren Freigabe im KI-Thread den Speicher beschädigt, und der Absturz zeigt sich dann im Supermarkt. Nicht belegt.
- **Offen:** Die Besetzungsoberfläche selbst ist ungetestet → Test mit Debug-Build auf Fabians PC (Besetzung gezielt durchspielen) oder automatischer Oberflächentest.

### OBS-001 – „Quote fühlt sich schlechter an“ (Fabian, 16.12.2026) → KEIN FEHLER, Balancing der Originalentwickler
- **[V]** Keine eigene Änderung betrifft die Quoten- oder Zuschauerberechnung (geänderte Dateien geprüft).
- **[V] Ursache:** Fabian spielte zuvor v0.8.3.2 (02/2025); unser Stand enthält 20 Monate Upstream-Balancing:
  - `de3ec09` (09/2025, #1350) **Alterswertung von Filmen**: Faktor alt `0.015 × (100 − Alter)` (10 J. = 1,35; 17 J. = 1,25), neu `1 + 0.05 × (10 − Alter)`, mindestens 1 (10 J. = 1,0). → Filme mit **5–30 Jahren** sind 13–26 % weniger attraktiv, sehr alte Filme etwas attraktiver.
  - `07c3bd5` (12/2025) **Wettbewerbsfaktor** zur Hauptsendezeit 0,70 → 0,65 (bei 4 Sendern), tagsüber bei wenig Zuschauern bis +0,15. → Privatsender bekommen abends insgesamt weniger Zuschauer.
  - KI-Anpassungen `d39cfa0`, `b640d73`, `15f5688` (KI kauft gezielter, Auktionsgrenzen) → stärkere Konkurrenz.
- **[H]** Zusätzlich gilt für den alten Spielstand: Die Werbeverträge wurden noch mit den Erwartungswerten von 0.8.3.2 abgeschlossen und sind deshalb unter den neuen Regeln schwerer zu erfüllen. Neue Verträge sollten passend kalkuliert sein.
- **Entscheidung offen (Fabian):** Upstream-Balancing übernehmen, oder für die Personal Edition anpassen (z. B. Alterswertung abmildern).

### BUG-006 – Nachrichten: Werte der Zielgruppe Hausfrauen werden nicht geladen (NEU 17.12.2026, Original-Fehler)
- **[V]** `config/newsgenres.xml` schreibt die Zielgruppe `HouseWifes`, der Code sucht `housewives` (`TVTTargetGroup.GetAsString`, game.gameconstants.bmx). Die Werte werden deshalb nicht gefunden, und es gilt der Ersatzwert 0,5 (`TGenreDefinitionBase.InitBasic`, game.broadcast.genredefinition.base.bmx).
- **[V] Laufzeit-Test (EXT-007-Testausgabe):** Hausfrauen erscheinen bei **allen sechs** Nachrichtenthemen unter „Mögen“, z. B. bei Politik (vorgesehen −0,2/−0,5) und Kultur (−0,6/−0,3).
- **Wirkung:** Für Hausfrauen gilt bei jedem Nachrichtenthema der Faktor 1,25 statt der vorgesehenen 0,65–1,2. Nachrichten wirken bei Hausfrauen also stärker als von den Entwicklern geplant, und das Thema spielt für sie keine Rolle.
- Nur `newsgenres.xml` betroffen (andere Konfigurationen schreiben `HouseWives`, Groß-/Kleinschreibung ist egal).
- **Korrektur (1 Wort, 6 Stellen):** `HouseWifes` → `HouseWives` in `config/newsgenres.xml`. Ändert die Zuschauerzahlen bei Nachrichten (Hausfrauen) → **Balancing-Wirkung, Freigabe durch Fabian nötig** (Regel 11). Spielstände unberührt (Konfiguration wird bei jedem Start neu geladen).
- Status: gemeldet an Fabian, Entscheidung offen. Ob der Fehler im Upstream bekannt ist: nicht geprüft.

### OBS-002 – Produktion: Bonus für die Gesamtzahl der Produktionspunkte wirkt praktisch nicht (NEU 20.12.2026, Original)
- **[V]** `TProduction.GetProductionValueMod` (game.production.bmx, Zeile ~237): `value :+ p * 0.099^p` (p = gewichtete Produktionspunkte). Bei p = 5 ergibt das 0,00005, ab p = 10 praktisch 0. Der Kommentar sagt: „more spent focus points always leads to a better product“.
- Vorher (bis Commit 58c1af2, 06.02.2025, Upstream #1289): `0.01 * p` → bei 20 Punkten +0,2.
- Upstream-Master (f54ce66, 28.10.2026) unverändert. Ob Absicht oder Tippfehler (z. B. `p^0.099` o. ä.), ist **nicht geklärt** [H].
- Folge: Mehr Punkte verbessern die Qualität nur über die **Verteilung** passend zum Genre, nicht über die Menge. Balancing → keine Änderung ohne Fabian. Kein Absturzrisiko.

### BUG-007 – Programmliste: nach Genrewechsel auf leerer Seite 2 ohne Blätter-Knöpfe (NEU 21.12.2026, Original, gemeldet von Fabian)
- **Ablauf (Fabian, Screenshots):** Genre mit 2 Seiten öffnen (z. B. Komödie 17) → auf Seite 2 blättern → anderes Genre mit nur 1 Seite wählen (z. B. Liebesfilm 5, Monumental 6) → Liste leer, keine Knöpfe „<“/„>“. Zurück geht es nur über ein Genre mit 2 Seiten.
- **Ursache [V] (Code gelesen):** `source/common.misc.plannerlist.programmelist.bmx`
  - Beim Klick auf ein Genre (`Update`, ca. Zeile 1050) wird `SetOpen(2)` aufgerufen. `SetOpen` setzt `entriesPage = 1` aber nur bei Zustand ≤ 1 (Zeile ~1103). Die Seitennummer bleibt also auf 2.
  - Das neue Genre hat nur 1 Seite (`SetEntriesPages(1)`), deshalb werden die Blätter-Knöpfe nicht gezeichnet (`if entriesPages > 1`). Es werden Einträge 16–30 gesucht, die es nicht gibt → leere Liste.
- Betrifft beide Stellen, die diese Liste nutzen: **Programmplaner** und **Archiv**. Gleicher Effekt vermutlich auch, wenn auf Seite 2 so viele Lizenzen wegfallen (verkauft/abgelaufen), dass nur noch 1 Seite übrig ist [H].
- Kein Absturz, keine Spielstandwirkung, kein Balancing. Bei den Serien-Folgen (`subEntriesPage`) haben die Entwickler den gleichen Fall bereits abgefangen.
- **Vorschlag Korrektur (klein):**
  1. Beim Wechsel auf ein **anderes** Genre `entriesPage = 1` setzen.
  2. Zusätzlich in `SetEntriesPages` die aktuelle Seite auf die neue Seitenzahl begrenzen (deckt auch den Fall „Lizenzen fallen weg“ ab).
- Status: aufgenommen, Umsetzung nach Freigabe durch Fabian.

### BUG-008 – Personen: „Top-Genre“ im Profil wird falsch berechnet (NEU 21.12.2026, Original, Hinweis von Fabian)
- **Beobachtung Fabian:** Das Genre im Profil („Dokumentation“-Regisseur) springt nach jedem Einsatz auf das Genre der letzten Produktion.
- **Ursache [V] (Code gelesen, Logik nachgerechnet):** `TPersonProductionData.GetTopGenre` (game.person.bmx, Zeile ~372–395) vergleicht die **Anzahl** der Produktionen eines Genres mit der **Nummer** des bisher besten Genres (`If genres[i] > bestGenre Then bestGenre = i`). Die Liste beginnt mit der neuesten Produktion. Ergebnis: Meist gewinnt das Genre der letzten Produktion. Beispiel: 5× Krimi, zuletzt 1× Doku → „Doku“.
- **Wirkung:** falsche Anzeige **und** falscher Bonus: Wer im Top-Genre besetzt wird, bekommt +0,20 Genre-Eignung (`CalculateCastFit`, „GENRE FIT #2“). Die eigentliche **Genre-Erfahrung** je Genre (Balken „Genreerfahrung“) bleibt dagegen richtig erhalten, sie wird nicht überschrieben.
- **Korrektur (klein):** zusätzlich die beste Anzahl merken und vergleichen. Wirkt auf die Besetzungs-Eignung → Balancing-relevant, Freigabe Fabian.
- Nebenbefund [V]: Kommentar der Entwickler in `GainExperienceForProgramme`: Laien bekommen erst nach der 3. Produktion Erfahrung („Jonas Becker no job experience after producing a series“), als TODO markiert.

### OBS-003 – Weihnachtsdeko nach PC-Datum statt Spieldatum (NEU 26.12.2026, Original)
- **[V]** game.game.bmx (Zeile ~200): `isChristmasTime` wird beim Spielstart aus der **Systemzeit** gesetzt (1.12.–14.1.). Weihnachtsbäume im Haus und Weihnachtsmann-Figuren erscheinen also im echten Dezember, egal welcher Monat im Spiel ist.
- Vermutlich Absicht (Gag zur echten Weihnachtszeit). Mit EXT-013 könnte man es an den Dezember im Spiel koppeln. Kein Fehler, kein Absturzrisiko.

### OBS-004 bis OBS-008 – Befunde aus der EXT-001-Analyse (NEU 26.12.2026, Original, Code gelesen)
- **OBS-004 [V-CODE/V-DATA]:** `LoadV3TargetGroupAttractivityFromNode` (game.database.bmx ~2363) sucht nur die 7 Grundgruppen (+_male/_female). Die Schlüssel `men=`/`women=` werden ignoriert – betrifft 2.393 von 5.019 `targetgroupattractivity`-Einträgen. Balancing-relevant.
- **OBS-005 [V-CODE]:** `createAggregatedMovieGenreDefinition` (game.broadcast.genredefinition.movie.bmx), Fall ≥4 Genres: Zielgruppen-Anteil des 4. Genres wird mit `all[2]` statt `all[3]` gerechnet. In den Daten ohne Wirkung (max. 2 Nebengenres).
- **OBS-006 [V-CODE]:** `TScript.CalculateGenreCriteriaFit` (game.production.script.bmx ~1090): `speedGenre` wird mit dem bereits normierten `reviewGenre` normiert → Summe ≠ 1, „Genre-Passung des Drehbuchs“ (bis 25 % des Produktionswerts) verzerrt.
- **OBS-007 [H aus Code]:** Mischgenre mit einem Genre ohne Definition (z. B. 401 NewsSpecial) → `all[i]` = Null → Absturzgefahr. Heute nicht erreichbar, relevant für EXT-001-Planer.
- **OBS-008 [V-CODE]:** `GetQualityOverTimeEffectMod` wird berechnet, die Anwendung in `TAudienceAttraction.Recalculate` ist auskommentiert → kein Qualitätsverlauf über mehrere Blöcke.

### OBS-009 bis OBS-011 – Befunde aus EXT-001 Handout 03 (NEU 27.12.2026, Original)
- **OBS-009 [V-CODE]:** Drehbücher werden zum vollen Kaufpreis zurückgekauft (`TScript.GetSellPrice = GetPrice`). Heute harmlos (Agenturpreis = Rückkaufpreis); für ein Drehbuchbüro/Import kritisch (Geldtrick), siehe EXT-001.
- **OBS-010 [V-CODE]:** Sponsoring-Erlös (`EarnSponsorshipRevenue`) ist verdrahtet, liefert aber immer 0 (`GetPerViewerRevenue`: „TODO: include sponsorships“).
- **OBS-011 [V-TEST, O]:** Gemessener Lizenzwert von Eigenproduktionen ≈ ¼ einer Handnachrechnung der Preisformel (`TProgrammeData.GetPrice`). Ursache offen; kein Absturz-Bezug.
- Alle: kein Absturz im heutigen Spiel, Korrektur = Balancing → Entscheidung Fabian.

## Nächste Prüfschritte
1. ~~Stresstest-Modus bauen~~ erledigt.
2. BUG-001c: Ladevorgang auf Thread-Lücke prüfen (KI-Threads vor dem Laden sicher anhalten), Grafikaufrufe aus KI-Threads suchen.
3. BUG-003: Herausfinden, welche Objekte nach dem Laden hängen bleiben (Objektzählung vor/nach Laden).
4. Längere Läufe (300+ Tage) mit mehreren Seeds, idealerweise auf Fabians Windows-PC über Nacht.
5. Fabians Spielversion klären (32/64 Bit, Version).
