# TVTower – Personal Edition
## EXT-001 · Rückgabe-Handout 03 – Wirtschaftsanalyse und Geldbalancing

**Stand:** 26./27.12.2026 · **Von:** Claude → Fabian → ChatGPT
**Bezug:** `EXT-001_Handout-03_Wirtschaftsanalyse_und_Geldbalancing.md`; Handout 01/02 (Antworten in `project/EXT-001/`).
**Status:** reine Analyse. **Keine Spielregel, keine Daten, kein Balancing geändert.** Einzige Code-Ergänzung: ein Mess-Schalter im vorhandenen Stresstest-Modus (siehe 0.2), ohne Schalter inaktiv.

**Begleitdateien (alle in `project/EXT-001/`):**
- `EXT-001_Wirtschaftsformeln.md` – vollständige Ist-Formeln mit Fundstellen (Teil A) und Verweis auf Vorschläge.
- `EXT-001_Wirtschaftskennzahlen.csv` – Mess- und Rechendaten (Spalten in Abschnitt 10).
- `EXT-001_Wirtschaft_Testprojekte.csv` – 12 Testprojekte × 3 Varianten (berechnete Kosten).
- `EXT-001_Wirtschaft_Preisvarianten.csv` – Drehbuchpreis-Kandidaten.
- `EXT-001_Wirtschaft_Agenturdrehbuecher.csv` – alle 313 Drehbuch-Vorlagen mit Preisspanne und Erwartungswert.
- `scripts/ext001_h3/` – Auswerte- und Rechenskripte (Python, unabhängig nachrechenbar).

---

## 0. Testgrundlage

### 0.1 Stand
- Fork `Heraius/TVTower`, Branch `experiment/stresstest`, Code wie Original 0.8.3.2 plus Absturz-Fixes (keine Wirtschaftsänderung). Datenbank: Standard-Datenbank des Repos (`res/database/Default` inkl. `user/`).
- Schwierigkeit in den Messläufen: **Normal** (Standard der KI-Sender). Spieljahr 12 Tage.

### 0.2 Messläufe [V-TEST]
- Werkzeug: vorhandener Stresstest-Modus (`source/game.stresstest.bmx`), neuer Schalter `-stresstest-economy`. Er **schreibt nur** CSV-Dateien: Tagesfinanzen je Sender, jeder Werbevertrag (Ende/Scheitern), **jeder Werbespot mit dem Programm, das davor lief**, jede Eigenproduktion (Kostenaufschlüsselung, Werte, Lizenzwert), jede Ausstrahlung (Zuschauer, Quote, Verkaufswert) und am Ende alle Lizenzen.
- Konfiguration: neue Partie, **alle 4 Sender von der KI gesteuert**, KI synchron zur Spielzeit (`DEV_SYNC_AI_ON_TIME`, realistisches KI-Verhalten), Seeds **1 und 2**, je **60 Spieltage (= 5 Spieljahre, 1985–1989)**, keine Speicher-/Lade-Zyklen. Laufzeit je Lauf ≈ 87 Minuten.
- **Grenzen:** Es spielen nur KI-Sender. Die KI produziert fast nur günstige Dokumentations-Episoden; Filme mit Stars, Live-Shows und Serien mit hohem Budget kommen kaum vor. 200–1.000 Monte-Carlo-Läufe sind mit ≈ 87 min je Lauf nicht machbar (Ziel im Handout ausdrücklich „kein Muss“). Deshalb: 2 reale Läufe + exakte Nachrechnung der Formeln für die Testprojekte.
- Reproduzieren: `SYNC_AI=1 BIN=./TVTower_econ ./run.sh econ_sync_s1 7100 900 -stresstest-days=60 -stresstest-reload=0 -stresstest-economy -stresstest-seed=1` (Linux, `run.sh` aus dem Testaufbau), danach `python3 analyse_runs.py econ_sync_s1 econ_sync_s2`.

---

## 1. Zusammenfassung – wichtigste Erkenntnisse

1. **Werbung ist fast die ganze Wirtschaft.** In allen Phasen stammen ≈ 96–99 % der laufenden Einnahmen (ohne Kredite) aus Werbeprämien. Call-in und Sponsoring brachten in den Läufen 0 (Sponsoring ist im Code nicht umgesetzt) [V-TEST, V-CODE].
2. **Kein Geldmangel im Late Game, eher Überfluss.** Alle 8 KI-Sender hatten nach 5 Spieljahren 11,8–23,6 Mio. auf dem Konto, kein Bankrott; der operative Tagessaldo war in jeder Phase positiv (früh ≈ +72.000, mittel ≈ +186.000, spät ≈ +436.000 je Tag). Die Kosten wachsen mit (spät Sendetechnik ≈ 4,5 Mio. je Tag) [V-TEST].
3. **Werbegeld gehört zum Sendeplatz, nicht zum Programm.** Bei gleicher Reichweite und Uhrzeit zahlt ein Spot nach einer gekauften Lizenz fast so viel wie nach einer Eigenproduktion. Zuschauer über dem Vertragsminimum bringen kein Geld (Treppenfunktion) [V-TEST, V-CODE].
4. **Amortisation braucht einen Vergleichswert.** Rohzuordnung: 128 von 154 KI-Eigenproduktionen decken ihre Kosten; mit Abzug dessen, was der Sendeplatz ohnehin gebracht hätte, nur **21 von 154** [V-TEST].
5. **Zuordnung Variante B funktioniert exakt** (Kontrollgleichung 2,61 Mrd. = 2,61 Mrd.) und braucht nur wenige Zahlen je Vertrag und Lizenz [V-TEST].
6. **Kostentreiber Produktion:** Firmenerfahrung (0 → 25 % = Honorar ×9) und Schwerpunktpunkte (Verdopplung je Punkt). Darsteller ohne Erfahrung kosten fast nur die Grundgage. Drehbuchpreise der Agentur sind Zufall aus einer Spanne, **ohne** Bezug zur Qualität [V-CODE, V-DATA].
7. **Lizenzwert ist keine Einnahme und bei Eigenproduktionen klein** (Ende Median 33.000); die KI verkauft Eigenproduktionen praktisch nie. Ein Rechenrest in der Preisformel ist offen (OBS-011) [V-TEST, O].
8. **Gefahr Geldtrick:** Drehbücher werden zum vollen Preis zurückgekauft. Selbst geschriebene/importierte Drehbücher dürfen höchstens ihren Kaufpreis zurückbringen (OBS-009) [V-CODE].
9. **Vorschläge (keine Freigabe):** Drehbuchpreis V2 (knickend ab 70 %), Zielgruppen-Aufschlag proportional zum Bevölkerungsanteil, Blockbuster +50 % ohne Erstattung, Hype über den vorhandenen Trailer-Bonus (bis +50 % Attraktivität), Franchise-Recht mit Laufzeit [H].
10. **Handlungsbedarf vor einer Umsetzung:** Entscheidungen 1–8 in Abschnitt 10.

---

## 2. F3-01 – Wirtschaftliches Ist-System

### F3-01.1 Startkapital, Kredit, Insolvenz [V-CODE]
Vollständig in `EXT-001_Wirtschaftsformeln.md` A1. Kurz: Normal 250.000 Startgeld + 500.000 Startkredit, Rahmen 600.000 (wächst mit dem Firmenwert, × Laune des Chefs 0–2). **Kreditzins 5 % je Spieltag** auf den höchsten Kreditstand des Vortags, Guthabenzins 1 % je Tag (max. 1 Mio./Tag), Dispo 10 % je Tag. Bankrott nach **drei aufeinanderfolgenden negativen Tagesabschlüssen**. Keine weiteren Hilfen außer Erfolgs-Belohnungen (Achievements).

### F3-01.2 Fixkosten [V-CODE, Höhe V-TEST]
| Posten | Buchung | Formel/Änderung |
|---|---|---|
| Sendetechnik (Masten/Kabel/Satellit) | täglich 00:00 | Summe der beim Kauf festgeschriebenen Betriebskosten; Masten +3 %/Jahr bis +40 % |
| Kreditzins | täglich 00:00 | 5 % × höchster Kredit des Vortags |
| Nachrichtenabos | täglich 00:00 | je Thema 10.000 / 25.000 / 50.000 (Stufe 1/2/3) |
| Raummiete | täglich 00:00 | je gemietetem Raum; Grundräume der Sender sind Eigentum (in den Läufen 0) |
| Dispozins | täglich 00:00 | 10 % × negativer Kontostand |
Personal (Moderatoren, Mitarbeiter) hat **keine laufenden Kosten** [N]; Gagen fallen nur je Produktion an.

### F3-01.3 Variable Ausgaben und Einnahmen [V-CODE]
| Art | Auslöser / Zeitpunkt | Formel | Typ |
|---|---|---|---|
| Lizenzkauf | Kauf im Filmhändler / Auktion | Lizenzwert (A5) | einmalige Investition (Vermögenswert) |
| Lizenzverkauf | Verkauf an Händler | aktueller Lizenzwert zur Stufe beim Kauf | Einnahme |
| Drehbuchkauf / -verkauf | Agentur | fester Preis / **voller Preis zurück** | Investition / Einnahme |
| Produktion | Konzept bestätigt (10 %) / Drehbeginn (90 %, Zwang) | Gagen + Firma + Schwerpunkte | Investition |
| Sendestation | Kauf / Verkauf | Kaufpreis; Verkaufspreis | Investition / Einnahme |
| Sendelizenz (Bundesland) | Kauf | Preis × 0,8 (Normal) | Investition |
| Nachrichten | Kauf einer Meldung | Meldungspreis | laufend |
| Werbeprämie | **letzter erfolgreicher Spot** | Preis × Spots (A6) | Einnahme |
| Vertragsstrafe | Laufzeitende 00:00 | Strafpreis × offene Spots | Ausgabe |
| Dauerwerbesendung | je Ausstrahlung | Zuschauer × Erlös je Zuschauer | Einnahme |
| Call-in (PAID) | je gesendetem Block | A7 | Einnahme |
| Achievements | bei Erfüllung | Belohnung | Einnahme |
| Zinsen | täglich | A1 | Einnahme/Ausgabe |
Bloße **Wertänderungen** (Lizenzwert sinkt durch Ausstrahlung/Alter, Studio-/Firmenerfahrung) sind **keine Buchung** [V-CODE].

