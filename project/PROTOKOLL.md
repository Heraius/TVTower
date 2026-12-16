# PROTOKOLL.md – Fortlaufendes Arbeitsprotokoll

**Wird bei jeder Sitzung ergänzt (Vorgabe Fabian, 16.12.2026).** Neueste Einträge unten.
Ausführliche Details stehen in `BUG_TRACKER.md`, `TEST_PROTOCOL.md`, `FEATURE_BACKLOG.md` und `PROJECT_STATUS.md`.

---

## ★ Hauptziel (Fabian)

1. **Keine Abstürze im späten Spielverlauf (Late Game).**
2. **Insbesondere: keine Abstürze bei Eigenproduktionen im Studio** (Filme, Serien, Live-Sendungen; Besetzung mit Schauspielern, Moderatoren, Regisseuren, auch Laien; Aufstieg durch Erfahrung). Dort lagen Fabians früheste und häufigste Abstürze (Version 0.8.3.2).
3. Erst danach: Erweiterungen (Drehbuchautorenbüro, animiertes Publikum, Pay-TV/VoD, Kult/Anlässe).

## Aktueller Stand (kurz)

| Bereich | Stand |
|---|---|
| Absturzursachen gefunden + korrigiert | 6 (BUG-001a, 001b, 001c, 002a, 002b, 005) |
| Linux-Langzeittests mit allen Korrekturen | 4 × 120 Spieltage ohne Absturz, darunter 2 × Fabians Spielstand |
| Windows | Paket läuft bei Fabian (DirectX 11), bisher kein Absturz, Langzeittest steht aus |
| Studio-Oberfläche (Besetzung im Supermarkt) | **noch ungetestet** – kann nur Fabian durchspielen |
| Offen | BUG-003 Speicherleck beim Laden (kein Absturz in 64 Bit), BUG-004 (nur Diagnosemodus) |
| Wichtigster Zweig | `experiment/stresstest` = alle Korrekturen + Stresstest + Projektakte |

---

## Verlauf

