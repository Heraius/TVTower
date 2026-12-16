# PROJECT_STATUS.md

**Stand:** 13.12.2026 (nachts) · **Phase:** 2/3 (Stabilisierung / Qualitätssicherung)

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
- [x] BUG-001a (Grafik-Freigabe im KI-Thread) Ursache per gdb gefunden + korrigiert (`fix/gc-finalizers-main-thread`)
- [x] BUG-001b (KI ändert Daten beim Speichern) gefunden + korrigiert (`fix/ai-halt-during-save`)
- [x] BUG-002b (Serien > 8 Folgen, „No free slot“) mit Fabians Spielstand reproduziert + korrigiert (`fix/series-concept-limit`)
- [x] Fabians Installation v0.8.3.2 geprüft: Datenbank-Änderungen sauber
- [x] BUG-001c: zentrale Spielzustands-Sperre zwischen Hauptthread und KI (`fix/ai-gamestate-lock`)
- [x] BUG-005: Spielabbruch bei 0:0-Sportspielen (`fix/sports-zero-score`)
- [x] Windows-Version per Cross-Kompilierung gebaut, Paket `TVTower_PersonalEdition_2026-12-13.zip` an Fabian
- [~] Windows-Test (Fabian, 15./16.12.2026): Start mit `TVTower_Win64_DirectX11.bat` funktioniert, alter Spielstand geladen, bisher kein Absturz (Stand 16.12. abends). Wegen des neuen Balancings stellt Fabian seine Strategie für einen langen Lauf um. Vorgeschlagen: Windows-Stresstest über Nacht (`TVTower_Stresstest.bat`).
- [ ] Ladevorgang auf Thread-Lücke prüfen
- [ ] BUG-003 Ursache eingrenzen
- [ ] Fabian: welche TVTower-Version / 32- oder 64-Bit spielt er?
- [ ] Problematische Spielstände von Fabian, falls doch vorhanden (`%APPDATA%`/Spielordner → `savegames`)

## Nächster Schritt
1. **Fabian testet das Windows-Paket** (keine Installation nötig): normal spielen, eigenen Spielstand laden, Besetzung im Supermarkt gezielt testen, Stresstest über Nacht (`TVTower_Stresstest.bat`). Logs bei Problemen sichern (siehe LIESMICH).
2. Fabian beurteilt Spielgefühl (mögliches seltenes Ruckeln bis ~60 ms durch die Spielzustands-Sperre).
3. Nach erfolgreichem Windows-Test: Korrektur-Branches in `master` übernehmen (Freigabe durch Fabian).
4. Danach: BUG-003 (Speicherleck beim Laden), BUG-004, Upstream-Neuerungen seit 28.10.2026 prüfen.

## Sitzungsübergabe
- Maßgeblich ist der Fork `Heraius/TVTower`. Branches: `master` (Original + Projektakte), `reference/f54ce66` (unverändert), `experiment/stresstest` (Testmodus + **alle Korrekturen**, Projektakte aktuell), `fix/series-script-removal-order` (BUG-002a), `fix/gc-finalizers-main-thread` (BUG-001a), `fix/ai-halt-during-save` (BUG-001b), `fix/series-concept-limit` (BUG-002b), `fix/ai-gamestate-lock` (BUG-001c, enthält `fix/ai-halt-during-save`), `fix/sports-zero-score` (BUG-005). `master` enthält noch keine Korrekturen.
- Linux-Build brauchte zusätzliche Systempakete (Liste in `BUILD_SETUP.md`).