### F3-01.4 Geldkreislauf [V-CODE, V-TEST]
- **Geld entsteht** aus Werbeprämien, Call-in, Dauerwerbung, Guthabenzins, Achievements, Startkredit. **Geld verschwindet** in Lizenzkäufen, Stationen, Gebühren, Gagen, Firmen, Nachrichten, Zinsen, Strafen. Es gibt **keine Übertragung zwischen Sendern** (Ausnahme: Auktion – Geld geht an das System, nicht an Mitspieler).
- **Lizenzhandel:** Der Händler kauft zum aktuellen Wert zurück, gerechnet mit der Reichweitenstufe **beim Kauf**. Ausstrahlung und Alter senken den Wert, daher ist Kaufen→Senden→Verkaufen meist ein Verlust; ein Gewinn durch spätere Reichweitensteigerung ist ausgeschlossen [V-CODE]. **Drehbücher** dagegen werden zum vollen Preis zurückgekauft (OBS-009).
- **Globale Faktoren:** Schwierigkeit (Preis-, Werbe-, Miet-, Technikfaktoren), Reichweite (Werbung, Lizenzpreis-Stufe, Call-in), Jahr (Masten teurer, Programme altern). **Keine allgemeine Inflation** [N].
- **Late Game:** **Überfluss belegt** [V-TEST]: Kontostände spät Median 9,2 Mio., am Ende 11,8–23,6 Mio. je KI-Sender; Werbeprämien spät ≈ 9,6 Mio./Tag gegenüber Sendetechnik ≈ 4,5 Mio./Tag. Guthabenzins brachte spät nur ≈ 47.000/Tag (die KI investiert ihr Geld). Liquiditätsengpässe gab es nur kurz nach großen Käufen. Einschränkung: nur KI-Sender; ein menschlicher Spieler kann anders wirtschaften.

### F3-01.5 Buchungsklassen und Referenzen [V-CODE]
- 24 Buchungstypen (`TVTPlayerFinanceEntryType`, z. B. `PAY_PRODUCTIONSTUFF`, `EARN_ADPROFIT`, `PAY_PENALTY`); Tageskonten je Kategorie (`TPlayerFinance`, Felder siehe CSV-Spalten `income_*`/`expense_*`), dauerhaft je Tag gespeichert.
- Einzelbuchungen mit Objekt-Referenz (`TPlayerFinanceHistoryEntry`: Lizenz, Vertrag, Drehbuch, Raum, Nachricht) werden **nach 2 Spieltagen gelöscht**.
- **Fehlende Referenzen:** Produktionszahlungen (`PAY_PRODUCTIONSTUFF`) ohne Produktion/Drehbuch; Werbeprämie nur mit Vertrag, **nicht** mit den Programmen der Spots; Spot→Programm-Zuordnung nirgends gespeichert; Sendestationskosten nur als Tagessumme.

### F3-01.6 Kennzahlen je Phase [V-TEST]
Phasen nach tatsächlicher Reichweite (Reichweitenstufe der Lizenzpreise), nicht nach Tagen. „Angeschlagen“ = Sender-Tage mit negativem Kontostand oder Dispozins. Mittelwerte je Sender-Tag, beide Läufe zusammen; Kreditaufnahme/-tilgung getrennt.

| Kennzahl | früh (<2,5 Mio. Empf.) | mittel (2,5–12,5 Mio.) | spät (≥12,5 Mio.) | angeschlagen (Konto im Minus) |
|---|---|---|---|---|
| Sender-Tage (n) | 81 | 155 | 236 | 10 |
| Kontostand (Median) | 407.959 | 1.337.425 | 9.204.004 | 1.411.610 |
| Kredit (Median) | 259.000 | 186.812 | 417.792 | 393.760 |
| Empfänger (Median) | 1.733.035 | 5.778.675 | 28.900.751 | 6.605.627 |
| Werbeprämien (Mittel/Tag) | 437.377 | 1.965.974 | 9.626.487 | 4.391.550 |
| Call-in (Mittel/Tag) | 0 | 0 | 0 | 0 |
| Sponsoring (Mittel/Tag) | 0 | 0 | 0 | 0 |
| Lizenzverkauf (Mittel/Tag) | 5.926 | 19.176 | 33.124 | 14.200 |
| Drehbuchverkauf (Mittel/Tag) | 0 | 0 | 0 | 0 |
| Stationsverkauf (Mittel/Tag) | 0 | 0 | -6.483 | 0 |
| Sonstiges (Mittel/Tag) | 2.099 | 2.645 | 1.970 | 0 |
| Achievements/Belohnungen (Mittel/Tag) | 6.173 | 42.097 | 44.492 | 50.000 |
| Guthabenzins (Mittel/Tag) | 2.823 | 8.054 | 46.819 | 0 |
| Kredit aufgenommen (Mittel/Tag) | 7.519 | 200.064 | 797.672 | 467.327 |
| Lizenzkauf (Mittel/Tag) | 114.753 | 433.597 | 1.304.678 | 118.900 |
| Stationskauf/Sendelizenzen (Mittel/Tag) | 91.049 | 433.581 | 2.091.441 | 120.500 |
| Drehbuchkauf (Mittel/Tag) | 3.344 | 7.016 | 14.380 | 4.700 |
| Produktion (Mittel/Tag) | 22.547 | 33.288 | 290.890 | 158.134 |
| Vertragsstrafen (Mittel/Tag) | 5.815 | 29.887 | 138.390 | 285.500 |
| Raummiete (Mittel/Tag) | 0 | 0 | 0 | 0 |
| Nachrichten (Meldungen) (Mittel/Tag) | 55.836 | 160.123 | 698.879 | 226.470 |
| Nachrichtenabos (Mittel/Tag) | 26.173 | 59.032 | 182.606 | 79.000 |
| Sendetechnik Betrieb (Mittel/Tag) | 42.432 | 669.485 | 4.509.631 | 1.661.375 |
| Sonstiges (Ausgabe) (Mittel/Tag) | 3.086 | 6.000 | 8.771 | 0 |
| Kreditzins (Mittel/Tag) | 17.042 | 19.669 | 69.431 | 33.955 |
| Dispozins (Mittel/Tag) | 71 | 726 | 941 | 34.027 |
| Kredit getilgt (Mittel/Tag) | 53.442 | 182.979 | 781.387 | 346.752 |
| operativer Saldo/Tag (Mittel; ohne Kreditaufnahme/-tilgung) | 72.248 | 185.542 | 436.373 | 1.733.190 |

- Mögliche Zuschauer: Empfänger × Einschaltanteil der Stunde; gemessene Zuschauer je Ausstrahlung siehe F3-03.7.
- „Angeschlagen“ waren nur kurze Liquiditätsdellen nach großen Stations- oder Lizenzkäufen und Vertragsstrafen (10 Sender-Tage); **kein Bankrott**, operativ blieb der Saldo positiv.
- Übliches Produktionsbudget (gemessen, Ausgaben für Produktion je Tag): früh ≈ 23.000, mittel ≈ 33.000, spät ≈ 291.000; das Konto erlaubt spät Einzelprojekte im Millionenbereich.

### F3-01.7 Verlauf je Sender (Baseline-Profil) [V-TEST]
T = Spieltag seit Start (12 = 1 Spieljahr).

- Lauf s1, Sender 1: T0: Geld 345.500, Kredit 490.000, Empf. 1.3 Mio., Eigenprod. 0; T12: Geld 953.309, Kredit 181.962, Empf. 2.9 Mio., Eigenprod. 4; T24: Geld 2.200.606, Kredit 630.000, Empf. 8.6 Mio., Eigenprod. 7; T36: Geld 8.479.940, Kredit 449.741, Empf. 21.4 Mio., Eigenprod. 11; T48: Geld 9.040.282, Kredit 466.617, Empf. 36.0 Mio., Eigenprod. 13; T59: Geld 23.638.383, Kredit 272.732, Empf. 59.9 Mio., Eigenprod. 18
- Lauf s1, Sender 2: T0: Geld 448.125, Kredit 470.000, Empf. 1.3 Mio., Eigenprod. 0; T12: Geld 486.295, Kredit 642.250, Empf. 3.3 Mio., Eigenprod. 8; T24: Geld 3.238.920, Kredit 0, Empf. 8.0 Mio., Eigenprod. 8; T36: Geld 4.366.217, Kredit 0, Empf. 16.2 Mio., Eigenprod. 9; T48: Geld 12.561.171, Kredit 787.784, Empf. 32.6 Mio., Eigenprod. 13; T59: Geld 17.610.628, Kredit 1.835.088, Empf. 59.1 Mio., Eigenprod. 19
- Lauf s1, Sender 3: T0: Geld 359.675, Kredit 480.000, Empf. 1.3 Mio., Eigenprod. 0; T12: Geld 687.195, Kredit 298.290, Empf. 3.2 Mio., Eigenprod. 1; T24: Geld 1.510.614, Kredit 369.556, Empf. 7.7 Mio., Eigenprod. 8; T36: Geld 6.647.202, Kredit 412.877, Empf. 17.1 Mio., Eigenprod. 22; T48: Geld 8.837.221, Kredit 0, Empf. 27.1 Mio., Eigenprod. 26; T59: Geld 11.836.372, Kredit 687.932, Empf. 47.3 Mio., Eigenprod. 31
- Lauf s1, Sender 4: T0: Geld 375.100, Kredit 490.000, Empf. 1.3 Mio., Eigenprod. 0; T12: Geld 517.093, Kredit 0, Empf. 2.8 Mio., Eigenprod. 2; T24: Geld 1.395.769, Kredit 0, Empf. 7.5 Mio., Eigenprod. 2; T36: Geld 7.529.882, Kredit 524.288, Empf. 15.1 Mio., Eigenprod. 5; T48: Geld 9.279.811, Kredit 0, Empf. 29.5 Mio., Eigenprod. 13; T59: Geld 18.297.089, Kredit 1.835.088, Empf. 50.2 Mio., Eigenprod. 22
- Lauf s2, Sender 1: T0: Geld 384.850, Kredit 490.000, Empf. 1.3 Mio., Eigenprod. 0; T12: Geld 1.305.122, Kredit 382.800, Empf. 3.6 Mio., Eigenprod. 1; T24: Geld 3.823.989, Kredit 0, Empf. 13.4 Mio., Eigenprod. 1; T36: Geld 7.309.160, Kredit 265.752, Empf. 24.1 Mio., Eigenprod. 8; T48: Geld 15.850.601, Kredit 0, Empf. 37.7 Mio., Eigenprod. 11; T59: Geld 20.986.253, Kredit 1.415.578, Empf. 65.2 Mio., Eigenprod. 13
- Lauf s2, Sender 2: T0: Geld 399.650, Kredit 470.000, Empf. 1.3 Mio., Eigenprod. 0; T12: Geld 689.398, Kredit 0, Empf. 2.4 Mio., Eigenprod. 5; T24: Geld 2.023.017, Kredit 149.763, Empf. 6.5 Mio., Eigenprod. 8; T36: Geld 5.111.003, Kredit 0, Empf. 16.1 Mio., Eigenprod. 11; T48: Geld 11.216.759, Kredit 1.916.329, Empf. 26.2 Mio., Eigenprod. 17; T59: Geld 13.265.597, Kredit 0, Empf. 36.2 Mio., Eigenprod. 24
- Lauf s2, Sender 3: T0: Geld 33.850, Kredit 480.000, Empf. 1.3 Mio., Eigenprod. 0; T12: Geld 474.714, Kredit 94.428, Empf. 1.8 Mio., Eigenprod. 7; T24: Geld 1.067.627, Kredit 553.320, Empf. 6.1 Mio., Eigenprod. 7; T36: Geld 5.562.697, Kredit 0, Empf. 16.4 Mio., Eigenprod. 7; T48: Geld 9.178.397, Kredit 3.229.410, Empf. 36.1 Mio., Eigenprod. 7; T59: Geld 16.897.623, Kredit 565.162, Empf. 59.0 Mio., Eigenprod. 10
- Lauf s2, Sender 4: T0: Geld 313.250, Kredit 470.000, Empf. 1.3 Mio., Eigenprod. 0; T12: Geld 498.682, Kredit 0, Empf. 2.6 Mio., Eigenprod. 6; T24: Geld 1.169.431, Kredit 481.472, Empf. 6.6 Mio., Eigenprod. 8; T36: Geld 4.787.130, Kredit 1.246.249, Empf. 18.1 Mio., Eigenprod. 9; T48: Geld 13.795.521, Kredit 2.395.411, Empf. 33.7 Mio., Eigenprod. 4; T59: Geld 20.494.617, Kredit 0, Empf. 57.3 Mio., Eigenprod. 4

