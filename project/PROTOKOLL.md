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

### 17.12.2026 – Analyse: Wozu dienen die Nachrichten? (nur gelesen, kein Code geändert)
Fabians Beobachtung: Film 500.000 Zuschauer → Nachrichten nur ca. 250.000, obwohl die Nachrichten aktuell sind.
Ergebnis aus dem Originalcode (verifiziert durch Lesen, nicht im Spiel gemessen):
- **Nachrichten haben eine eigene Zuschauerzahl.** Sie wird aus den Nachrichten selbst berechnet (Qualität, Aktualität, Interesse der Zielgruppen, Uhrzeit, Konkurrenz). Die Plätze zählen unterschiedlich: Platz 1 = 45 %, Platz 2 = 35 %, Platz 3 = 20 % (`GetNewsSlotWeight`, game.broadcastmaterial.news.bmx). Ein **leerer Platz zählt 0** – mit nur einer Meldung erreicht die Sendung höchstens 45 % ihrer möglichen Anziehung.
- **Der Film davor hilft den Nachrichten nur wenig** („Sequenz-Effekt“, `GetSequenceEffect`, game.broadcastmaterial.base.bmx): Ist die Nachrichtensendung schwächer als der Film, „rettet“ der Film nur einen gedeckelten Anteil (Grenze ca. +10 bis +20 Prozentpunkte Anziehung). Ein Abfall von 500k auf 250k ist deshalb laut Code **normal**, wenn die Nachrichten deutlich weniger anziehend sind als der Film.
- **Hauptzweck der Nachrichten: Brücke zum nächsten Programm.** Beim 1. Block des nächsten Programms (`GetAudienceFlowBonusIntern`, game.broadcastmaterial.programme.bmx) zählt als Vorgänger der **schwächere** Wert von „letzter Film“ und „Nachrichten“. Zusätzlich ist der Bonus durch die halbe Nachrichten-Anziehung gedeckelt (Kommentar der Entwickler: „Die letzte News-Show gibt an, wie viel überhaupt noch dran sind“). **Schwache Nachrichten unterbrechen also den Zuschauerfluss**, gute halten ihn. Danach sind die Nachrichten auch der direkte Vorgänger für den Sequenz-Effekt des nächsten Programms.
- Der Fluss wirkt vor allem, wenn das nächste Programm **schwächer** ist als der Vorgänger (fällt die Quote, werden 75 % der Differenz gehalten; steigt sie, nur 5 %). Passende Genres verstärken ihn (Faktor 0,1–1), ein gutes Folgeprogramm auch (0,6–1,2). Gesamtgrenze 10–35 %.
- Die Boni der Entwickler für einen **Genre-Mix** (+5 %/+10 %) und der Abzug für **leere Plätze** sind im Code **auskommentiert** (also aus).
- Kein Einfluss der Nachrichten aufs Senderimage gefunden.
- Nachfrage Fabian: Was ist eine „starke“ Meldung? (game.programme.newsevent.bmx, config/newsgenres.xml)
  - Qualität = verborgene Grundqualität (zufällig 1–100 %) × Aktualität (0,75·t + 0,25·t²). Erste Ausstrahlung +10 %.
  - Preis = 7500 × Qualität × Preisfaktor der Meldung. Der Preisfaktor steht in der Datenbank (0,1 bis 1,4) und wird pro Meldung zufällig um ±25 % verändert. Der Preis ist also nur ein **grober** Hinweis auf die Qualität.
  - Thema (Farbe) wirkt über Zielgruppen-Vorlieben (z. B. Politik: Kinder −1,2, Manager +0,4; Kultur: Rentnerinnen +0,5; Showbiz: Teenager/Hausfrauen +). Dazu kommt die schwankende Beliebtheit des Themas und je Meldung eigene Zielgruppenwerte. Keine Uhrzeit-Faktoren für Nachrichtenthemen in der Konfiguration.
- Wünsche Fabian aufgenommen: **EXT-007** Tooltip der Themenknöpfe zeigt „Mögen / Mögen nicht“; **EXT-008** Ingame-Hilfe Nachrichtenstudio erklärt Preis, Qualität, Aktualität, Thema, Positionen (Textentwurf in FEATURE_BACKLOG.md, Freigabe offen).
- Einordnung: **kein Fehler**, sondern Spielmechanik/Balancing. Mögliche spätere Ideen (nur mit Fabians Freigabe): Genre-Mix-Bonus wieder einschalten; Sequenz-Grenze für Nachrichten nach einem starken Film anheben.

