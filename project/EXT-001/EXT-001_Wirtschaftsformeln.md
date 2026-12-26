# TVTower – Personal Edition
## EXT-001 · Wirtschaftsformeln (Ist-Stand aus dem Code)

**Stand:** 26.12.2026 · **Branch:** `experiment/stresstest` · **Code-Stand:** wie Original 0.8.3.2 plus Absturz-Fixes (keine Wirtschaftsänderung).
**Kennzeichnung:** [V-CODE] im Code belegt · [V-DATA] in Daten belegt · [V-TEST] gemessen · [H] Hypothese/Vorschlag · [N] nicht vorhanden · [O] offen.
**Währung:** Spielwährung (Euro-Zeichen im Spiel), ganze Beträge. **Zeit:** 1 Spieltag = 24 Spielstunden; Spieljahr = 12 Spieltage (Standard).
**Rundung „schön“** (`TFunctions.RoundToBeautifulValue`, aufrunden): bis 1.000 auf 100, bis 5.000 auf 250, bis 10.000 auf 500, bis 50.000 auf 1.000, bis 100.000 auf 5.000, bis 500.000 auf 10.000, bis 1 Mio. auf 25.000, bis 5 Mio. auf 100.000, darüber gröber [V-CODE `basefunctions.bmx`].

Teil A enthält nur Ist-Formeln. Teil B enthält Vorschläge (klar getrennt).

---

## Teil A – Ist-Formeln

### A1 Startkapital, Kredit, Zinsen, Insolvenz [V-CODE `config/gamesettings/default.xml`, `game.player.boss.bmx`, `game.game.bmx`, `game.player.finance.bmx`]

| Wert | Leicht | Normal | Schwer |
|---|---|---|---|
| Startgeld | 750.000 | 250.000 | 0 |
| Startkredit (muss zurück) | 250.000 | 500.000 | mind. 500.000 |
| Kreditrahmen beim Start | 600.000 | 600.000 | 600.000 |
| Kreditzins | 5 % **pro Spieltag** | 5 % | 5 % |
| Guthabenzins | 1 % pro Spieltag, höchstens 1.000.000 je Tag | gleich | gleich |
| Dispozins (negatives Konto) | 10 % pro Spieltag | gleich | gleich |

- **Kreditrahmen** = `600.000 + 25.000 × floor(Wertzuwachs / 500.000)`, Bonus höchstens 5.000.000; danach × Laune des Chefs: wütend 0 · unfreundlich 0,25 · unglücklich 0,5 · neutral 1,0 · freundlich 1,25 · glücklich 1,5 · begeistert 2,0.
- **Kreditzins** wird auf den **höchsten Kreditstand des Vortags** berechnet: `Zins = creditMaxYesterday × 0,05`.
- **Tagesabschluss (00:00)** in dieser Reihenfolge: Vertragsstrafen abgelaufener Werbeverträge → tägliche Kosten (Sendemasten/Kabel/Satellit, Kreditzins, Nachrichtenabos, Raummieten) → Guthaben- oder Dispozins → Insolvenzprüfung.
- **Insolvenz:** Ist das Konto um 00:00 negativ, steigt eine Warnstufe um 1 (höchstens einmal je Tag). Bei **Stufe 3** (also an drei Tagesabschlüssen hintereinander negativ) ist der Sender bankrott. Ein positiver Tagesabschluss setzt die Stufe auf 0 zurück.
- **Weitere Geldquellen:** Erfolge/Achievements zahlen Belohnungen (`EarnGrantedBenefits`); Verkauf von Sendemasten, Lizenzen, Drehbüchern.
- **Hinweis Spieljahr:** Weil ein Spieltag ein Monat ist, wirken 5 % Kreditzins pro Tag wie 5 % pro Monat (≈ 80 % pro Spieljahr) und 1 % Guthabenzins wie 1 % pro Monat [V-CODE, Einordnung H].

### A2 Laufende Kosten [V-CODE]

- **Sendetechnik:** Summe der Betriebskosten aller Masten/Kabelnetze/Satelliten (`TStationMap.CalculateStationCosts`); Kosten je Station beim Kauf festgeschrieben, Mast-Kosten steigen pro Jahr um 3 % bis max. +40 % (Normal) [V-CODE `default.xml`]. Konkrete Höhe: gemessen, siehe Antwort F3-01.
- **Nachrichtenabos:** je Nachrichtenthema Stufe 1 = 10.000, Stufe 2 = 25.000, Stufe 3 = 50.000 pro Tag (6 Themen) [V-CODE `TNewsAgency.GetNewsAbonnementPrice`].
- **Raummiete:** je gemietetem Raum `GetRent()` pro Tag (Schwierigkeit: Leicht ×0,8, Schwer ×1,5); eigene Räume (Freehold) kostenlos.
- **Einzelne Nachrichten:** Preis beim Kauf der Meldung (`PayNews`).

### A3 Drehbuch [V-CODE `game.production.scripttemplate.bmx`, `game.production.script.bmx`]