- Werbeverträge je Sender: ≈ 3.946 Verträge in 2 × 60 Tagen × 4 Sender ≈ **8 Verträge je Sender und Tag**; Eigenproduktionen: 154 (KI, beide Läufe) – Ende: 4 bis 31 eigene Lizenzen je Sender.

---

## 3. F3-02 – Drehbuch-, Produktions- und Lizenzpreise

### F3-02.1 Preise der Drehbuchagentur [V-DATA, V-CODE]
Echte Preisabhängigkeit im Code: **keine** (Zufall aus Spanne der Vorlage). Nur Korrelationen in den Vorlagendaten. Erwartungswert je Vorlage aus `BiasedRandRange` (Formel in Wirtschaftsformeln A3), alle 313 Vorlagen der obersten Ebene (ungewichtet; Kaufhäufigkeit wird nirgends gezählt [N]):

| Format | n | min | P25 | Median | P75 | P90 | max | Median je Block | Median je Folge |
|---|---|---|---|---|---|---|---|---|---|
| Film | 157 | 8.167 | 150.000 | 225.000 | 225.000 | 225.000 | 231.670 | 77.223 | – |
| Serie | 97 | 1.236 | 281.250 | 562.500 | 1.350.000 | 2.396.250 | 5.285.551 | 62.500 | 112.500 |
| Show (live) | 41 | 2.000 | 4.000 | 13.777 | 75.000 | 150.000 | 486.117 | 4.646 | 6.969 |
| Reportage (live) | 7 | 22.500 | 33.750 | 75.000 | 112.500 | 370.000 | 700.000 | 75.000 | – |
| Reportage | 6 | 4.325 | 5.144 | 8.784 | 11.068 | 35.534 | 60.000 | 3.470 | – |
| Show | 2 | 2.550 | 8.628 | 14.707 | 20.785 | 24.433 | 26.864 | 9.592 | – |
| Event (live) | 2 | 225.000 | 239.062 | 253.125 | 267.188 | 275.625 | 281.250 | 56.250 | 56.250 |
| Sonstiges | 1 | 3.487.500 | 3.487.500 | 3.487.500 | 3.487.500 | 3.487.500 | 3.487.500 | 112.500 | 112.500 |

(„live“ = Vorlage mit Live-Flag. Erwartungswerte, nicht einzelne Zufallspreise.)

- Normiert: Film ≈ 77.000 je Block (Median), Serien-Episode ≈ 112.500 je Folge (nach ×0,75).
- **Korrelation des Preises** (Filme, n = 157): Ergebnis +0,18, Kritik +0,07, Tempo +0,08, Potenzial −0,05, Blöcke −0,07, Rollenzahl **+0,52**. Serien: Ergebnis +0,31, Rollen +0,29. → Qualität ist in den Daten kaum eingepreist; Rollenzahl am ehesten.
- Typische Agentur-Werte: Filme Median 50/50/50/50 (Ergebnis/Kritik/Tempo/Potenzial), Serien 50/55/50/50, Shows 31/35/39/35, Reportagen 45/60/45/45.
- Ausreißer: Serien bis 5,3 Mio. (lange Serien, viele Episoden), eine Sammlung („Sonstiges“) 3,5 Mio., Live-Shows ab 2.000.

### F3-02.2 Vollständige Produktionskosten [V-CODE]
Formeln: Wirtschaftsformeln A4. **Zwingend:** Gagen aller Pflichtrollen, Firmenhonorar, ≥ 1 Schwerpunktpunkt. **Optional:** weitere Schwerpunktpunkte. **Keine** Studiomiete je Produktion (Studio = gemieteter Raum mit Tagesmiete), keine Zeitkosten, keine Überziehungskosten.

**Schwerpunktkosten (eine Kategorie):**

| Punkte | 1 Block | 2 Blöcke | 3 Blöcke | ab 4 Blöcke |
|---|---|---|---|---|
| 1 | 750 | 1.000 | 1.150 | 1.200 |
| 2 | 2.250 | 3.000 | 3.450 | 3.600 |
| 3 | 5.250 | 7.000 | 8.050 | 8.400 |
| 4 | 11.250 | 15.000 | 17.250 | 18.000 |
| 5 | 23.250 | 31.000 | 35.650 | 37.200 |
| 6 | 47.250 | 63.000 | 72.450 | 75.600 |
| 7 | 95.250 | 127.000 | 146.050 | 152.400 |
| 8 | 191.250 | 255.000 | 293.250 | 306.000 |
| 9 | 383.250 | 511.000 | 587.650 | 613.200 |
| 10 | 767.250 | 1.023.000 | 1.176.450 | 1.227.600 |

Verfügbare Punkte je Firmenstufe: 1 → 6, 2 → 11, 3 → 15, 5 → 25, 8 → 35, 10 → 42, 15 → 54, 20 → 60. **Gleiche Punktzahl, 2 Blöcke:** 6 Punkte verteilt 6.000, gebündelt in einer Kategorie 63.000; 24 Punkte als 6×4 = 90.000, als 4×6 = 252.000; alle 60 Punkte = 6,1 Mio. → Verteilen ist fast immer billiger; erst die letzten Punkte je Kategorie sind teuer.
**≥ 4 Blöcke:** Nur Schwerpunkt-Basis (1.200) und Drehzeitfaktor (×1,4) deckeln ab 4 Blöcken; Gagen (`0,25 + 0,75 b`) und Firma (`0,3 + 0,7 b`) wachsen linear weiter. Keine weitere Sonderbehandlung [V-CODE]. Keine globale Korrektur vorgeschlagen.

**Gage eines Darstellers** (Eigenschaften je 0,5, Ruhm 0,5): Laie 7.000 (1 Bl.) / 13.000 (2 Bl.); Prominenter ohne Erfahrung 11.000 / 20.000; 25 % Erfahrung 26.000 / 45.000; 50 % 75.000 / 130.000; 100 % 180.000 / 320.000. Grund: Der dynamische Anteil wird mit `sin(xp·180°−90°)+1` multipliziert (0 bei 0 % Erfahrung). **Unerfahrene Stars sind so billig wie Laien +50 %.**

**Firmenhonorar** (ohne Sympathie): Erfahrung 0 % → 30.000 (1 Bl.) / 51.000 (2 Bl.); 25 % → 280.000 / 476.000; 50 % → 530.000 / 901.000; 100 % → 1,03 Mio. / 1,75 Mio. **Die Firmenerfahrung ist der stärkste Kostentreiber** (Faktor `1 + 100 × xp`).

### F3-02.3 Kostenzeitpunkte [V-CODE]
| Zeitpunkt | Buchung | vermeidbar? |
|---|---|---|
| Drehbuch gekauft | voller Preis | ja – **voller Rückkauf** durch Agentur, solange kein Konzept daran hängt |
| Konzept „bestätigt“ | 10 % Anzahlung (scheitert bei zu wenig Geld) | versunken (keine Rückerstattung gefunden) [V-CODE `PayDeposit`] |
| Drehbeginn | 90 % Rest als **Zwangszahlung** (Konto darf negativ werden) | versunken |
| Drehdauer überschritten / Abbruch / Sabotage | **keine** Kosten- oder Rückerstattungsregel [N] | – |
| Live-Vorproduktion | gleiche Zahlungen; Live-Abbruch bei verpasstem Termin ist im Code **auskommentiert** (Handout 02) | – |
- Gagen/Firmenkosten werden beim Fixieren der Kosten (`CalculateCosts`) berechnet und danach nicht mehr geändert. **Rundung:** Gage wird **nach** Sympathie-Rabatt und Blockfaktor „schön“ gerundet; das Firmenhonorar wird **nicht** gerundet; Summe = int.

### F3-02.4 Serie [V-CODE]
- Drehbuch: Σ Episodenpreise × 0,75 (nur der **Drehbuchpreis**).
- Produktion **je Folge** voll: eigene Gagen, eigene Firma, eigene Schwerpunkte; nur die **Drehzeit** ist ×0,75. Kein Serienrabatt auf Produktionskosten [V-CODE].
- Serienkopf: keine eigenen Kosten; Lizenz = Σ Folgen × 0,90; als Ganzes nicht handelbar.

### F3-02.5 Gekaufte Lizenz vs. Eigenproduktion [V-CODE, V-TEST]
- Kauf: Lizenzwert (A5) × Schwierigkeit (Normal 1,0) × Reichweitenstufe (0,5 / 0,65 / 0,85 / 1,10 …). **Kein Ausstrahlungslimit** bei normalen Lizenzen, **keine Laufzeit** – die Lizenz gehört dem Sender, bis er sie verkauft. Auktionen: Gebot ersetzt den Preis (Faktor), Differenz bei Überbieten zurück.
- Eigenproduktion: gleiche Wertformel, aber **ohne Schwierigkeitsfaktor**, in 10 % der Fälle ±5…20 % Preiszufall; erst nach der ersten Ausstrahlung verkäuflich; Ausstrahlungslimit nur, wenn das Drehbuch eines vorgibt (Live-Events 1–2).
- **Der Lizenzwert ist keine Einnahme.** Erst ein Verkauf bucht Geld.
- **Gemessen:** Am Laufende: Eigenproduktion: n=123, Verkaufswert Median 33.000, qRaw Median 0.36, Ausstrahlungen Median 1.0, maxAktualität Median 0.83; gekauft: n=811, Verkaufswert Median 60.000, qRaw Median 0.54, Ausstrahlungen Median 4.0, maxAktualität Median 0.52. Bei Fertigstellung z. B. KI-Doku-Folge Median 170.000 bei 337.300 Kosten, Live-Formate 28.000–77.500 bei 114.000–810.000 Kosten; einzelne Filme 575.000–1,3 Mio. bei 0,6–1,4 Mio. Kosten (Tabelle F3-02.6). Nach der ersten Ausstrahlung fiel die Aktualität einer Doku-Folge auf 0 und der Verkaufswert auf etwa ein Viertel. **Eigenproduktionen wurden von der KI praktisch nie verkauft.**
- **Offener Punkt [O]:** Eine Handnachrechnung der Preisformel für eine gemessene Dokumentations-Folge (qRaw 0,439, maxAktualität 0,962, Aktualität 0) ergibt ≈ 71.000, gemessen wurden 17.000. Es wirkt also noch ein Faktor, den ich im Code nicht gefunden habe. Für Modelle bitte die **gemessenen** Lizenzwerte verwenden; ich kläre das bei Bedarf mit einer Diagnoseausgabe.