### 12.12.2026 – Projektstart
- Masterprotokoll übernommen. TVTower-Code (BlitzMax NG, Lua-KI, XML) und Lizenz geprüft.
- Unverändertes Spiel unter Linux kompiliert und gestartet. Referenzstand: Commit `f54ce66` (28.10.2026).
- Fork `Heraius/TVTower` angelegt, Claude-GitHub-App freigegeben, Projektakte eingecheckt, Referenz-Branch `reference/f54ce66`.
- Offizielle Absturzmeldungen ausgewertet (56 Treffer, u. a. #1320 KI-Threads, #1356, #1330, #1254 Produktionen).

### 12.12.2026 – Stresstest und erste Funde
- **Stresstest-Modus** gebaut (`-stresstest`): 4 KI-Spieler, Schnelldurchlauf, speichern/laden, Messprotokoll.
- 120 Spieltage ohne Absturz, aber **Speicherleck beim Laden** gefunden (BUG-003).
- **BUG-002a** (Serienfolge mit ungültigem Besitzer entfernt, Muster von #1330) gefunden und korrigiert.
- Unter dem Debugger: **Speicherbeschädigung** reproduziert.
  - **BUG-001a:** Grafik wird im KI-Thread freigegeben → korrigiert (Aufräumen nur noch im Hauptthread).
  - **BUG-001b:** KI ändert Daten während des Speicherns → korrigiert (KI wird kurz angehalten).

### 12.12.2026 abends – Prüfung Studio/Besetzung (Fabians Hinweis)
- Debug-Version (prüft jeden Zugriff): KI-Produktionen inkl. Besetzung, Erfahrung, Laien-Aufstieg, Live-Drehs über 2 × 60 Tage **ohne einen einzigen Fehler**.
- Bekannte Besetzungs-Abstürze (#153, #796, #965, #1449, #1467) sind in unserem Stand bereits behoben.
- **Wichtig:** Die KI benutzt die Besetzungs-**Oberfläche** nie → dieser Teil ist nur durch Fabian testbar.

### 12.12.2026 spät – Fabians Installation 0.8.3.2 und Spielstand „Universal Studio“
- Fabians Datenbank-Änderungen (echte Namen) geprüft: **sauber, keine Absturzursache**.
- Mit Fabians Spielstand: **BUG-002b** gefunden – Spielabbruch „No free slot“, wenn eine Serie mehr als 8 Folgen hat (Computergegner im Studio) → korrigiert.

### 13.12.2026 (Nacht) – Restliche Speicherbeschädigung
- **BUG-005:** Spielabbruch bei 0:0-Sportspielen (Halbzeitbericht) → korrigiert. War auch die Ursache des Absturzes an Tag 90 mit Fabians Spielstand.
- **BUG-001c:** KI und Hauptprogramm veränderten Spieldaten gleichzeitig → zentrale Sperre eingebaut. Unterwegs eine Verklemmung gefunden und behoben; Ruckeln minimiert (längste Wartezeit 57 ms).
- Abschlussprüfung: Fabians Spielstand und neues Spiel je 120 Tage **ohne Absturz**.
- **Windows-Version** unter Linux gebaut (Cross-Kompilierung) → Paket `TVTower_PersonalEdition_2026-12-13.zip` an Fabian.

### 15.12.2026 – Erster Windows-Test
- Spiel startet mit DirectX 11, alter Spielstand lädt, kein Absturz.
- Idee **animiertes Publikum** (EXT-002) aufgenommen. Beobachtung „Schläfer wird bei Nachrichten wach“ im Code erklärt.
- Knopf „Kommt noch ;-)“ untersucht: ohne Funktion (EXT-003).

### 15.–16.12.2026 – Ideen und Balancing
- **Pay-TV/VoD** (EXT-004): Briefing für ChatGPT erstellt.
- Fabian: Quote fühlt sich schlechter an → **kein Fehler**, sondern Balancing der Originalentwickler seit 0.8.3.2 (Alterswertung von Filmen, Wettbewerb zur Hauptsendezeit, stärkere KI) (OBS-001).
- Neue Arbeitsregeln: Code nur ändern, wenn es das Spiel verbessert, Auswirkungen prüfen, Stil der Originalentwickler beibehalten, kein Balancing ohne Freigabe.
- **Kultstatus** (EXT-005) und **Anlass-Programme** (EXT-006, z. B. Dinner for One zu Silvester) besprochen. Fabians Leitlinien: alten Kult-Effekt behalten, Untergrenze 25 %, Blütezeit 5–25 Jahre, „regelmäßig statt ständig“. Briefing für ChatGPT erstellt.

### 16.12.2026 abends – Windows-Test läuft
- Bisher kein Absturz. Fabian stellt seine Strategie auf das neue Balancing um, für einen langen Lauf.
- Vorgeschlagen: Windows-Stresstest über Nacht (`TVTower_Stresstest.bat`).
- Fabian wünscht dieses fortlaufende Protokoll.

---

## Nächste Schritte (Priorität nach Hauptziel)

1. **Fabian:** langer Lauf mit **vielen Eigenproduktionen** (Filme, Serien, Live; alle Rollen besetzen, Laien nehmen, Darsteller tauschen und entfernen). Bei Absturz: `logfiles` und `log.console.txt` **vor** dem Neustart sichern.
2. **Fabian (optional):** Windows-Stresstest über Nacht.
3. **Claude:** Windows-**Debug-Version** für den Besetzungstest bereitstellen. Sie meldet Fehler mit Datei und Zeile statt stumm abzustürzen.
4. **Claude:** danach BUG-003 (Speicherleck beim Laden).
5. Ergebnisse der ChatGPT-Runden (EXT-004/005/006) prüfen, sobald Fabian sie bringt.
