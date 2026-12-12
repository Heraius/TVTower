# BUILD_SETUP.md

## Was TVTower braucht (verifiziert am Quellcode)
- **BlitzMax NG** (nicht das alte BlitzMax 1.x) – Code nutzt NG-Module wie `Archive.ZSTD`, `brl.Threads`; der Build-Workflow des Projekts (`.github/workflows/build_dev.yml`) nutzt „latest“ BlitzMax NG.
- Build-Befehl (aus dem Workflow, bei Claude unter Linux erfolgreich):
  ```
  bmk makeapp -r -g x64 -t gui TVTower.bmx
  ```
  `-r` = Release, `-g x64` = 64 Bit, `-t gui` = Fenster-Anwendung. Für Fehlersuche später zusätzlich Debug-Build ohne `-r`.
- Erster Build kompiliert alle BlitzMax-Module mit → dauert lange (bei Claude ca. 15–20 min auf 2 Kernen). Spätere Builds sind deutlich schneller.

## Linux (bei Claude verifiziert)
BlitzMax NG Linux-Release entpacken, `bin` in den PATH. Zusätzlich benötigte Pakete (Ubuntu 24.04):
```
libgl1-mesa-dev libglu1-mesa-dev libxxf86vm-dev libasound2-dev libpulse-dev
libxcursor-dev libxinerama-dev libxi-dev libdbus-1-dev libudev-dev libxkbcommon-dev
libwayland-dev libxss-dev libxext-dev libdrm-dev libgbm-dev libsamplerate0-dev
libibus-1.0-dev libaudio-dev libaudiofile-dev libxpm-dev libxft-dev libopenal-dev
libxrandr-dev libegl1-mesa-dev
```
Ergebnis: `TVTower_Linux64` (15 MB). Start ohne Bildschirm testbar mit `xvfb-run`.

## Windows (Fabians PC) – Plan, noch NICHT getestet
| Software | Zweck | Status |
|---|---|---|
| Git for Windows **oder** GitHub Desktop | Projekt herunterladen/versionieren | nötig |
| BlitzMax NG, Windows-x64-Release (Tag-Endung `win32.x64.mingw`) | Compiler | nötig |
| MinGW (C-Compiler) | übersetzt den C-Zwischencode | vermutlich im „mingw“-Release enthalten – **zu prüfen** |
| Claude Code (optional) | Claude arbeitet direkt auf deinem PC | später sinnvoll |

Vorgesehene Schritte (werden bei der Einrichtung einzeln angeleitet):
1. BlitzMax NG nach `C:\BlitzMaxNG` entpacken (Pfad ohne Leerzeichen).
2. Projekt klonen nach z. B. `C:\Projekte\TVTower`.
3. Eingabeaufforderung im Projektordner: `C:\BlitzMaxNG\bin\bmk.exe makeapp -r -g x64 -t gui TVTower.bmx`
4. Erwartetes Ergebnis: `TVTower_Win64.exe` (Name abgeleitet aus den mitgelieferten .bat-Dateien – **zu bestätigen**).
5. Start über `TVTower_Win64_DirectX11.bat` → schreibt Konsolenausgabe in `log.console.txt` (wichtig für Absturzanalyse).