### F3-02.6 Zwölf Gesamtkalkulationen [berechnet aus V-CODE-Formeln]
Annahmen (reproduzierbar, `calc_costs.py --projects`): **schwach** = Laien, neue Firma (Erfahrung 0, Stufe 1, 6 Punkte); **gut** = Prominente mit 25 % Erfahrung (Eigenschaften 0,5, Ruhm 0,4), Firma 5 % Erfahrung, Stufe 5 (25 Punkte); **stark** = Prominente mit 50 % Erfahrung (Eigenschaften 0,6, Ruhm 0,6), Firma 15 % Erfahrung, Stufe 10 (42 Punkte). Punkte gleichmäßig auf 6 Kategorien. Ohne Sympathie, Preisfaktor 1,0. **Drehbuchpreis kommt hinzu** (Agentur-Median: Film 2 Bl. 225.000, Episode 112.500, Live-Show 13.800, Reportage 8.800).

| Projekt | Variante | Gagen | Firma | Schwerpunkte (Punkte) | Produktion gesamt | Anzahlung |
|---|---|---|---|---|---|---|
| P01 1-Block-Komödie (Film) | schwach | 26.000 | 30.000 | 4.500 (6) | 60.500 | 6.050 |
| P01 1-Block-Komödie (Film) | gut | 99.000 | 80.000 | 79.500 (25) | 258.500 | 25.850 |
| P01 1-Block-Komödie (Film) | stark | 258.000 | 180.000 | 571.500 (42) | 1.009.500 | 100.950 |
| P02 2-Block-Actionfilm | schwach | 66.500 | 51.000 | 6.000 (6) | 123.500 | 12.350 |
| P02 2-Block-Actionfilm | gut | 237.000 | 136.000 | 106.000 (25) | 479.000 | 47.900 |
| P02 2-Block-Actionfilm | stark | 645.000 | 306.000 | 762.000 (42) | 1.713.000 | 171.300 |
| P03 4-Block-Monumentalfilm | schwach | 172.000 | 93.000 | 7.200 (6) | 272.200 | 27.220 |
| P03 4-Block-Monumentalfilm | gut | 649.000 | 248.000 | 127.200 (25) | 1.024.200 | 102.420 |
| P03 4-Block-Monumentalfilm | stark | 1.700.000 | 558.000 | 914.400 (42) | 3.172.400 | 317.240 |
| P04 6-Block-Monumentalfilm | schwach | 255.000 | 135.000 | 7.200 (6) | 397.200 | 39.720 |
| P04 6-Block-Monumentalfilm | gut | 990.000 | 360.000 | 127.200 (25) | 1.477.200 | 147.720 |
| P04 6-Block-Monumentalfilm | stark | 2.480.000 | 810.000 | 914.400 (42) | 4.204.400 | 420.440 |
| P05 Dokumentation 1 Block | schwach | 8.500 | 30.000 | 4.500 (6) | 43.000 | 4.300 |
| P05 Dokumentation 1 Block | gut | 29.500 | 80.000 | 79.500 (25) | 189.000 | 18.900 |
| P05 Dokumentation 1 Block | stark | 65.000 | 180.000 | 571.500 (42) | 816.500 | 81.650 |
| P06 Serie 1 Block, je Folge (×3) | schwach | 26.000 | 30.000 | 4.500 (6) | 60.500 | 6.050 |
| P06 Serie 1 Block, je Folge (×3) | gut | 99.000 | 80.000 | 79.500 (25) | 258.500 | 25.850 |
| P06 Serie 1 Block, je Folge (×3) | stark | 258.000 | 180.000 | 571.500 (42) | 1.009.500 | 100.950 |
| P07 Serie 3 Blöcke, je Folge (×3) | schwach | 66.000 | 72.000 | 6.900 (6) | 144.900 | 14.490 |
| P07 Serie 3 Blöcke, je Folge (×3) | gut | 250.000 | 192.000 | 121.900 (25) | 563.900 | 56.390 |
| P07 Serie 3 Blöcke, je Folge (×3) | stark | 640.000 | 432.000 | 876.300 (42) | 1.948.300 | 194.830 |
| P08 Aufgezeichnete Show 1 Block | schwach | 4.500 | 30.000 | 4.500 (6) | 39.000 | 3.900 |
| P08 Aufgezeichnete Show 1 Block | gut | 27.000 | 80.000 | 79.500 (25) | 186.500 | 18.650 |
| P08 Aufgezeichnete Show 1 Block | stark | 66.000 | 180.000 | 571.500 (42) | 817.500 | 81.750 |
| P09 Live-Show 1 Block | schwach | 4.500 | 30.000 | 4.500 (6) | 39.000 | 3.900 |
| P09 Live-Show 1 Block | gut | 27.000 | 80.000 | 79.500 (25) | 186.500 | 18.650 |
| P09 Live-Show 1 Block | stark | 66.000 | 180.000 | 571.500 (42) | 817.500 | 81.750 |
| P10 Live-Event 2 Blöcke (Ausstrahlungsgrenze 1) | schwach | 9.000 | 39.000 | 6.000 (6) | 54.000 | 5.400 |
| P10 Live-Event 2 Blöcke (Ausstrahlungsgrenze 1) | gut | 31.000 | 104.000 | 106.000 (25) | 241.000 | 24.100 |
| P10 Live-Event 2 Blöcke (Ausstrahlungsgrenze 1) | stark | 86.000 | 234.000 | 762.000 (42) | 1.082.000 | 108.200 |
| P11 Reportage 1 Block | schwach | 8.500 | 30.000 | 4.500 (6) | 43.000 | 4.300 |
| P11 Reportage 1 Block | gut | 29.500 | 80.000 | 79.500 (25) | 189.000 | 18.900 |
| P11 Reportage 1 Block | stark | 65.000 | 180.000 | 571.500 (42) | 816.500 | 81.650 |
| P12 1-Block-Call-in (PAID) | schwach | 2.500 | 30.000 | 4.500 (6) | 37.000 | 3.700 |
| P12 1-Block-Call-in (PAID) | gut | 11.000 | 80.000 | 79.500 (25) | 170.500 | 17.050 |
| P12 1-Block-Call-in (PAID) | stark | 34.000 | 180.000 | 571.500 (42) | 785.500 | 78.550 |

- Drehzeit, Qualität: Drehzeit nach `GetBaseProductionTime` (Handout 01 A6.2); erwartete Qualität hängt von Besetzungs-Eignung ab (Handout 02 Rechenbeispiele: schwache Besetzung Rohqualität ≈ 0,23, starke ≈ 0,93 bei Ergebnis 70). Lizenzwert: siehe F3-02.5 (gemessen deutlich unter den Kosten).
- **Nicht produzierbar als eigener Typ:** „1-Block-direktes Einnahmeformat“ nur über eine Drehbuch-Vorlage mit Flag PAID (in der Standard-Datenbank gibt es **keine** solche Drehbuch-Vorlage [V-DATA]; 12 PAID-Programme existieren nur als fertige Lizenzen).
- **Gemessene Eigenproduktionen der KI:** Spieler-Produktionen 154  Firmen-Produktionen für den Markt 135 (Median je Gruppe; „Qualität“ = Spielwert inkl. Frische-Bonus, bei Live vor der Ausstrahlung fast 0, weil das Ergebnis erst gesendet feststeht):

| Gruppe | n | Drehbuch | Gagen | Produktion (Firma+Schwerpunkte) | gesamt (ohne Drehbuch) | Drehzeit Std. | Qualität | Lizenzwert bei Fertigstellung |
|---|---|---|---|---|---|---|---|---|
| Einzel 1 Bl. Genre 3 | 1 | 24.500 | 55.000 | 35.250 | 82.250 | 9.0 | 0.38 | 120.000 |
| Einzel 2 Bl. Genre 12 | 1 | 11.100 | 382.500 | 327.660 | 631.690 | 28.0 | 0.52 | 575.000 |
| Einzel 2 Bl. Genre 2 | 2 | 10.850 | 373.500 | 528.180 | 835.430 | 47.0 | 0.43 | 690.000 |
| Einzel 2 Bl. Genre 301 | 1 | 8.500 | 65.000 | 60.000 | 117.000 | 9.0 | 0.32 | 160.000 |
| Einzel 2 Bl. Genre 7 | 1 | 7.800 | 271.000 | 649.550 | 863.850 | 50.0 | 0.56 | 1.200.000 |
| Einzel 3 Bl. Genre 1 | 1 | 21.800 | 113.000 | 445.829 | 508.629 | 35.0 | 0.27 | 210.000 |
| Einzel 3 Bl. Genre 16 | 2 | 56.400 | 217.000 | 174.619 | 319.039 | 20.0 | 0.44 | 765.000 |
| Einzel 3 Bl. Genre 18 | 1 | 11.200 | 78.500 | 80.049 | 116.049 | 16.0 | 0.27 | 170.000 |
| Einzel 4 Bl. Genre 1 | 1 | 16.400 | 440.000 | 1.101.089 | 1.444.349 | 64.0 | 0.41 | 1.300.000 |
| Einzel live 1 Bl. Genre 101 | 2 | 70.450 | 72.000 | 82.600 | 152.350 | 0.0 | 0.04 | 39.000 |
| Einzel live 1 Bl. Genre 104 | 1 | 74.200 | 22.500 | 361.350 | 370.050 | 0.0 | 0.06 | 39.000 |
| Einzel live 1 Bl. Genre 201 | 6 | 68.000 | 136.750 | 506.975 | 625.550 | 0.0 | 0.05 | 48.000 |
| Einzel live 1 Bl. Genre 204 | 24 | 370.200 | 67.625 | 470.325 | 612.425 | 0.0 | 0.05 | 57.500 |
| Einzel live 1 Bl. Genre 300 | 27 | 85.600 | 64.500 | 434.900 | 501.750 | 0.0 | 0.06 | 41.000 |
| Einzel live 1 Bl. Genre 301 | 6 | 84.500 | 186.000 | 621.000 | 810.675 | 0.0 | 0.06 | 77.500 |
| Einzel live 2 Bl. Genre 104 | 1 | 13.100 | 68.000 | 58.000 | 114.000 | 1.0 | 0.04 | 28.000 |
| Einzel live 3 Bl. Genre 104 | 1 | 15.200 | 84.500 | 80.049 | 122.049 | 2.0 | 0.03 | 36.000 |
| Episode 1 Bl. Genre 100 | 9 | 136.400 | 142.750 | 606.700 | 749.700 | 18.0 | 0.44 | 350.000 |
| Episode 1 Bl. Genre 2 | 5 | 75.800 | 284.000 | 411.350 | 647.350 | 36.0 | 0.68 | 1.400.000 |
| Episode 1 Bl. Genre 6 | 43 | 43.400 | 90.000 | 257.750 | 337.300 | 35.0 | 0.71 | 170.000 |
| Episode 2 Bl. Genre 6 | 18 | 46.300 | 187.500 | 343.145 | 532.260 | 34.5 | 0.68 | 250.000 |
| Markt (Firmen, Besitzer −1) | 135 | 147.300 | 266.000 | 158.010 | 372.000 | 18.0 | 0.39 | 300.000 |

