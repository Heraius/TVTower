# PROJECT_STATUS.md

**Stand:** 12.12.2026 (abends) · **Phase:** 2/3 (Stabilisierung / Qualitätssicherung)

## Referenzversion (Ausgangsbasis)
| Feld | Wert |
|---|---|
| Upstream | https://github.com/TVTower/TVTower (Branch `master`) |
| Commit | `f54ce669b0e287b85a0a863ae5c3cc887d034e66` |
| Commit-Datum | 28.10.2026 – „fix focus point initialization“ |
| Compiler (Linux-Test) | BlitzMax NG, Release `v1.03.4.11.202611080739.linux.x64`, bmk 4.11 |

Dieser Commit ist die unveränderte Referenz. Gesichert als Branch `reference/f54ce66` im Fork – **dieser Branch wird nie verändert**. (Ein Git-Tag ließ sich über die Claude-Verbindung nicht hochladen.)

## Erledigt (verifiziert)
- [x] Repository untersucht, Lizenz geprüft (siehe `CLAUDE.md`)
- [x] Sprachen/Werkzeuge ermittelt (siehe `ARCHITECTURE.md`)
- [x] **Unveränderter Quellcode erfolgreich kompiliert** (Linux x64, Cloud-Testumgebung von Claude)
- [x] **Spiel startet und läuft** bis ins Hauptmenü (60 s ohne Absturz, virtueller Bildschirm, OpenGL/Software-Rendering)
- [x] Absturzmeldungen im offiziellen Issue-Tracker gesichtet (56 Treffer, Kernfälle in `BUG_TRACKER.md`)
- [x] Zuständige Codebereiche für Produktion, Drehbücher, Räume, Interface-Publikum identifiziert

## Offen
- [x] Fork https://github.com/Heraius/TVTower angelegt, Claude-GitHub-App mit Schreibzugriff freigegeben (12.12.2026)
- [x] Projektakte unter `project/` eingecheckt, Referenz-Branch gesetzt
- [ ] Windows-Build auf Fabians PC (noch **nicht** getestet)
- [x] Stresstest-Modus gebaut (Branch `experiment/stresstest`, siehe `TEST_PROTOCOL.md`)
- [x] Erste Langzeitläufe: 120 Spieltage ohne Absturz; Speicherleck beim Laden gefunden (BUG-003)
- [x] BUG-002a Ursache gefunden + korrigiert (Branch `fix/series-script-removal-order`)
- [ ] BUG-003 Ursache eingrenzen
- [ ] Fabian: welche TVTower-Version / 32- oder 64-Bit spielt er?
- [ ] Problematische Spielstände von Fabian, falls doch vorhanden (`%APPDATA%`/Spielordner → `savegames`)

## Nächster Schritt
BUG-003 (Speicherleck beim Laden) eingrenzen. Parallel: Windows-Einrichtung bei Fabian, damit lange Stresstests über Nacht auf seinem PC laufen können.

## Sitzungsübergabe
- Maßgeblich ist der Fork `Heraius/TVTower`. Branches: `master` (Original + Projektakte), `reference/f54ce66` (unverändert), `experiment/stresstest` (Testmodus), `fix/series-script-removal-order` (BUG-002a).
- Linux-Build brauchte zusätzliche Systempakete (Liste in `BUILD_SETUP.md`).