- Einzeldrehbuch: `Preis = floor(BiasedRandRange(min, max, slope) / 100) × 100` – einmalig beim Erzeugen festgelegt.
- `BiasedRandRange(lo, hi, b)`: r gleichverteilt in [0,1]; b < 0,5: `hi − r^√(2b) × (hi−lo)`; b ≥ 0,5: `lo + r^√(2−2b) × (hi−lo)`. Erwartungswert: b < 0,5: `hi − (hi−lo)/(√(2b)+1)`; b ≥ 0,5: `lo + (hi−lo)/(√(2−2b)+1)`. Ohne Angabe gilt b = 0,5 (Mitte).
- Serie: `Preis = floor(0,75 × Σ Episodenpreise / 100) × 100`.
- **Keine** Abhängigkeit von Qualität, Blöcken, Rollen, Schwierigkeit oder Reichweite.
- **Rückverkauf an die Agentur = voller Preis** (`GetSellPrice = GetPrice`).

### A4 Produktion [V-CODE `game.production.productionconcept.bmx`, `game.person.bmx`, `game.person.base.bmx`, `game.production.productioncompany.base.bmx`]

`Gesamtkosten = Gagen + Firmenhonorar + Schwerpunktkosten`
`Anzahlung = int(0,1 × Gesamtkosten)` beim Bestätigen des Konzepts (Zahlung kann scheitern); `Rest = Gesamt − Anzahlung` beim Produktionsbeginn als **Zwangszahlung** (darf ins Minus führen).

**Gagen** (je Rolle, festgelegt beim Kosten-Fixieren):
- Personen ohne Produktionsdaten (u. a. Laien): `schön((Grund) × (0,25 + 0,75 × Blöcke))` mit Grund Darsteller 7.000 · Nebendarsteller 3.000 · Moderator 2.500 · Regie 6.000 · Autor 3.000 · Musiker 3.500 · Reporter 2.500 · Gast 1.000.
- Prominente: `schön( (Grund + Dyn × XPmod × Sympathiemod × Preisfaktor × F(xp)) × (0,25 + 0,75 × Blöcke) )`
  - `F(xp) = sin(xp × 180° − 90°) + 1` (0 bei 0 % Erfahrung, 1 bei 50 %, 2 bei 100 %). **Folge:** Ohne Erfahrung zahlt man nur die Grundgage, egal wie gut die Eigenschaften sind.
  - `XPmod = 1 + 1,2 × xp` (Gast 0,75); `Sympathiemod = 1 − k × Sympathie` (k = 0,25; Reporter/Gast 0,5; Musiker 0,3); Preisfaktor je Person 0,85–1,15 (zufällig, fest).
  - Darsteller: Grund 11.000, Dyn 38.000 × A mit `A = (Kraft+Humor+Charisma+Aussehen) × (1 + 0,8 Ruhm + 0,2 Skandal)`; Nebendarsteller 6.500/14.000; Moderator 3.500/18.500; Regie 13.500/22.500 mit `A = (2 Kraft + Humor + 1,5 Charisma + 0,75 Aussehen) × (1 + 1,1 Ruhm + 0,1 Skandal)`; Reporter 4.000/6.500; Gast 3.500/9.000 (bei Gast: Erfahrung = 0,4 xp + 0,4 Ruhm + 0,2 Skandal).
- **Firmenhonorar:** `(1 − 0,5 × Sympathie) × Preisfaktor × (20.000 + 10.000 × (1 + 100 × xp%)) × Blockfaktor` mit Blockfaktor `0,3 + 0,7 × Blöcke`, bei Drehbüchern mit Ausstrahlungsgrenze (z. B. Live-Events) `0,7 + 0,3 × Blöcke`.
- **Schwerpunkte:** je Kategorie `Σ_{i=0}^{p−1} Basis × 2^i = Basis × (2^p − 1)` mit Basis 750 (1 Block), 1.000 (2), 1.150 (3), 1.200 (ab 4). Pro Kategorie höchstens 10 Punkte; Gesamtpunkte nach Firmenstufe 1/5/10/20 = 6/25/42/60. Mindestens 1 Punkt muss gesetzt sein.
- **Sonderfall ≥ 4 Blöcke:** nur Schwerpunkt-Basis (1.200) und Drehzeit (×1,4) sind ab 4 gleich; Gagen und Firma wachsen linear weiter [V-CODE].

### A5 Lizenzwert (Kauf, Verkauf, Eigenproduktion) [V-CODE `game.programme.programmedata.bmx GetPrice`, `game.programme.programmelicence.bmx GetPriceForPlayer`]