---

## 4. F3-03 – Werbemarkt und tatsächliche Erlöse

### F3-03.1 Entstehung der Verträge [V-CODE]
Formel vollständig in Wirtschaftsformeln A6. Zufällig: Prämien- und Strafzufall (Gauß 0,8–1,2) je Vertrag, Auswahl aus dem Vorlagen-Pool. Dynamisch: Mindestzuschauer (Prozent × eigene Empfänger), Preis (je 1.000 Mindestzuschauer, sinkt mit Reichweitenanteil bis −30 %), Angebot (richtet sich nach Quoten und Image **aller** Sender). Vorlagen enthalten Spotzahl, Laufzeit (Tage), Mindestzuschauer-Anteil, Mindest-Image, Zielgruppe, Genre-/Flag-Bindung, Jahresfenster.
**Werbeblock vs. bezahltes Programm:** Ein Werbevertrag zahlt nur über Spots im Werbeblock (Gesamtprämie am Ende); als Dauerwerbesendung im Programmplatz zahlt er je Zuschauer sofort, kostet aber Image.

### F3-03.2 Wann zählt ein Spot, wann gibt es Geld [V-CODE]
- Spot läuft zur Werbeminute (xx:55). Geprüft wird gegen die **Zuschauer der laufenden Sendung in dieser Stunde** (`IsPassingRequirements`): Ausfall → gescheitert; zu wenig Zuschauer (bzw. Zielgruppe) → gescheitert; Genre/Flag des laufenden Programms falsch → gescheitert.
- Mehrstündige Filme: jede Stunde hat einen eigenen Werbeblock, geprüft wird jeweils die Stunde. Nachrichten laufen zur vollen Stunde als eigene Sendung; der Werbespot hängt an der Programmstunde.
- Geld: **erst beim letzten erfolgreichen Spot die ganze Prämie** (`Finish → EarnAdProfit`). Keine Teilzahlung, kein Geld je Spot. Überzählige geplante Spots werden entfernt. Laufzeitende mit offenen Spots → um 00:00 Strafe.
- Gemessen: 11.374 Spots in beiden Läufen, davon **14 gescheitert (0,1 %)**, keiner ohne Programm. Verträge gescheitert: 59 von 3.946 (1,5 %).

### F3-03.3 Reale Beispielverträge nach Reichweite [V-TEST]
„Prämie je Spot“ ist nur eine **Vergleichsgröße** (Gesamtprämie / Spots); ausgezahlt wird nur die Gesamtprämie.

| Reichweitenstufe | Verträge | davon gescheitert | Prämie/Vertrag Median | P10–P90 | Spots Median | Prämie je Spot Median | Prämie je 1000 Mindestzuschauer je Spot | Mindestzuschauer Median | Strafe Median (gescheitert, gezahlt) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 742 | 11 (1 %) | 42.000 | 19.000–102.000 | 3.0 | 18.000 | 1210.5 | 14.000 | 45.000 |
| 2 | 478 | 12 (3 %) | 105.000 | 42.500–260.000 | 3.0 | 40.000 | 1116.1 | 30.000 | 31.000 |
| 3 | 803 | 12 (1 %) | 255.000 | 100.000–640.000 | 3.0 | 95.000 | 1066.7 | 60.000 | 71.500 |
| 4 | 640 | 9 (1 %) | 560.000 | 230.000–1.320.000 | 3.0 | 220.000 | 931.0 | 170.000 | 600.000 |
| 5 | 679 | 9 (1 %) | 925.000 | 380.000–2.200.000 | 3.0 | 350.000 | 877.8 | 310.000 | 1.300.000 |
| 6 | 442 | 6 (1 %) | 1.390.000 | 545.000–2.932.500 | 3.0 | 512.500 | 765.3 | 475.000 | 1.700.000 |
| 7 | 162 | 0 (0 %) | 1.762.500 | 775.500–4.380.000 | 3.0 | 700.000 | 676.7 | 750.000 | – |

- Die Prämie je 1.000 Mindestzuschauer sinkt mit der Reichweite (1.210 → 677), wie die Formel `(1 − 0,3 × Anteil)` und das Agenturangebot erwarten lassen.
- Spot-Anzahl fast immer 3 (Median); Prämie je Vertrag wächst mit der Reichweite etwa linear.

- Ambitionierte Bedingungen: Die Strafe liegt im Median in der Größenordnung einer Prämie; gescheiterte Verträge waren bei der KI selten (1–3 %).

### F3-03.4 Was die Zuschauerzahl bestimmt (nur soweit für Erlöse nötig) [V-CODE; Verweis Handout 01/02]
- Zuschauer = Anteil der zu dieser Stunde fernsehenden Bevölkerung im **eigenen** Empfangsgebiet × Attraktivität im Vergleich zur Konkurrenz. Wirksam: Uhrzeit (Genre-Zeitfaktoren, Zielgruppen-Verfügbarkeit), Qualität × Aktualität, Genre-Beliebtheit, Zielgruppen-Attraktivität (bis ×2), **Trailer** (bis +50 %), Image, Zuschauerfluss vom Vorprogramm, Nachrichtenbrücke.
- Erlösrelevant ist die **absolute** Zahl gegenüber den Mindestzuschauern des Vertrags. Marktanteil zählt nur indirekt (Agentur-Angebot, Achievements, Premieren-Bewertung `outcomeTV`).
- **Treppenfunktion:** Zuschauer über dem Vertragsminimum bringen **kein** zusätzliches Geld im laufenden Vertrag. Mehr Zuschauer zahlen sich nur aus, wenn dadurch **größere Verträge** erfüllbar werden.

### F3-03.5 Direkte Einnahmeprogramme [V-CODE, V-DATA]
- **Call-in (PAID):** je Block `Zuschauer × (23 Tempo + 12 Kritik) × 0,15 × Aktualitätsanteil × Mod × (1 − 0,85 × Reichweitenanteil)`; höchstens 5,25 je Zuschauer bei Reichweite 0, sinkt mit Reichweite. Aktualität fällt bei PAID nur durch Ausstrahlungen (bis −80 % nach 10). 12 PAID-Programme in den Daten; **keine Drehbuch-Vorlage** mit PAID.
- Beispiel (Rechnung): Tempo 0,6, Kritik 0,3, frisch, Reichweite 5 Mio. von 80 Mio. → `(13,8 + 3,6) × 0,15 × (1 − 0,053) = 2,47` je Zuschauer → 100.000 Zuschauer = **247.000** je Block. Bei 40 Mio. Reichweite nur noch 1,51 je Zuschauer.
- **Vergleich Spotwerbung** (gleiche Stunde, gemessen): ein Spot bringt in Stufe 2 etwa 40.000 (Median, Vergleichsgröße), Mindestzuschauer ≈ 30.000. Ein Call-in mit 100.000 Zuschauern kann also **mehr als das Fünffache** eines Spots bringen und zusätzlich noch einen Werbespot im Werbeblock tragen [H, nicht im Spiel gemessen – die KI hat keine PAID-Lizenz gesendet].
- **Dauerwerbesendung:** `Zuschauer × Erlös je Zuschauer` (Vertragswert), Image-Abzug je Ausstrahlung.
- **Gewöhnliche Spielshow** ist **keine** direkte Einnahmesendung [V-CODE]: nur PAID-Programme verdienen je Zuschauer; Sponsoring liefert 0.
- **Wunsch „nur 1 Block, kein Blockbuster-Auftrag, kein Quotenzugpferd“:** technisch über das Drehbuch-Flag PAID + Blöcke = 1 abbildbar. Weil die Call-in-Formel Tempo und Kritik direkt in Geld umrechnet, würden hohe Wunschwerte hier **direkt Geld** bringen → Wunschwerte für PAID-Formate deckeln (Vorschlag: Tempo/Kritik je max. 60) [H].

### F3-03.6 Weitere realisierte Erlöse [V-CODE, V-TEST]
Lizenzverkauf (gemessen: kleine Beträge, siehe Tabellen), Drehbuchverkauf, Stationsverkauf, Achievements, Guthabenzins. **Pay-TV/VoD und Sponsoring existieren nicht** [N] – nicht in der Baseline.

### F3-03.7 Sendeplan ohne Eigenproduktionen [V-TEST]
Gemessen wird die **zugeordnete Werbeprämie je Spot** (Variante B), getrennt nach Herkunft des Programms in derselben Stunde:

| Reichweite | Uhrzeit | Programm | Spots | zugeordnete Prämie je Spot (Median) | Mittel |
|---|---|---|---|---|---|
| Stufe 1–2 | Nacht 0–5 | Eigenprod. | 29 | 11.000 | 14.957 |
| Stufe 1–2 | Nacht 0–5 | gekauft | 791 | 15.000 | 17.890 |
| Stufe 1–2 | Prime 19–23 | Eigenprod. | 65 | 46.000 | 60.938 |
| Stufe 1–2 | Prime 19–23 | gekauft | 656 | 38.000 | 48.848 |
| Stufe 1–2 | Tag 6–18 | Eigenprod. | 26 | 29.000 | 29.365 |
| Stufe 1–2 | Tag 6–18 | gekauft | 1867 | 21.000 | 26.403 |
| Stufe 3–4 | Nacht 0–5 | Eigenprod. | 27 | 75.000 | 100.593 |
| Stufe 3–4 | Nacht 0–5 | gekauft | 979 | 80.000 | 103.091 |
| Stufe 3–4 | Prime 19–23 | Eigenprod. | 96 | 365.000 | 348.542 |
| Stufe 3–4 | Prime 19–23 | gekauft | 763 | 250.000 | 287.299 |
| Stufe 3–4 | Tag 6–18 | Eigenprod. | 70 | 145.000 | 169.943 |
| Stufe 3–4 | Tag 6–18 | gekauft | 2174 | 130.000 | 148.993 |
| Stufe 5+ | Nacht 0–5 | Eigenprod. | 70 | 235.000 | 298.000 |
| Stufe 5+ | Nacht 0–5 | gekauft | 837 | 270.000 | 312.808 |
| Stufe 5+ | Prime 19–23 | Eigenprod. | 162 | 775.000 | 841.975 |
| Stufe 5+ | Prime 19–23 | gekauft | 598 | 800.000 | 855.844 |
| Stufe 5+ | Tag 6–18 | Eigenprod. | 131 | 390.000 | 438.130 |
| Stufe 5+ | Tag 6–18 | gekauft | 1883 | 390.000 | 442.430 |

