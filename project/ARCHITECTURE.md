# ARCHITECTURE.md – erste Bestandsaufnahme

Stand Referenz-Commit `f54ce66`. Alles hier ist am Code geprüft, sofern nicht als *Vermutung* markiert.

## Technik
| Bereich | Befund |
|---|---|
| Hauptsprache | BlitzMax NG (328 `.bmx`-Dateien, ca. 213.000 Zeilen in `source/`) |
| KI-Gegner | Lua-Skripte (`res/ai/DefaultAIPlayer/`, `res/ai/CommonAI/`), jede KI läuft in **eigenem Thread** |
| Daten | XML (`config/`, `res/database/`) |
| Eingebetteter C-Code | 69 `.c`/66 `.h` (Bibliotheken unter `source/external`, `source/Dig/external`) |
| Grafik-Backend | SDL + OpenGL / DirectX 9 / DirectX 11 |
| Eigenes Framework | `source/Dig/` (Events, Registry, Sprites, GUI, Lua-Engine, Persistenz/Spielstände) |
| Einstieg | `TVTower.bmx` → `source/main.bmx` (≈ 7.900 Zeilen) |
| Tests | `TVTowerTests.bmx` + `unittests/` (MaxUnit, wenige Tests), `tests/` (Generator-Demos) |
| Entwicklerschalter | `config/DEV.xml` (u. a. `DEV_AI_GAME_SPEED`, `DEV_KEYS`); Hotkeys F10/F11 schalten KI um |
| Diagnose-Schalter | `THREADED_AI_DISABLED` in `source/game.ai.base.bmx:6` – KI ohne Threads |

## Produktion & Drehbücher (relevant für BUG-002 und EXT-001)
- `game.production.bmx` – Ablauf einer Produktion, Lizenz-Erzeugung (`AddProgrammeLicence`, `CreateParentalLicence`)
- `game.production.productionconcept*.bmx` – Produktionskonzepte (Besetzung, Studio-Slots)
- `game.production.productionmanager.bmx` – Verwaltung laufender Produktionen
- `game.production.script*.bmx`, `game.production.scripttemplate.bmx` – Drehbücher und Vorlagen
- `game.programmeproducer.bmx` – erzeugt Drehbücher/Programme prozedural (Grundlage für EXT-001 wiederverwendbar)
- `game.roomhandler.studio.bmx`, `game.roomhandler.scriptagency.bmx` – Studio und Drehbuchagentur
- `game.screen.supermarket.production.bmx` – Besetzungs-/Einkaufsliste (Supermarkt)
- `game.player.programmecollection.bmx` – Besitz von Drehbüchern/Lizenzen

## Räume, Grafik, Animation
- `config/rooms.xml`, `game.room*.bmx`, `game.roomhandler.*.bmx` – je Raum ein „RoomHandler“
- `config/gfx*.xml`, `config/resources.xml` – Sprite-Atlanten; Sprites mit `x/y/w/h` und Frame-Anzahl `f`
- `res/gfx/<raum>/` – Grafiken je Raum (PNG, RGBA)

### Zuschauer-Familie unten rechts (für spätere Animation)
- Code: `TWatchingFamily` in `source/game.ingameinterface.bmx` (ab Zeile 1176)
- Grafiken: Atlas `res/gfx/interface/interface_elements.png` (1024×512, RGBA), definiert in `config/interface.xml`
- Figuren: Rentner, Kind, Teenager, Arbeitsloser (+ „bored“-Variante), Hausfrau, Manager – je **ein Einzelbild** (60–80 × 150 px)
- Couch-Hintergrund aus/an: je 249 × 150 px
- **Befund:** Figuren sind derzeit statisch. Das Sprite-System unterstützt aber bereits Mehrbild-Sprites (`f="5"` bei den Kanal-Buttons) → Animation technisch ohne neues System machbar.

## Oberfläche (GUI) – Grafiken und Bausteine (geprüft 26.12.2026)
- **Grafikbogen der Standard-GUI:** `res/gfx/gui/gui.png` (512×512, mehrere Elemente auf einem Bild). Ausschnitte/Namen in `config/gui.xml` (74 Elemente: `gfx_gui_window`, `gfx_gui_modalWindow`, `gfx_gui_panel`, `gfx_gui_button.*`, `gfx_gui_tabgroup.*`, `gfx_gui_input.*`, `gfx_gui_slider.*`, `gfx_gui_tooltip`, Pfeil-/Haken-Icons). Rahmen sind dehnbar (9-Teile-Prinzip), also für jede Fenstergröße nutzbar.
- **Datenblätter/Tooltips** (z. B. Personen-Tooltip in der Besetzung): `res/gfx/misc/datasheet_general.png`, Kopfzeile `res/gfx/misc/tooltipheader.png`, Ausschnitte in `config/gfx.xml`.
- **Raumspezifische Elemente:** `res/gfx/<raum>/screen_<raum>_elements.png` (z. B. newsstudio, studio, movieagency, office), Ausschnitte in `config/screen_elements.xml`.
- **Code-Bausteine:** `source/Dig/base.gfx.gui.*.bmx` (Fenster `window.base`/`window.modal`, Button, Dropdown, Liste, Slider, Tabs, Textfeld, Tooltip …). Neue Fenster (z. B. Forschung EXT-016, Fähigkeiten EXT-014/015) sollen diese Bausteine nutzen → gleiche Optik, Mausbedienung und Skalierung.