### 17.12.2026 mittags – EXT-007 und EXT-008 umgesetzt, BUG-006 gefunden
- Fabian gibt Tooltip und Hilfetext frei. Umgesetzt im Branch `ext/news-tooltip-help`, übernommen in `experiment/stresstest`. Linux-Build fehlerfrei, Laufzeit-Ausgabe geprüft. Optik im Spiel noch ungetestet (Fabian, Windows).
- Dabei gefunden: **BUG-006** – in `config/newsgenres.xml` steht `HouseWifes` statt `HouseWives`. Die Hausfrauen-Werte aller Nachrichtenthemen werden nie geladen (Ersatzwert, Faktor 1,25 für jedes Thema). Zur Laufzeit bestätigt. Korrektur trivial, wirkt aber aufs Balancing → Entscheidung Fabian.
- Windows-Update-Paket `TVTower_Update_2026-12-17.zip` an Fabian (exe + 4 Sprachdateien; exe ohne Debug-Symbole, Code identisch aufgebaut).

### 20.12.2026 – Erklärung Produktionsschwerpunkte und Personenwerte (nur gelesen)
- Fabian fragt nach der Bedeutung der Werte im Produktionsfenster und in den Personen-Tooltips. Code gelesen (game.production*.bmx, game.person.bmx, game.screen.supermarket.production.bmx) und kurz erklärt.
- Dabei gefunden: **OBS-002** – der Bonus für die Gesamtzahl der Produktionspunkte ist seit Upstream-Commit 58c1af2 praktisch 0. Unklar, ob Absicht. Entscheidung Fabian.

### 21.12.2026 – BUG-007 Programmliste Seite 2 nach Genrewechsel
- Fabian meldet: nach Genrewechsel bleibt man auf leerer Seite 2 ohne Blätter-Knöpfe. Ursache im Code gefunden (Seitennummer wird beim Genrewechsel nicht zurückgesetzt). Betrifft Programmplaner und Archiv. Korrekturvorschlag im BUG_TRACKER, Freigabe offen.

### 21.12.2026 abends – Ideen gegen Leerlauf
- Fabian: im Leerlauf ist das Spiel öde; Wunsch nach mehr TV-Bildern (statt einem Bild pro Genre), evtl. animiert. Aufgenommen als **EXT-009** (TV-Bilder, Lizenzhinweis!) und **EXT-010** (Ideensammlung Leerlauf). Nichts umgesetzt.

### 21.12.2026 abends – Besetzung: schwaches Personal, Genre im Profil
- Fabian: Personal zu schwach, Aufleveln zu langsam; Ideen: mehr Erfahrung, Verpflichtung + Schulungsraum, Rang-Sortierung (Laie/Amateur/Erfahren/Profi), Hilfe ausführlicher. Aufgenommen als **EXT-011** und **EXT-012**.
- Genre im Profil springt: Ursache gefunden, **BUG-008** (Top-Genre-Berechnung vergleicht Anzahl mit Genre-Nummer). Genre-Erfahrung selbst bleibt korrekt.
- Produktionsfirma: Fabian findet den Erfahrungsgrad ok; Claude stimmt zu (siehe Antwort).

### 26.12.2026 – Stabilität, Prime-Tage
- Fabian: **bisher kein Absturz mehr** registriert (Windows, Personal Edition mit allen Fixes).
- Wunsch Prime-Tage/Feiertage → **EXT-013**. Befund: keine Feiertags-/Wochentagswirkung im Code; Spieljahr = 12 Tage (1 Tag = 1 Monat); Weihnachtsdeko nach PC-Datum (**OBS-003**).
- Fabian schlägt 7 Tage/Jahreszeit und konkrete Prime-Tage vor (8–24 Uhr Primezeit). Claude: Jahreszeiten wirken nur übers Wetter; Jahreslänge schon über DEV.xml einstellbar; Gegenvorschlag 6 Tage/Jahreszeit (2 Tage = 1 Monat) und abgestufte Feiertagskurve. Details EXT-013.
- Fabian entscheidet: 6 Tage/Jahreszeit, 4 Prime-Tage (Ostermontag, Pfingsten/Himmelfahrt, Weihnachten, Silvester). Briefing für ChatGPT erstellt (`EXT-013_PrimeTage_Briefing.md`).

### 26.12.2026 abends – Neue Konzepte EXT-014 bis EXT-016
- Fabian bringt eine Ideensammlung aus der Arbeit mit ChatGPT: **EXT-014** Charakterlevel, **EXT-015** Senderlevel, **EXT-016** Forschung im Archiv. Nur dokumentiert (Datei `EXT-014-016_Level_Forschung_Briefing.md`, Einträge im FEATURE_BACKLOG). Nummern waren frei. Keine Code-Änderung, keine Freigabe.
- Wunsch versteckter Schalter fiktive/echte Namen → **EXT-017**. Befund: Original hat eine Namens-Ebene (`lang`) und einen ungenutzten Ordner `lang_original`; Fabians Datenbank mit echten Namen eignet sich als Quelle für eine automatisch erzeugte private Namensdatei.