- **Kernbefund:** Bei gleicher Reichweite und Uhrzeit verdient ein Spot nach einer gekauften Lizenz fast genauso viel wie nach einer Eigenproduktion. Das Werbegeld gehört zum **Sendeplatz** (Uhrzeit × Reichweite × Verträge), nicht zum einzelnen Programm. Nur zur Primetime in Stufe 3–4 lagen Eigenproduktionen klar höher (Median 365.000 statt 250.000).
- Ein Sendeplan ganz aus gekauften Lizenzen bringt damit je Werbeblock grob: Stufe 1–2 Nacht 15.000 / Tag 21.000 / Prime 38.000; Stufe 3–4 80.000 / 130.000 / 250.000; Stufe 5+ 270.000 / 390.000 / 800.000. Dagegen stehen die täglichen Lizenzkäufe (Tabelle F3-01.6: früh ≈ 115.000, mittel ≈ 434.000, spät ≈ 1,3 Mio. je Tag) und ein Strafrisiko von 1–3 % der Verträge.
- Zuschauer (Median je Ausstrahlung): Eigenproduktionen Prime 1,74 Mio., gekauft 0,65 Mio.; Tag 399.000 vs. 165.000; Nacht 158.000 vs. 79.000. Die KI setzt Eigenproduktionen bevorzugt frisch und zu guten Zeiten ein; wegen der Treppenfunktion wird das aber kaum zu Geld.

---

## 5. F3-04 – Zuordnung von Erlösen und Kosten zur Produktion

### F3-04.1 Vorhandene IDs [V-CODE]
- `TAdvertisement` (Spot) → `contract` (TAdContract, ID). Das Programm der Stunde ist zur Prüfzeit bekannt (`GetBroadcastManager().GetCurrentProgrammeBroadcastMaterial(owner)` → Lizenz-ID), wird aber **nicht gespeichert**.
- Spots ohne Programm: Sendeausfall → Spot scheitert automatisch, also kein Erlösanteil.
- **Aufteilung eines Vertrags auf seine Spots ist möglich**, wenn man je erfolgreichem Spot die Lizenz-ID mitschreibt. Der Messlauf macht genau das (Datei `stresstest_spots.csv`).

### F3-04.2 Bewertung der Varianten
| Variante | richtig? | minimal? | nachvollziehbar? | Bewertung |
|---|---|---|---|---|
| (A) nur direkte Buchungen je Programm | ja | ja | ja | **unvollständig**: Werbeprämie (Hauptertrag) fehlt – Eigenproduktionen sähen fast immer wie Totalverlust aus |
| (B) Gesamtprämie auf die erfolgreichen Spots, je Spot → Programm davor | ja (nur realisierte Prämien) | ja (je Vertrag ≤ Spotzahl IDs) | ja | **empfohlen** |
| (C) markierte Schätzung | nur als Ersatz | – | mittel | nur für laufende Verträge („erwartet“) |
**Empfehlung:** (B) für realisierte Erträge, plus (C) klar getrennt für laufende Verträge. Strafen: **separat** dem Vertrag (nicht den Filmen) zuordnen – sie entstehen durch fehlende Spots, also gerade **nicht** durch ein bestimmtes Programm. Senderkosten (Technik, Abos) **nicht** zurechnen (nur als Gemeinkosten-Kennzahl).

### F3-04.3 Kontrollgleichung und Rundung [V-TEST am Messlauf]
- Je Vertrag: `Anteil = floor(Prämie / n)`, Rest `Prämie − n × Anteil` **einmal** dem letzten erfolgreichen Spot. Damit ist Σ Anteile = Prämie exakt.
- Messlauf: Σ ausgezahlte Prämien beider Läufe **2.614.129.500** = Σ zugeordnete Anteile **2.614.129.500**. Kein Rest, kein Spot ohne Programm, keine Doppelzählung.
- Mehrere Filme je Vertrag und mehrere Verträge je Film werden so korrekt aufgeteilt (jeder Spot gehört genau einem Vertrag und einer Stunde).
- Unfertige Verträge: kein realisierter Zufluss; optional als „erwartet“ = Prämie × gesendete/Spots, getrennt angezeigt.
- Speichern/Laden: Die Spot→Lizenz-Liste muss im Vertrag mitgespeichert werden (siehe F3-04.6).

### F3-04.4 Serie, Episode, Franchise [H]
- Kosten je Episode einzeln (jede Folge hat eigene Produktion); Drehbuchpreis der Serie **anteilig je Folge** (Serienpreis / Folgen), nicht pro Folge voll.
- Serienkopf: Summe der Folgen, **keine** eigenen Kosten/Erlöse.
- Franchise-Rechte (falls eingeführt): einmal beim Franchise buchen, im Film-Bericht nur als **anteilige** Zeile (z. B. gleichmäßig auf produzierte Teile) – oder nur im Franchise-Bericht. Lizenzwert/Wiederverkauf **nur** als tatsächlicher Verkaufserlös, nie als Bewertungsgewinn.

### F3-04.5 Begriffe – Umsetzungsvorschlag [H]
| Begriff | Quelle im Spiel | Berechnung |
|---|---|---|
| Cashflow | Buchungen mit Datum | Drehbuch, Anzahlung, Rest, zugeordnete Prämien, Call-in, Verkauf – in zeitlicher Folge; Liquiditätstief vor Premiere |
| Projektdeckungsbeitrag | Variante B + direkte Buchungen | zugeordnete Erlöse − (Drehbuch + Produktion) |
| geschätzter Projektgewinn | + markierte Gemeinkosten-Umlage | z. B. Senderkosten je Sendestunde × Sendestunden des Projekts – **nur als Schätzung** |
| Opportunitätskosten | Vergleichswert, keine Buchung | z. B. Median-Werbeerlös einer gekauften Lizenz in derselben Stunde |
| Amortisation | erster Zeitpunkt Deckungsbeitrag ≥ 0 | kann ausbleiben |

### F3-04.6 Minimale Speicherung [H, aus Code abgeleitet]
- Je Werbevertrag: kleines Int-Array „Lizenz-ID je erfolgreichem Spot“ (≤ Spotzahl, meist 1–6), wird beim Abschluss ausgewertet und danach verworfen.
- Je Lizenz (Eigenproduktion): 4–6 Summenfelder (`Long`): Drehbuchkosten, Produktionskosten, zugeordnete Werbeprämie, Call-in, Verkaufserlös, Anzahl Ausstrahlungen. **Kein** Ereignisprotokoll → kein wachsender Speicher.
- Alte Spielstände: neue Felder = 0 → Anzeige „erst ab Version X erfasst“. TPersist lädt fehlende Felder ohne Fehler (bisheriges Verhalten bei Feld-Ergänzungen) [V-CODE-Erfahrung aus den Fixes].
- Lizenzweitergabe/Verkauf: Summen bleiben am Lizenzobjekt; beim Verkauf einfrieren. Doppelte Callbacks: Zuordnung nur in `Finish` (wird je Vertrag einmal ausgelöst; Schutz `If Not state = STATE_OK`).

---

## 6. F3-05 – Neue Drehbuchpreisformel (nur Kandidaten)

### F3-05.1 Basissätze aus den Agenturdaten [V-DATA → H]
Anker: Agentur-Vorlagen haben typisch Werte um 50 % und kosten im Median: Film 2 Blöcke **225.000** (≈ 77.000–112.500 je Block), Serien-Episode **112.500** (nach Paketfaktor), Live-Show **13.800**, Reportage **8.800** (live 75.000), Event (live) 253.000.
Vorschlag Basis B je Format: Film `75.000 + 75.000 × Blöcke`; Episode `0,75 × (100.000 + 50.000 × (Blöcke−1))`; Show `8.000 + 6.000 × Blöcke`; Reportage `6.000 + 3.000 × Blöcke`.
**Blöcke/Rollen im Schreibpreis:** Blöcke ja (mehr Text); Rollen **nein** (wirken schon über Gagen) – sonst Doppelberechnung.

### F3-05.2/3 Drei Preiskandidaten und Testmatrix [H]
Wunsch-Index **W = genregewichteter Mittelwert aus Kritik und Tempo** (Gewichte aus `programmedatamods.xml`), Potenzial P getrennt:
- **V1 quadratisch:** `B × (0,4 + 2,4 × W²) × (0,9 + 0,2 × P)`
- **V2 knickend:** `B × (0,5 + 1,0 × W + 6,0 × max(0, W − 0,7)²) × (0,9 + 0,2 × P)`
- **V3 Potenz:** `B × (W / 0,5)^1,6 × (0,9 + 0,2 × P)`
Alle drei ergeben bei 50/50/50 genau den Agenturpreis. Beispiel 2-Block-Actionfilm (B = 225.000, Gewichte Ergebnis 0,5 / Kritik 0,2 / Tempo 0,3):

| Kritik/Tempo/Potenzial | W | V1 | V2 | V3 | Anteil Rohqualität aus Wünschen |
|---|---|---|---|---|---|
| 25/25/25 | 0,25 | 117.500 | 160.300 | 70.500 | 0,12 von max. 0,50 |
| 50/50/50 | 0,50 | 225.000 | 225.000 | 225.000 | 0,25 |
| 75/75/75 | 0,75 | 413.400 | 298.800 | 451.900 | 0,38 |
| 80/80/80 | 0,80 | 461.700 | 324.300 | 505.900 | 0,40 |
| 90/90/90 | 0,90 | 569.500 | 398.500 | 622.300 | 0,45 |
| 100/100/100 | 1,00 | 693.000 | 504.900 | 750.200 | 0,50 |
| 90/50/70 | 0,66 | 338.200 | 271.400 | 364.800 | 0,33 |
| 50/90/70 | 0,74 | 401.100 | 292.400 | 438.100 | 0,37 |

- Grenzkosten 80→90 / 90→100: V1 +108.000 / +123.000; V2 +74.000 / +106.000; V3 +116.000 / +128.000. Alle monoton steigend.
- **Wichtig für den Nutzen:** Bei Action hängen 50 % der Rohqualität am **Ergebnis** (indirekt), nur 50 % an Kritik+Tempo. 100/100 statt 50/50 hebt die Rohqualität höchstens um 0,25 (absolut). Die Besetzung bleibt der größere Hebel (Handout 02).
- **Spezialisierung** ist durch die Genre-Gewichtung automatisch sinnvoll: bei Action ist Tempo-lastig teurer (wirkt mehr), bei Doku Kritik-lastig.
- Reglerstufen: im Code gibt es noch keine Regler; Werte 0–1 als Float, Datenbank in ganzen Prozent.

