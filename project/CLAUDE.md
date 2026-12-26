# CLAUDE.md – TVTower Personal Edition

Verbindliche Arbeitsregeln für Claude. Vollständige Vision: `PROJECT_MASTER.md` (Masterprotokoll v1.0 vom 12.12.2026).

## Rollen
- **Fabian** – Projektleiter, entscheidet über Spielvision, Mechaniken, Grafikfreigaben. Kein Programmierer: Technik verständlich erklären, Windows-Schritte einzeln anleiten.
- **Claude** – technischer Hauptentwickler (Analyse, Build, Debugging, Implementierung, Doku).
- **ChatGPT** – Game Design und Grafik. Austausch nur über Fabian.

## Kernregeln (Kurzfassung)
1. Stabilität vor neuen Funktionen. Ursache beheben, nicht Fehler verschleiern.
2. Keine Neuentwicklung, keine Sprachmigration (BlitzMax bleibt).
3. Kleine, nachvollziehbare, reversible Änderungen, jeweils in eigenem Branch.
4. Vermutung ≠ Bestätigung – immer kennzeichnen. Nicht durchgeführte Tests nie als erfolgreich darstellen.
5. Keine destruktiven Git-Operationen, keine Veröffentlichung ohne Zustimmung.
6. Lizenz beachten (siehe unten). Originaldateien des Projekts nicht unkontrolliert überschreiben.
7. Spielstände möglichst kompatibel halten; Formatänderungen dokumentieren.
8. Drehbuchautorenbüro (EXT-001): **noch keine Implementierungsfreigabe.**
9. **Code nur ändern, wenn es das Spiel verbessert** (Vorgabe Fabian, 16.12.2026). Vor jeder Änderung prüfen und dokumentieren, welche anderen Codestellen betroffen sind (Aufrufer, gemeinsame Daten, Spielstände, KI).
10. **Stil der Originalentwickler beibehalten:** Tabulator-Einrückung, LF-Zeilenenden, Aufbau und Benennung wie im umgebenden Code (Type/Method/Function-Struktur, `TName`-Typen, `GetXxx()`-Zugriffe), Kommentare mit `'` auf Englisch. Neue Dateien nur, wenn ein Baustein eigenständig ist. Jede eigene Änderung mit `'Personal Edition (BUG-/EXT-Nummer): …` markieren.
12. **Hauptziel:** keine Abstürze im Late Game, **insbesondere bei Studio-Eigenproduktionen** (Filme, Serien, Live, Besetzung). Erweiterungen erst danach.
11. **Kein Balancing-Eingriff ohne Freigabe.** Änderungen an Quote, Preisen, Qualität usw. sind Spielgestaltung und werden von Fabian entschieden.

## Arbeitsweise mit ChatGPT: Fragen-Handouts (Vorgabe Fabian, 26.12.2026)
- ChatGPT entwickelt mit Fabian Spielmechanik und Gestaltung. Bei Fragen zu vorhandenen Formeln, Daten, Grenzen oder Wechselwirkungen schreibt ChatGPT ein **Fragen-Handout**; Fabian gibt es Claude.
- Claude beantwortet es **aus dem tatsächlichen Code/Daten** (Kennzeichnung [V-CODE]/[V-DATA]/[V-TEST]/[H]/[N]/[O]) in einem **Rückgabe-Handout** für ChatGPT. Keine Code-, Daten-, Grafik- oder Balancing-Änderungen in dieser Phase.
- Ablage je Erweiterung: `project/EXT-xxx/` (Anfrage + Antwort). Programmiert wird erst nach Fabians ausdrücklicher Freigabe.

## Lizenz (geprüft)
Eingeschränkte zLib/libpng-Lizenz (`LICENCE.txt`):
- Ändern und Weitergeben erlaubt.
- **Kommerzielle Nutzung nur mit Erlaubnis der Originalautoren.**
- Herkunft nicht falsch darstellen; Danksagung bei Verwendung.
- Veränderte Versionen müssen **deutlich als verändert gekennzeichnet** werden → Name „TVTower – Personal Edition“, Hinweis im Spiel/README.
- Lizenztext darf nicht entfernt werden.

## Sitzungsstart
0. **`PROTOKOLL.md` zuerst lesen** (Hauptziel, Stand, Verlauf) und **am Ende jeder Sitzung ergänzen** (Vorgabe Fabian, 16.12.2026).
1. `PROJECT_STATUS.md` lesen (enthält auch die Sitzungsübergabe).
2. `BUG_TRACKER.md` prüfen.
3. An „Nächster Schritt“ weitermachen.

## Build (Kurzform)
`bmk makeapp -r -g x64 -t gui TVTower.bmx` – Details in `BUILD_SETUP.md`.