1. `pm = qRaw × (0,10 + 0,90 × maxT²)`; Frische: maxT ≥ 0,98 ×1,35; ≥ 0,96 ×1,30; ≥ 0,93 ×1,25 (kumulativ).
2. `pm ×= (0,30 maxT + 0,70 maxT⁴) × (0,40 q + 0,60 (q + 0,3√q)⁴)` mit q = qRaw.
3. Flags: B-Movie ×0,95 · Kult ×1,05 · Bezahlprogramm (PAID) ×1,30 · Live ×1,20.
4. Film: `25.000 + 2.400.000 × pm`; alle anderen: `15.000 + 1.600.000 × pm`.
5. Aktualitätsverlust: `− Wert/2 × (maxT − Aktualität)`.
6. Blöcke: `× b × 0,92^(b−1)`; × individueller Preis-Modifikator (Eigenproduktion: in 5 % der Fälle +5…20 %, in 5 % −5…20 %).
7. Lizenz: Serie/Paket = Σ Teile × 0,90; × Auktionsfaktor; × Schwierigkeit (außer Eigenproduktionen und Auktionen: Flag `IGNORE_PLAYERDIFFICULTY`); × Reichweitenstufe `1,3^(Stufe−1)/2` (0,5 · 0,65 · 0,85 · 1,10 · 1,43 …); schön gerundet.
- **Reichweitenstufe** nach Empfängern: <2,5 Mio. = 1; <5 Mio. = 2; <12,5 Mio. = 3; <22,5 Mio. = 4; <35 Mio. = 5; <50 Mio. = 6; <70 Mio. = 7; …
- **Verkauf:** zum aktuellen Wert mit der Reichweitenstufe **beim Kauf** (`licencedAudienceReachLevel`). Eigenproduktionen erst nach der ersten Ausstrahlung verkäuflich; Serien-Eigenproduktionen sind als Ganzes nicht handelbar.

### A6 Werbeverträge [V-CODE `game.programme.adcontract.bmx`, `game.player.programmeplan.bmx`, `game.roomhandler.adagency.bmx`]

- **Mindestzuschauer:** `schön(minAudience% × Empfänger des Senders × Schwierigkeitsfaktor)`; bei Zielgruppenvertrag zusätzlich × Anteil der Zielgruppe an der Bevölkerung (Kinder 9 %, Jugendliche 10 %, Hausfrauen 12 %, Angestellte 40,5 %, Arbeitslose 4,5 %, Manager 3 %, Rentner 21 %).
- **Prämie gesamt** = `Preis × Spots`; **Strafe** = `PreisStrafe × noch offene Spots`. Je Preis (nicht Festpreis):
  `schön( profitBase × (1 − 0,3 × Empfänger/Bevölkerung) × max(1, MinZuschauerGesamt/1000) × PriceMod × Zielgruppen- × Genre- × Flag-Faktor × ProfitMod × Zufall )`
  - Zielgruppe: `× (1 + (1 − Gruppenanteil) × 0,25)`; Genre-Bindung ×1,3; Flag-Bindung ×1,2 (Normal).
  - Zufall je Vertrag: `GaussRandRange(0,8; 1,2)` getrennt für Prämie und Strafe.
  - ProfitMod: Leicht 1,25, Normal 1,0, Schwer 0,9.
- **Angebot der Agentur:** passt sich an die tatsächlich erreichten Quoten **aller** Sender an (Stufen „billig“, „unten“, „mittel“, „oben“: niedrigste/mittlere/höchste Tages- und Primetime-Quote, Image).
- **Spot zählt**, wenn zur Werbeminute (xx:55) gilt: kein Sendeausfall · Zuschauer des laufenden Programms ≥ Mindestzuschauer · ggf. Zielgruppe ≥ Mindestzuschauer · ggf. Genre/Flag des laufenden Programms passt. Überschüssige Zuschauer bringen kein Geld.
- **Auszahlung:** komplett **beim letzten erfolgreichen Spot** (`Finish` → `EarnAdProfit`); keine Teilzahlung. Laufzeit überschritten → um 00:00 `Fail` → Strafe.
- **Dauerwerbesendung** (Werbung als Programm): `Zuschauer × Erlös je Zuschauer`, Image-Abzug.

### A7 Direkte Programmerlöse [V-CODE `game.broadcastmaterial.programme.bmx`, `game.programme.programmedata.bmx`]

- **Call-in (Flag PAID)**, je gesendetem Block: `Erlös = Zuschauer × (23 × Tempo + 12 × Kritik) × 0,15 × Aktualität/maxAktualität × Modifikator × (1 − 0,85 × Empfänger/Bevölkerung) × ProfitMod`.
- **Sponsoring** (`EarnSponsorshipRevenue`): Buchungsweg vorhanden, aber jedes Nicht-PAID-Programm liefert 0 („TODO: include sponsorships“) [N].

### A8 Zuordnung im Finanzsystem [V-CODE]
- Tageswerte je Sender und Kategorie (`TPlayerFinance`, eine Zeile je Tag, dauerhaft gespeichert).
- Einzelbuchungen mit Objekt-Referenz (`TPlayerFinanceHistoryEntry`) werden nach **2 Spieltagen gelöscht**.
- Ein Werbespot kennt seinen Vertrag; welches Programm vor dem Spot lief, wird **nirgends gespeichert**.

---

## Teil B – Vorschläge (keine Freigabe)

Siehe Antwort-Handout F3-04 (Zuordnung) und F3-05 (Drehbuchpreis). Parameter dort.