### F3-05.4 Zielgruppen [V-CODE → H]
- Bevölkerungsanteile (fest im Code): Kinder 9 %, Jugendliche 10 %, Hausfrauen 12 %, Angestellte 40,5 %, Arbeitslose 4,5 %, Manager 3 %, Rentner 21 %.
- Obergrenze der Wirkung: +15 % Attraktivität für eine Gruppe ≈ höchstens `0,15 × Anteil` mehr Gesamtzuschauer (Angestellte +6,1 %, Rentner +3,2 %, Manager +0,45 %) – vor Kappung bei 2,0 und Konkurrenz [H, Näherung].
- **Folge:** Ein Festpreis je Ausrichtung macht große Gruppen zum Pflichtkauf und kleine wertlos. Vorschlag: **Aufschlag proportional zum Gruppenanteil**, z. B. `Aufschlag = B × 0,5 × Bonus × Anteil` (Angestellte, Rang 1: 225.000 × 0,5 × 0,15 × 0,405 = 6.800; Manager: 500).
- Skill-Stufen 20/14/9 % und 25/18/12 %: **ersetzen** die Grundwerte 15/10/6 (nicht zusätzlich). Mit dem vorhandenen Code: Wert in `targetGroupAttractivityMod` schreiben; das bisherige +25 % aus `target_groups` dann **nicht** zusätzlich setzen.
- Empfehlung: Preis an die **gewählte Ausrichtung** binden, Skill-Mehrwirkung **kostenlos** (Fortschrittsbelohnung). Wirtschaftlich: Skill erhöht nur Zuschauer bei Gruppe × Anteil, also kleiner Effekt; kein Geldkreislauf möglich.

### F3-05.5 Blockbuster-Auftrag [H]
- Es gibt im Code **keinen** Blockbuster-Status (Handout 02). Gegenwert muss neu definiert werden (Vorschlag dort: eigene „Resonanz“).
- **Wirtschaftlicher Mehrerlös ist begrenzt** durch die Treppenfunktion der Werbung: +10 % Zuschauer bringen nur Geld, wenn dadurch ein größerer Vertrag in denselben Werbeblock passt. Gemessen: je 1.000 Mindestzuschauer zahlt ein Spot ≈ 820–1.210 (Stufe 4 … 1). Ein 2-Block-Film mit 300.000 statt 270.000 Zuschauern kann je Ausstrahlung höchstens ≈ 2 × 30 × 1.000 = **60.000** mehr Werbeprämie tragen (obere Schranke, bei perfekt passenden Verträgen).
- Kandidaten: Aufpreis **+25 %**, **+50 %** oder **fester Betrag in Höhe einer Agentur-Drehbuch-Basis**; Aufpreis vor Bestätigung anzeigen, nicht erstattbar. Bei +50 % auf 225.000 = 112.500 Aufpreis braucht es rechnerisch ≥ 2 Ausstrahlungen mit vollem Mehrerlös, um sich zu lohnen → echtes Risiko, kein garantierter Gewinn.
- Nicht zulässig: Live, Nachrichten-Formate, PAID.

### F3-05.6 Schreibdauer [H]
- Studios werden nicht blockiert (Schreiben findet im Büro statt). Cashflow: Vorschlag Zahlung **bei Auftrag** (verhindert Abbruch-Tricks), Drehbuch **bei Fertigstellung**. Eine Schreibdauer von 1–2 Spieltagen ist bei 12 Tagen/Jahr bereits spürbar; zusammen mit Preisaufschlag nur moderat einsetzen (keine Doppelbestrafung).

### F3-05.7 Missbrauch [V-CODE → H]
- **Rückkauf zum vollen Preis** (`TScript.GetSellPrice = GetPrice`): Ein selbst geschriebenes Drehbuch darf **nicht mehr** zurückbringen, als es gekostet hat. Sonst Geldmaschine (z. B. Drehbuch mit hohem gespeichertem Preis billig erzeugen und verkaufen).
- Vorschau ohne Zufall und ohne Geld; Zufall erst beim Bestätigen mit gespeichertem Ergebnis (kein Neuwürfeln durch Laden: Ergebnis im Auftrag speichern).
- **Import aus Datei** (Wunsch Fabian, siehe FEATURE_BACKLOG EXT-001): Preis 10.000; importiertes Drehbuch ist unverkäuflich **oder** hat Rückkaufpreis 10.000; Datei außerhalb `res/database`; Vorlage als „nicht verfügbar“ markieren, damit Agentur/KI sie nicht ziehen.

---

## 7. F3-06 – Rechte, Hype, Fortsetzungen

- **Rechte (F3-06.1/2):** Es gibt keine Rechte-Mechanik [N]; Franchise-Felder sind angelegt, aber leer (Handout 02). Kandidaten: (a) **Projektgebühr** je Fortsetzung = Anteil am Lizenzwert des Vorgängers (z. B. 25 %) – einfach, an echte Werte gekoppelt, aber Lizenzwerte sind gemessen klein (siehe F3-02.5) → wirkt billig; (b) **Franchise-Recht** mit Laufzeit (z. B. 2 Spieljahre) zum Preis einer Agentur-Drehbuch-Basis – planbar, verhindert Ableger-Spam über Laufzeit/Anzahl. Eigene Franchises: keine Gebühr. Technisch verfügbar: Lizenzwert, `outcomeTV`, `maxWholeMarketAudiencePercentage` (höchste Quote), Ausstrahlungszahl. Näherung: „Bekanntheit“ = höchste erreichte Quote.
- **Hype (F3-06.3):** Vorhanden ist der **Trailer-Bonus** [V-CODE `FinishBroadcastingAsAdvertisement`, `TAudienceAttraction`]: jede Trailer-Ausstrahlung addiert `Quote × 0,9 × 0,98^n` (n = Trailer seit letzter Ausstrahlung, max. 8), gedeckelt bei 1,0; Attraktivität × `(1 + 0,5 × TrailerMod)` (bis +50 %); wird nach der Ausstrahlung zurückgesetzt. Damit gibt es bereits „Erwartung getrennt von Qualität“, die bei Wiederholung **nicht** neu entsteht. Ein Vorgänger-Hype sollte denselben Weg nutzen (Startwert für TrailerMod), statt eine zweite Hype-Formel zu bauen. Enttäuschende Premiere: Werbeprämien sind trotzdem verdient (Treppenfunktion, Prämie hängt nur an Mindestzuschauern) – keine automatische Verlusterklärung.
- **Crew-Wiederverwendung (F3-06.4):** Sympathie senkt die Gage um bis zu 25 % (Reporter/Gast 50 %) und das Firmenhonorar um bis zu 50 %; Erfahrung erhöht die Gage stark (siehe F3-02.2). Keine Kostenfreiheit.
- **Ausstrahlungen (F3-06.5):** Normale Lizenzen und Eigenproduktionen haben **kein** Ausstrahlungslimit (Ausnahme: Drehbuch mit `production_broadcast_limit`, Live-Events 1–2). „Rentabilität nach 5 Ausstrahlungen“ ist also zulässig. Gemessen fällt die Aktualität einer KI-Doku-Folge nach der ersten Ausstrahlung auf 0 und erholt sich nur langsam; Werbewert der Wiederholung entsprechend klein.
- **Transparenz (F3-06.6):** Alle neuen Kosten vor Produktionsstart anzeigen; Erfolg nicht garantieren; keine Rückzahlung bei Flop.

---

## 8. F3-07 – Szenarien, Simulation, Sensitivität

### A. Kontrollierte Vergleichsfälle
- **Phasen und angeschlagener Sender:** Abschnitt F3-01.6 (gemessen).
- **Kaufen vs. Agentur-Drehbuch + Produktion vs. eigenes Drehbuch:** Messbar ist nur „gekaufte Lizenz vs. Eigenproduktion“ (die KI kauft Agentur-Drehbücher; eigene Drehbücher gibt es noch nicht). Ergebnis siehe F3-03.7 und Amortisation unten: Werbegeld hängt am Sendeplatz; der wirtschaftliche Vorteil einer Eigenproduktion ist im Wesentlichen **gesparter Lizenzkauf minus Produktionskosten** plus ein Quotenvorteil frischer Ware zur Primetime. Gekaufte Lizenzen hatten am Ende einen höheren Wiederverkaufswert (Median 60.000 vs. 33.000) bei höherer Rohqualität (0,54 vs. 0,36). Eigenproduktion bindet zusätzlich Studio und Drehzeit (KI-Doku-Folge ≈ 35 Std.).
- **Amortisationsbeispiele:** Ohne Gemeinkosten, nur Variante B:

```
Ausstrahlungen je Eigenproduktion bis Laufende: {1: 56, 2: 63, 3: 2, 4: 8, 5: 2, 6: 23}
Amortisation nur durch zugeordnete Werbeprämie (Variante B, ohne Gemeinkosten):
- 1. Ausstrahlung: 73 Produktionen; Beispiel Lauf econ_sync_s1 Lizenz 82127: Kosten 127.249, zugeordnet 3.059.000, Ausstrahlungen 6
- 2. Ausstrahlung: 34 Produktionen; Beispiel Lauf econ_sync_s1 Lizenz 93562: Kosten 179.250, zugeordnet 3.290.000, Ausstrahlungen 9
- 3. Ausstrahlung: 10 Produktionen; Beispiel Lauf econ_sync_s1 Lizenz 49300: Kosten 107.700, zugeordnet 1.494.000, Ausstrahlungen 5
- 4. Ausstrahlung: 8 Produktionen; Beispiel Lauf econ_sync_s1 Lizenz 43430: Kosten 114.800, zugeordnet 1.817.000, Ausstrahlungen 8
- 5. Ausstrahlung: 1 Produktionen; Beispiel Lauf econ_sync_s2 Lizenz 53042: Kosten 162.500, zugeordnet 1.532.000, Ausstrahlungen 9
- >5.: 2 Produktionen; Beispiel Lauf econ_sync_s2 Lizenz 44322: Kosten 112.150, zugeordnet 225.000, Ausstrahlungen 10
- nie (bis Laufende): 26 Produktionen; Beispiel Lauf econ_sync_s1 Lizenz 43400: Kosten 127.750, zugeordnet 36.000, Ausstrahlungen 2

Mit Opportunitätsabzug (Median-Prämie gekaufter Programme im selben Sendeplatz): Mehrerlös ≥ Kosten bei 21 von 154 Eigenproduktionen; Mehrerlös Median 126.500, Kosten Median 584.200, Rohzuordnung Median 1.022.500
```

- **Achtung Fehlschluss:** Die Rohzuordnung lässt 128 von 154 Eigenproduktionen „profitabel“ aussehen. Zieht man aber ab, was ein gekauftes Programm auf demselben Sendeplatz ohnehin verdient hätte (Opportunitätsabzug, Median je Reichweite × Uhrzeit), decken nur **21 von 154** ihre Kosten (Mehrerlös Median 126.500, Kosten Median 584.200). **Für Amortisationsanzeigen nur den Mehrerlös gegenüber dem Sendeplatz oder die Rohzuordnung mit klarem Hinweis verwenden.**
- Beispiele für alle drei geforderten Fälle sind vorhanden: Amortisation bei der 1., bei der 5. Ausstrahlung und nie (siehe Liste).
- Serie je Episode/gesamt, Monumentalfilm vs. kurz, Call-in vs. Show, Live mit Trailer: nur berechnet (Kosten F3-02.6, Erlösformeln F3-03.5, Trailer F3-06); die KI produziert diese Formate in den Läufen nicht.
- Einzelfaktoren Zielgruppen/Skill/Blockbuster/Hype: Formeln in F3-05.4/5 und F3-06; Wirkung auf Werbegeld stets über die Treppenfunktion.