### 26.12.2026 abends – EXT-001 Fragen-Handout 01 beantwortet
- Neue Arbeitsweise (Fragen-Handouts ChatGPT ↔ Claude) in CLAUDE.md vermerkt; Ablage `project/EXT-001/`.
- Antwort-Handout zu allen Fragen A1–A6, B1–B3 aus Code und Daten (keine Änderungen). Wichtigste Befunde: `potential` wird genutzt; `outcome` nicht im Datenblatt; „optionale“ Rollen sind nur beim Erzeugen zufällig; `slope` nicht linear; zwei verschiedene Drehzeit-Formeln; Qualitätsverlauf über Blöcke abgeschaltet.
- Neue Befunde OBS-004 bis OBS-008 im BUG_TRACKER. Nachtrag EXT-017: `title_original` in der Datenbank.

### 26.12.2026 spät – EXT-001 Handout 02 beantwortet, EXT-017 Vorgabe
- EXT-017: Originalnamen in den Daten hinterlegen, Schalter standardmäßig aus, mit einem Klick umkehrbar umschalten (Vorgabe Fabian).
- Handout 02 + Konzeptprotokoll 02 abgelegt in `project/EXT-001/`; Antwort `EXT-001_Handout-02_Antwort_Claude.md` (nur Analyse).
- Wichtigste Befunde: Premieren-Bewertung `outcomeTV` existiert (einmalig, 0,4×Gesamtmarkt-Quote + 0,6×Ergebnis); Franchise-Felder vorbereitet, aber ungenutzt; „Blockbuster“ nur Achievement; höheres Drehbuch-Ergebnis wirkt kaum (Rechenbeispiele); Zielgruppen-Staffelung über vorhandenes `targetGroupAttractivityMod` abbildbar; Live-Abbruch bei verpasstem Termin im Code auskommentiert (TODO).

### 26.12.2026 nachts – EXT-001 Handout 03 (Wirtschaft), Drehbuch-Import
- Handout 03 (umfassende Wirtschaftsanalyse) abgelegt in `project/EXT-001/`. Bearbeitung: Code-Analyse plus **echte Messläufe**.
- Messwerkzeug: Stresstest-Modus um Schalter `-stresstest-economy` erweitert (`source/game.stresstest.bmx`). Schreibt tägliche Finanzen je Sender, Werbeverträge, jeden Werbespot mit vorausgehendem Programm, Eigenproduktionen und Ausstrahlungen in `logfiles/stresstest_*.csv`. **Nur Messung, keine Spielregel geändert**; ohne Schalter inaktiv.
- Wunsch Fabian: **Drehbuch-Import** (auch in neuer Partie, Preis 10.000 als Scherz, aber echter Import). Vorschlag im FEATURE_BACKLOG unter EXT-001. Wichtiger Befund dazu: Drehbücher werden zum vollen Preis zurückgekauft → Import-Preis = Rückkaufpreis, sonst Geldtrick.
- **Messläufe:** 2 Läufe (Seeds 1/2), je 60 Spieltage, 4 KI-Sender, KI synchron, Schwierigkeit Normal – **beide ohne Absturz** (je ≈ 87 min). Auswertung mit Skripten in `project/scripts/ext001_h3/`.
- **Antwort Handout 03:** `EXT-001_Handout-03_Antwort_Claude.md`, `EXT-001_Wirtschaftsformeln.md`, `EXT-001_Wirtschaftskennzahlen.csv` + 3 Begleit-CSV. Kernbefunde: Werbung ≈ 96–99 % der Einnahmen; Late Game Geldüberfluss (KI-Sender 11,8–23,6 Mio. nach 5 Jahren, kein Bankrott); Werbegeld hängt am Sendeplatz, nicht am Programm (Treppenfunktion); Eigenproduktionen: roh 128/154 „amortisiert“, mit Sendeplatz-Vergleich nur 21/154; Zuordnung Variante B exakt (Kontrollgleichung stimmt); Firmenerfahrung und Schwerpunkte größte Kostentreiber.
- Neue Befunde **OBS-009** (Drehbuch-Rückkauf zum vollen Preis), **OBS-010** (Sponsoring immer 0), **OBS-011** (Lizenzwert-Rechenrest offen).

---

## Nächste Schritte (Priorität nach Hauptziel)

1. **Fabian:** langer Lauf mit **vielen Eigenproduktionen** (Filme, Serien, Live; alle Rollen besetzen, Laien nehmen, Darsteller tauschen und entfernen). Bei Absturz: `logfiles` und `log.console.txt` **vor** dem Neustart sichern.
2. **Fabian (optional):** Windows-Stresstest über Nacht.
3. **Claude:** Windows-**Debug-Version** für den Besetzungstest bereitstellen. Sie meldet Fehler mit Datei und Zeile statt stumm abzustürzen.
4. **Claude:** danach BUG-003 (Speicherleck beim Laden).
5. Ergebnisse der ChatGPT-Runden (EXT-004/005/006) prüfen, sobald Fabian sie bringt.
