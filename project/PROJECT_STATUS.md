# PROJECT_STATUS.md

**Stand:** 12.12.2026 · **Phase:** 0/1 (Initialisierung / technische Grundlage)

## Referenzversion (Ausgangsbasis)
| Feld | Wert |
|---|---|
| Upstream | https://github.com/TVTower/TVTower (Branch `master`) |
| Commit | `f54ce669b0e287b85a0a863ae5c3cc887d034e66` |
| Commit-Datum | 28.10.2026 – „fix focus point initialization“ |
| Compiler (Linux-Test) | BlitzMax NG, Release `v1.03.4.11.202611080739.linux.x64`, bmk 4.11 |

Dieser Commit ist die unveränderte Referenz. Sie bleibt über Git jederzeit wiederherstellbar (Tag `reference-f54ce66` anlegen, sobald der eigene Fork existiert).

## Erledigt (verifiziert)
- [x] Repository untersucht, Lizenz geprüft (siehe `CLAUDE.md`)
- [x] Sprachen/Werkzeuge ermittelt (siehe `ARCHITECTURE.md`)
- [x] **Unveränderter Quellcode erfolgreich kompiliert** (Linux x64, Cloud-Testumgebung von Claude)
- [x] **Spiel startet und läuft** bis ins Hauptmenü (60 s ohne Absturz, virtueller Bildschirm, OpenGL/Software-Rendering)
- [x] Absturzmeldungen im offiziellen Issue-Tracker gesichtet (56 Treffer, Kernfälle in `BUG_TRACKER.md`)
- [x] Zuständige Codebereiche für Produktion, Drehbücher, Räume, Interface-Publikum identifiziert

## Offen
- [ ] Fabian: GitHub-Konto + Fork `TVTower` anlegen
- [ ] Fork an Claude-Sitzung anbinden (Schreibzugriff), Projektakte einchecken, Referenz-Tag setzen
- [ ] Windows-Build auf Fabians PC (noch **nicht** getestet)
- [ ] Automatischer KI-Langzeitlauf (4 KI-Spieler, hohe Geschwindigkeit, mehrere Spieljahre) als Stresstest – existiert noch nicht, muss gebaut werden
- [ ] Problematische Spielstände von Fabian, falls doch vorhanden (`%APPDATA%`/Spielordner → `savegames`)

## Nächster Schritt
Fabian legt GitHub-Konto und Fork an (Anleitung in der Chat-Antwort). Danach: Claude baut Stresstest-Modus im Branch `experiment/stresstest` und startet erste Langzeitläufe.

## Sitzungsübergabe
- Arbeitskopie und Build liegen in Claudes Cloud-Umgebung unter `/home/claude/src/TVTower` (nur bis ca. 30 Tage verfügbar, deshalb Fork nötig).
- Linux-Build brauchte zusätzliche Systempakete (Liste in `BUILD_SETUP.md`).
