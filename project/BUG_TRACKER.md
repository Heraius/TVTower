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

### BUG-003 – Speicherleck beim Laden eines Spielstands (NEU)
- **[V]** Jedes Laden lässt ca. 10–30 MB Spielobjekte zurück, der Prozessspeicher wächst dauerhaft. Nach 11 Ladevorgängen: +220 MB Spielobjekte, +0,8 GB Prozessspeicher gegenüber einem frisch gestarteten Prozess mit identischem Spielstand.
- **[V]** Speichern allein: Spielobjekte stabil, der Prozessspeicher springt einmalig um ca. 0,7 GB (Arbeitspuffer) und bleibt so hoch.
- **[H]** Wer im Late Game oft lädt (z. B. nach Fehlentscheidungen), sammelt über eine Sitzung Speicher an. Eine **32-Bit-Version** (Win32-Startdateien existieren) wäre auf rund 2 GB begrenzt und würde dadurch deutlich früher abstürzen. → Bei Fabian klären, welche Version er spielt.
- **[H]** Mögliche Ursache: Alte Spielobjekte bleiben nach dem Laden über Ereignis-Listener oder Registries erreichbar. Noch nicht untersucht.

### BUG-004 – Absturz beim Laden im Diagnosemodus `-noaithreads` (NEU, niedrige Priorität)
- **[V]** „FindEngine(): engine not found“ direkt nach dem Laden, nur mit `-noaithreads`.
- **[H]** Ein Problem des Diagnosemodus: Ohne Threads werden KI-Ereignisse sofort ausgeführt, und ein Aufruf erreicht danach noch die alte, bereits entfernte Lua-Engine. Im normalen Spiel (Threads an) ist der Fehler bisher nicht aufgetreten. Für Vergleichsläufe ohne Threads vorerst `-stresstest-reload=0` verwenden.

### BUG-002 – Prüfung Eigenproduktion / Besetzung (12.12.2026 abends)
- **[V]** Debug-Läufe T-13/T-14: Der Produktions- und Besetzungscode der KI läuft über 2×60 Tage ohne einen einzigen ungültigen Zugriff.
- **[V]** Bekannte Besetzungs-Abstürze im Upstream sind behoben und in unserem Stand enthalten: #153 (Segfault bei Laienauswahl, 2020), #796 (Division durch 0 mit Tab-Taste beim Überfahren einer Person, 2023), #965 (Einfrieren beim Tauschen von Darstellern, 2023), #1449 (Segfault im Supermarkt, behoben 10/2026), #1467 (Grenzprüfung `GetCastGroup`, behoben 10/2026).
- **[V]** Geprüft, kein Fehler: Laien-Liste mit leeren Plätzen (`EachIn` überspringt `Null`, per Testprogramm bestätigt); Aufstieg Laie → Prominenter behält dasselbe Objekt; Personenlisten und Ereigniswarteschlange sind mit Mutex geschützt; Rollenliste eines Drehbuchs ändert sich nach dem Erstellen nicht mehr.
- **[H]** Fabians frühe Abstürze beim Besetzen könnten (a) aus einer älteren Spielversion vor diesen Upstream-Korrekturen stammen und/oder (b) Folgen von BUG-001a sein: Die Besetzungsoberfläche erzeugt und verwirft viele Grafikobjekte, deren Freigabe im KI-Thread den Speicher beschädigt, und der Absturz zeigt sich dann im Supermarkt. Nicht belegt.
- **Offen:** Die Besetzungsoberfläche selbst ist ungetestet → Test mit Debug-Build auf Fabians PC (Besetzung gezielt durchspielen) oder automatischer Oberflächentest.

## Nächste Prüfschritte
1. ~~Stresstest-Modus bauen~~ erledigt.
2. Ladevorgang auf dieselbe Thread-Lücke prüfen (BUG-001b, offen).
3. BUG-003: Herausfinden, welche Objekte nach dem Laden hängen bleiben (Objektzählung vor/nach Laden).
4. Längere Läufe (300+ Tage) mit mehreren Seeds, idealerweise auf Fabians Windows-PC über Nacht.
5. Fabians Spielversion klären (32/64 Bit, Version).