### B. Zufall [V-CODE]
| Stelle | Verteilung |
|---|---|
| Drehbuchpreis, -werte, Blöcke, Episoden, optionale Rollen | `BiasedRandRange` (Potenzkurve, Formel A3) – einmalig |
| Produktion | 5 % Glück ×1,20–1,35, 5 % Pech ×0,65–0,75 (Wert); 5 % / 5 % Preis ±5–20 % |
| Werbevertrag | Prämie und Strafe je Gauß 0,8–1,2; Angebot zufällig aus gefiltertem Pool |
| Personen-Preisfaktor | gleichverteilt 0,85–1,15, fest je Person |
| Zuschauer | keine Zufallsstreuung der Formel bekannt; Konkurrenz und Zeitpunkte ergeben die Streuung |
- Läufe: 2 (Seeds 1, 2), keine Ausfälle, keine Abstürze. P10/P50/P90 nur, wo genug Fälle (Werbeverträge: Tabelle F3-03.3).

### C. Sensitivität (aus Formeln) [berechnet]
| Treiber | Wirkung |
|---|---|
| Firmenerfahrung | stärkster Kostentreiber: 0 → 25 % Erfahrung = Honorar ×9,3 |
| Darsteller-Erfahrung | 0 → 50 % = Gage ×5,8 (Star mit 0,5-Eigenschaften) |
| Schwerpunkte | je Punkt in einer Kategorie ×2; Verteilen statt Bündeln spart bis Faktor 10 |
| Blöcke | Gagen/Firma linear, Lizenzwert `b × 0,92^(b−1)` |
| Reichweite | Werbeprämie je Spot ×5–11 von Stufe 1 zu 4 (gemessen); Lizenzpreise × Stufenfaktor |
| Zuschauer über Minimum | 0 (Treppenfunktion) |
| ±10 % Zuschauer | nur wirksam an Vertragsgrenzen |

### D. Budget-/Stresstest
- Maximalwerte (stark, 6 Blöcke): Produktion 4,2 Mio. + Drehbuch – liegt über dem Kontostand eines Senders im mittleren Spiel (Median 1,3 Mio., gemessen) → im frühen Spiel nicht machbar, spät erst mit großen Werbeeinnahmen.
- Billigster Cast + neue Firma: 1-Block-Film 60.500 + Drehbuch – im frühen Spiel machbar.
- Kaufen bleibt sinnvoll: Lizenzkauf liefert sofort Sendefähigkeit ohne Drehzeit und hat einen Wiederverkaufswert; Eigenproduktion bindet Studio und Zeit.

---

## 9. F3-08 – Querverbindungen (IST / GEPLANT)

| Erweiterung | Status | Modifikator | Stelle | Dopplungsgefahr | Testfall |
|---|---|---|---|---|---|
| EXT-004 Pay-TV/VoD | GEPLANT | zusätzliche Erlösquelle | neu | keine Baseline-Einnahme | Erlös getrennt buchen |
| EXT-005 Kultstatus | GEPLANT (Preisfaktor Kult ×1,05 IST) | Aktualität/Preis | `GetPrice`, Aktualität | Kult ×1,05 schon im Preis | Preis mit/ohne Kult |
| EXT-006 Anlassprogramme | GEPLANT | Zeit-/Anlassfaktor | Attraktivität | nicht zusätzlich zu EXT-013 | Weihnachtsfilm am Prime-Tag |
| EXT-013 Prime-Tage | GEPLANT | Bevölkerung/Nachfrage am Tag | Zuschauer | Werbeverträge nutzen eigene Empfänger, nicht Quote → Vertragsminimum bleibt gleich, Zuschauer steigen | Spot-Erfüllung an Prime-Tagen |
| EXT-011 Training | GEPLANT | Erfahrung | Gage `F(xp)`, Eignung | Erfahrung erhöht **Gage stark** | Gage vor/nach Training |
| EXT-014 Feilschen/Studiovertreter | GEPLANT | Rabatt | Agentur-, Lizenz-, Produktionspreis | Rabatte nicht auf Rückkaufpreis anwenden (sonst Kauf-/Verkaufsgewinn) | kaufen mit Rabatt, sofort verkaufen |
| EXT-015 Werbegenie / Beliebter Sender | GEPLANT | Werbeprämie oder Vertragserfüllung | `CalculatePricesForPlayer` (ProfitMod) **oder** Mindestzuschauer | **entweder** mehr Prämie **oder** leichter erfüllbar, nicht beides | gleicher Vertrag mit/ohne Skill |
| EXT-015 Zielgruppenexperte | GEPLANT | 20/14/9 bzw. 25/18/12 % | `targetGroupAttractivityMod` | ersetzt Grundwerte, kein +25 % zusätzlich | Attraktivität je Rang |
| EXT-016 Forschung | GEPLANT | Tageskosten | Finanzen (neuer Buchungstyp) | eigener Buchungstyp nötig | Tagesbuchung |

**Modifikator-Reihenfolge heute (Werbung):** Basis (profitBase) → Reichweiten-Abschlag `(1 − 0,3 × Anteil)` → × Mindestzuschauer/1000 → × PriceMod → × Zielgruppe → × Genre → × Flag → × ProfitMod (Schwierigkeit) → × Zufall → schön runden. Alles **multiplikativ**. Neue Boni sollten **an einer Stelle** (ProfitMod) additiv in Prozentpunkten zusammengefasst und gedeckelt werden (Vorschlag: Summe aller Sender-/Charakterboni max. +30 %).
**Lizenzpreis:** Datenwert → × Preis-Mod → × Auktion → × Schwierigkeit → × Reichweitenstufe → schön runden. Rabatte (EXT-014) nach der Schwierigkeit, **nicht** in den Verkaufspreis übernehmen.
**Gage:** Grund + Dyn × XP × Sympathie × Preisfaktor × F(xp) → × Blockfaktor → schön runden. Rabatte am Ende vor dem Runden.

---

## 10. F3-09 – Rückgabepaket, CSV-Spalten, Entscheidungstabelle

### CSV `EXT-001_Wirtschaftskennzahlen.csv`
Trennzeichen `;`, Dezimalpunkt `.`, Beträge in Spielwährung, Anteile 0–1 (nicht Prozent). Fehlende Werte = `NA`. Spalten: `scenario` (PHASE … / WERBUNG Stufe n / EIGENPROD Titel), `source` (V-TEST), `run`, `player`, `n` (Fälle), `blocks`, `is_episode`, `script_price`, `cast_cost`, `production_cost`, `total_cost`, `quality` (Spielwert inkl. Frische-Bonus), `broadcasts`, `attributed_ad_revenue` (Variante B), `licence_value_last`, `net_cash` (zugeordnete Prämie − Drehbuch − Produktion; **ohne** Lizenzwert), `money_median`, `income_ads_mean`, `income_total_mean`, `expense_total_mean` (je Sender-Tag, ohne Kreditbewegungen), `contract_profit_median`, `spot_profit_median`, `fail_rate`.
Einzelwerte je Ausstrahlung/Spot stehen in den Roh-CSV der Läufe (`stresstest_*.csv`, auf Anfrage beilegbar); die Kennzahlen-CSV enthält Aggregate und je Eigenproduktion eine Zeile.

### Entscheidungstabelle (Empfehlung, keine Freigabe)
| Thema | Varianten | Wirkung früh/mittel/spät | Ausnutzungsrisiko | Komplexität | Empfehlung |
|---|---|---|---|---|---|
| Drehbuchpreis | V1 / V2 / V3 | V2 hält frühe Preise niedrig (Maximum ≈ 2,2× Agentur), V1/V3 bis 3,3× | gering, wenn Rückkauf ≤ Kaufpreis | niedrig | **V2** (spürbar teure letzte Punkte, früh spielbar) |
| Zielgruppen | Festpreis / % von Basis / proportional zum Gruppenanteil | proportional spiegelt echte Wirkung | Festpreis macht Angestellte zum Pflichtkauf | niedrig | **proportional zum Anteil**; Skill kostenlos |
| Blockbuster | +25 % / +50 % / fester Betrag | Mehrerlös nur über größere Verträge | gering | mittel (neue „Resonanz“) | **+50 %**, nicht erstattbar |
| Rechte | Projektgebühr / Franchise-Recht | Gebühr billig (Lizenzwerte klein) | Ableger-Spam bei Gebühr | mittel | **Franchise-Recht mit Laufzeit** |
| Zuordnung | A / B / C | – | keine Doppelgutschrift bei B | niedrig | **B (+ C getrennt)** |
| Import-Drehbuch | 10.000 | – | Rückkauf muss ≤ 10.000 | niedrig | unverkäuflich oder 10.000 |

### Offene Entscheidungen für Fabian und ChatGPT
1. Drehbuchpreis-Variante und Basissätze je Format.
2. Zielgruppen-Aufschlag: proportional zum Gruppenanteil oder Festpreis?
3. Blockbuster: Gegenwert („Resonanz“) und Aufpreis.
4. Rechte-Modell.
5. Rückkaufpreis selbst geschriebener/importierter Drehbücher (Empfehlung: höchstens Kaufpreis).
6. Wunschwert-Deckel für PAID-Formate.
7. Soll die Zuordnung (Variante B) später ins Spiel (Finanzanzeige) oder nur als Testauswertung?
8. Soll ich den offenen Punkt Lizenzwert (F3-02.5) per Diagnose klären?

### Status der Fragen
| Frage | Status |
|---|---|
| F3-01.1–5 | beantwortet [V-CODE] |
| F3-01.6–7 | gemessen [V-TEST], nur KI-Sender |
| F3-02.1–4 | beantwortet [V-CODE/V-DATA] |
| F3-02.5 | beantwortet, ein Rechenrest offen [O] |
| F3-02.6 | 12 Projekte berechnet; „direktes Einnahmeformat“ ohne Drehbuch-Vorlage [N] |
| F3-03.1–7 | beantwortet; Call-in nicht gemessen (KI sendet keine PAID-Lizenz) |
| F3-04 | beantwortet, Variante B am Messlauf geprüft |
| F3-05 | Kandidaten [H] |
| F3-06 | beantwortet/Kandidaten |
| F3-07 | 2 reale Läufe + Rechnung; Monte-Carlo nicht machbar (Laufzeit) |
| F3-08/09 | beantwortet |

### Nebenbefunde (nicht behoben, nur gemeldet)
- **OBS-009** Drehbuch-Rückkauf zum vollen Preis (`TScript.GetSellPrice = GetPrice`) – für EXT-001 kritisch (Geldtrick).
- **OBS-010** Sponsoring-Buchung vorhanden, Erlös immer 0 („TODO: include sponsorships“).
- **OBS-011** Lizenzwert gemessen ≈ ¼ der nachgerechneten Formel (Ursache offen, F3-02.5).
