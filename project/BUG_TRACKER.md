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

## Nächste Prüfschritte
1. Stresstest-Modus bauen (4 KI-Spieler, max. Tempo, automatisches Speichern/Laden, Log von Speicher und Objektanzahl).
2. Mehrjährige Läufe mit festen Zufallswerten, mit und ohne `THREADED_AI_DISABLED`.
3. Gefundene Abstürze einzeln reproduzieren und Ursache beheben.
