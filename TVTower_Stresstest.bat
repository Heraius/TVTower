@Echo OFF
REM TVTower Personal Edition - automatischer Stresstest (alle 4 Spieler KI)
REM Ergebnisse: logfiles\stresstest.csv und log.stresstest.console.txt
REM Werte bei Bedarf anpassen:
REM   -stresstest-days=365     Anzahl Spieltage
REM   -stresstest-reload=10    alle N Tage speichern und neu laden (0 = nie)
REM   -stresstest-seed=1       Zufallsstartwert der Spielwelt
REM   -stresstest-speed=8000   Spieltempo
REM   -noaithreads             (optional) KI ohne Threads, fuer Vergleichslaeufe

Echo Starte TVTower-Stresstest ... (Fenster bitte offen lassen)
TVTower_Win64.exe -directx11 -stresstest -stresstest-days=365 -stresstest-reload=10 -stresstest-seed=1 -stresstest-speed=8000 > log.stresstest.console.txt 2>&1
Echo Beendet mit Code %ERRORLEVEL% >> log.stresstest.console.txt
Echo Stresstest beendet (Code %ERRORLEVEL%). Bitte logfiles\stresstest.csv und log.stresstest.console.txt an Claude geben.
pause
