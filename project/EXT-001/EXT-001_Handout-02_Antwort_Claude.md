# TVTower – Personal Edition
## EXT-001 · Rückgabe-Handout 02 – Antworten auf die Folgefragen

**Von:** Claude → Fabian → ChatGPT · **Stand:** 26.12.2026
**Untersuchter Stand:** Fork `Heraius/TVTower`, Branch `experiment/stresstest`, Commit `3b85b54` (Doku-Commits danach ohne Codeänderung) (Spielcode wie Upstream `f54ce66` plus Absturz-Korrekturen; Datenbank Upstream 10/2026).
**Art:** reine Code- und Datenanalyse. **Nichts** an Code, Daten, Grafik oder Balancing geändert. Kein Spieltest. Rechenbeispiele mit den Formeln aus dem Code nachgerechnet (Python), nicht im Spiel gemessen.
**Kennzeichnung:** [V-CODE] Code geprüft · [V-DATA] Daten belegt · [V-TEST] gemessen/nachgerechnet · [H] Hypothese/Vorschlag · [N] nicht vorhanden · [O] offen.

---

## 0. Kurzfassung – die fünf wichtigsten Befunde

1. **Eine Premieren-Bewertung gibt es schon** [V-CODE]. Für Fernsehproduktionen (also alle Eigenproduktionen) speichert das Spiel bei der **ersten regulären Ausstrahlung einmalig** `outcomeTV = 0,4 × Einschaltquote + 0,6 × Ergebnis`. Danach wird sie nie neu berechnet und erscheint im Lizenz-Datenblatt als dritter Balken „Zuschauer“ (rot, solange noch nicht gesendet). Der Haken: Die Quote ist auf den **Gesamtmarkt** bezogen, nicht auf die eigene Reichweite oder Uhrzeit. Kleine Sender und Nachttermine werden also benachteiligt (F2-04.8).
2. **Franchise-Felder sind vorbereitet, aber leer** [V-CODE, V-DATA]. `TProgrammeData` hat `franchiseGUID`, `franchisees[]` und den Lizenztyp `FRANCHISE` (6). Der Datenbank-Lader füllt sie nicht, die Datenbank enthält keine Einträge. Es gibt also keine Reihen-Beziehungen zwischen Filmen; nummerierte Titel sind unabhängige Programme.
3. **„Blockbuster“ ist kein Programmstatus** [V-CODE, V-DATA]. Das Wort gibt es nur als Erfolg (Achievement): 40 % Einschaltquote um 20 und 21 Uhr. Kult = Flag CULT (8) aus der Datenbank.
4. **Ein höheres „Ergebnis“ im Drehbuch hilft kaum** [V-TEST, Formel]. Bei schwacher Besetzung steigt die Rohqualität von 0,226 auf nur 0,237 (Ergebnis 70 → 90). Bei starker Besetzung **sinkt** sie sogar leicht (0,931 → 0,915), weil Ergebnis schon an 100 % stößt und der Potenzial-Abzug größer wird. Ein „Blockbuster-Auftrag“ über das Drehbuch-Ergebnis wäre also wirkungslos bzw. kontraproduktiv (F2-08).
5. **Die gestaffelte Zielgruppenausrichtung lässt sich ohne neue Formel abbilden** [V-CODE]. Man lässt `target_groups` leer (kein +25 %) und schreibt die Werte 1,15/1,10/1,06 usw. in das vorhandene Feld `targetGroupAttractivityMod` des Drehbuchs. Das Feld läuft unverändert bis in die Quotenformel. Überschneidungen werden im Original **addiert**; die gewünschte Regel „stärkster Rang“ müsste der Planer beim Schreiben selbst setzen (F2-03).

---

## F2-03 – Gestaffelte Zielgruppen und EXT-015

**F2-03.1 – Weg der Modifikatoren** [V-CODE]

1. `TScript.targetGroup` (Bitmaske) und `TScript.targetGroupAttractivityMod` (TAudience, je Gruppe und Geschlecht) werden beim Erzeugen gesetzt.
2. Produktion: `FillProgrammeData` kopiert beide ins Programm (`TProgrammeData.targetGroups`, `.targetGroupAttractivityMod`).
3. Ausstrahlung: `TProgramme.GetTargetGroupAttractivityMod()` (game.broadcastmaterial.programme.bmx ~403):
   - für jede Gruppe in `targetGroups`: **+0,25 additiv** (`ModifyTotalValue`),
   - danach **× `targetGroupAttractivityMod`**.
4. `TAudienceAttraction.GetTargetGroupAttractivity()` (game.broadcast.audienceattraction.bmx ~183):
   `Genre-Vorliebe (× Beliebtheit, 95 % Einfluss) × Flag-Vorliebe (95 %) × targetGroupAttractivityMod` → **auf 0–2 begrenzt**.
5. Dieses Ergebnis multipliziert die Qualität → Zuschauerberechnung.

**Abbildung von 15/10/6 % (+Skill):** `targetGroups = 0` lassen (kein +25 %) und für die gewählten Gruppen `targetGroupAttractivityMod` = 1,15 / 1,10 / 1,06 (bzw. 1,20/1,14/1,09 und 1,25/1,18/1,12) setzen. **Keine Änderung an der Quotenformel nötig** [V-CODE]. Bestehende Programme bleiben unverändert.
- Anzeige: Weder das Drehbuch- noch das Lizenz-Datenblatt zeigt Zielgruppen heute an [V-CODE, gesucht in `TScript.ShowSheet` und `TProgrammeLicence`]. „Anzeige erhalten“ betrifft also nichts Bestehendes; für die neue Ausrichtung bräuchte es eine neue Datenblatt-Zeile (z. B. aus `targetGroupAttractivityMod`) [H].

**F2-03.2 – Überschneidungen** [V-CODE]
- Im Original werden Überschneidungen **addiert**: Jugendliche (+0,25) und Frauen (+0,25) ergeben für weibliche Jugendliche **+0,50** (`ModifyGenderValue`, Frauen/Männer wirken auf alle Grundgruppen des Geschlechts).
- Regel „stärkster Rang statt Stapelung“: technisch einfach, wenn der Planer die 14 Einzelwerte (7 Gruppen × 2 Geschlechter) **beim Schreiben** einmal berechnet: für jede Zelle `max(Bonus aller zutreffenden Ränge)`. Die Quotenformel arbeitet ohnehin mit diesen 14 Zellen [H].
- Höchstens drei unterschiedliche Ziele: Prüfung im Planer (keine Doppelwahl, Frauen/Männer zählen als je ein Ziel).
- **OBS-004:** Betrifft nur das **Einlesen** aus XML (`men=`/`women=` werden ignoriert). Werte, die der Planer im Code setzt, sind nicht betroffen. Für die Custom-Script-Datei (F2-01) müssen die Schlüssel `<gruppe>_male`/`_female` verwendet werden, nicht `men`/`women`.

**F2-03.3 – Rechenbeispiele** [V-TEST, Formel; Beliebtheit und Flags neutral = 1,0]

Genre-Vorliebe: Wert aus `programmedatamods.xml` (−2 … +2) → Faktor `1 + 0,5 × Wert` → 95 % Einfluss.

| Ausrichtung | stark interessiert (Genrewert +1,5) Skill 0 / 1 / 2 | schwach interessiert (Genrewert −1,0) Skill 0 / 1 / 2 |
|---|---|---|
| ohne | 1,712 | 0,525 |
| Rang 3 (6/9/12 %) | 1,815 / 1,867 / 1,918 | 0,557 / 0,572 / 0,588 |
| Rang 2 (10/14/18 %) | 1,884 / 1,952 / **2,000** (2,021 gekappt) | 0,578 / 0,598 / 0,619 |
| Rang 1 (15/20/25 %) | 1,969 / **2,000** (2,055) / **2,000** (2,141) | 0,604 / 0,630 / 0,656 |
| zum Vergleich alte Regel +25 % | **2,000** (2,141) | 0,656 |

- **Folge der Grenze 2,0:** Bei Gruppen, die das Genre ohnehin lieben, verpufft ein Teil des Bonus (Rang 1 mit Skill 2 bringt gegenüber Skill 1 nichts mehr). Bei schwach interessierten Gruppen wirkt der Bonus voll, bleibt absolut aber klein.
- **Kostenbasis für den Aufschlag** [H]: der Drehbuchpreis (A6.1: Zufallspreis aus der Vorlage), z. B. als prozentualer Aufschlag je Rang. Nicht die Produktionskosten (die haben eigene Formeln).

**F2-03.4 – Wo der Skill wirkt** [H, aus Code abgeleitet]
- **Empfehlung beim Schreiben speichern:** Der Wert steht dann im Drehbuch und wird unverändert ins Programm kopiert. Kein zusätzlicher Code an der Quotenformel, keine rückwirkende Änderung, Spielstände speichern das Feld automatisch.
- **Verkauf an die Agentur, Lizenzverkauf:** Der Wert reist mit dem Objekt. Ein anderer Sender, der das Programm später besitzt, behält den Bonus. Das ist logisch, weil der Bonus Teil des Inhalts ist.
- **Alternative bei Ausstrahlung:** bräuchte einen senderabhängigen Faktor an genau einer Stelle (z. B. in `GetTargetGroupAttractivityMod`) und neue gespeicherte Skill-Daten. Mehr Code, Risiko doppelter Wirkung.
- **Altspielstand:** Das Feld gibt es schon (Standard 1,0) → keine Migration [V-CODE].
- **Konflikte:** *Trendy* und *International bekannt* (EXT-015) wirken auf die Quote bzw. absolute Zuschauer, nicht auf `targetGroupAttractivity` → kein Doppel, wenn sie an anderer Stelle eingebaut werden. *PR-Liebling/Werbegenie* betreffen Werbeerlöse → kein Doppel. Forschung: offen, solange Inhalte fehlen. **Achtung Grenze 2,0:** Mehrere Boni an derselben Stelle verpuffen gemeinsam.

---

## F2-08 – Ergebnis (outcome), Blockbuster, Produktion

**F2-08.1 – Automatisches Ergebnis aus Wunschwerten?**
- Technisch einfach. Inhaltlich gilt [H]: Würde Ergebnis aus Tempo/Kritik/Potenzial berechnet, wäre es redundant. Die Rohqualität würde dann nur noch an Tempo und Kritik hängen.
- **Unabhängige Ausgangswerte im vorhandenen System:** die Genre-Gewichte (wie wichtig Ergebnis im Genre ist), die gewählten Zielgruppen (Breite des Publikums), die Blockzahl im Verhältnis zum Genre-Bereich, ein Zufallsanteil (`BiasedRandRange`) und Genre-Beliebtheit/Trend zum Schreibzeitpunkt. Diese sind nicht aus Tempo/Kritik ableitbar.

**F2-08.2 – Blockbuster-Auftrag: wo ansetzen?** [V-CODE, V-TEST]

| Ansatz | Wirkung im heutigen System |
|---|---|
| Ergebnis-Startwert im Drehbuch erhöhen | **kaum Wirkung** bei schwacher Besetzung (wird von prodMod gedrückt). Bei starker Besetzung Kappung bei 100 % und höherer Potenzial-Abzug → Tempo/Kritik sinken leicht (siehe Tabelle) |
| Bonus auf das Ergebnis **nach** dem Dreh | wirkt direkt und unabhängig von der Besetzung. Wäre aber eine zweite Stelle neben dem Bekanntheits-Faktor (der wirkt auch nur aufs Ergebnis) |
| Bonus auf prodMod | verbessert **alle drei** Werte (Tempo, Kritik, Ergebnis) → kein reiner Publikumseffekt |
| eigener Wert „Publikumsresonanz“ (siehe F2-04.7) | trennt Publikumserfolg von Handwerk, kein Eingriff in Qualitätsformeln |

**F2-08.3/4 – Zwei Beispielfälle (Testannahmen, keine Messwerte)**

Drehbuch: Action, 2 Blöcke, Tempo 80, Kritik 75, Potenzial 90, Ergebnis 70 (bzw. 90). Action-Gewichte: Ergebnis 0,5 / Kritik 0,2 / Tempo 0,3 [V-DATA]. 5 Rollen (Regie, 2 Darsteller, 2 Nebendarsteller). Glück/Pech neutral.

| Annahme | A: schwach | B: stark |
|---|---|---|
| Eignung der Besetzung (castFit) | 0,35 (wenig passend) | 0,80 (passend) |
| Erfahrung je Person | 1 Job, 5 % Berufs-, 0 % Genre-Erfahrung → castXP 0,396 | 10 Jobs, 60 % Berufs-, 50 % Genre-Erfahrung → castXP 1,076 |
| Sympathie | 0 | 0,5 |
| Firmenqualität | 0,2 | 0,7 |
| Schwerpunkt-Verteilung (0–1) | 0,4 (unpassend) | 0,8 (passend) |
| Bekanntheits-Faktor | 1,05 | 1,525 |
| Genre-Passung des Drehbuchs | 0,829 (mit OBS-006; korrekt wäre 0,832) | 0,829 |

Ergebnisse [V-TEST, Formeln aus `TProduction.GetProductionValueMod`, `FixProgrammeDataValues`, `CalculateScriptPotentialMod`, `CalculateCastFameMod`]:

| | A (Erg. 70) | B (Erg. 70) | A (Erg. 90) | B (Erg. 90) |
|---|---|---|---|---|
| Produktionswert | 0,229 | 0,602 | 0,229 | 0,602 |
| Grundqualität Drehbuch | 0,750 | 0,750 | 0,817 | 0,817 |
| prodMod (nach Abschwächung) | 0,250 | 0,613 | 0,242 | 0,609 |
| Potenzial-Faktor | 1,192 | 1,804 | 1,135 | 1,746 |
| Tempo final | 0,238 | 0,885 | 0,220 | 0,851 |
| Kritik final | 0,223 | 0,829 | 0,206 | 0,798 |
| Ergebnis vor/nach Bekanntheit | 0,208 / 0,219 | 0,774 / **1,000** (gekappt) | 0,247 / 0,260 | 0,957 / **1,000** |
| **Rohqualität** | **0,226** | **0,931** | **0,237** | **0,915** |

Lesart:
- Dasselbe gute Drehbuch ergibt mit schwacher Besetzung/Firma ein **schwaches** Programm (≈ 23 %), mit starker ein sehr gutes (≈ 93 %). Die Produktion entscheidet weit mehr als das Drehbuch.
- **Ergebnis 70 → 90:** schwach +0,011; stark −0,016. Gründe: Kappung bei 100 %, höherer Potenzial-Abzug (`max(0, Grundqualität − Potenzial/2)^1,5`), leicht kleinerer prodMod.
- Die Formeln enthalten noch einen kleinen Zufall (±0,01 in `LogisticalInfluence_Euler`), hier weggelassen.

**F2-08.5 – Hohes Ergebnis mit schwachen Schauspielern?**
- Mit den heutigen Formeln **praktisch nein**: Ein Produktionswert von etwa 0,23 drückt alle drei Werte. Nur das 5-%-Glück (×1,20–1,35) hilft etwas [V-CODE].
- Vorhandene Mechaniken für „unerwartete Erfolge“: Flags **TRASH/BMOVIE** (eigene Zielgruppen- und Qualitätsgewichte, z. B. Trash: Ergebnis 0,6, Tempo 0,6) [V-DATA]; **Genre-Trend/Beliebtheit** (bis ×2 auf die Genre-Vorliebe) [V-CODE]; **outcomeTV** (40 % aus der echten Quote der Premiere) [V-CODE].
- Denkbar [H]: Ein begrenzter, einmaliger Resonanzwert (F2-04.7), der nicht von der Besetzung abhängt. Er wirkt auf das Publikum, nicht auf Kritik oder Kult.

**F2-08.6 – Kostengrundlage Blockbuster-Auftrag** [H]: der Drehbuchpreis der Vorlage (Film: Median 150.000–300.000 [V-DATA]). Vergleich: Produktion eines 2-Block-Films ohne Stars ≈ 70.000 (Firma + Schwerpunkte) plus Gagen. Testbar wären z. B. Aufschläge von 25 %, 50 % und 100 % auf den Drehbuchpreis. Nicht an die Produktion koppeln (kein Doppel).

**F2-08.7 – EXT-011:** Berührungspunkte: Erfahrung der Personen (castXP, Eignung) und die Laien-Regel (Erfahrung erst ab der 3. Produktion). Keine Änderung im Rahmen von EXT-001.

**F2-08.8 – Enttäuschung trotz Spitzenproduktion** [H]: Am saubersten über **einen** getrennten, einmal ausgewürfelten Resonanzwert. Er wirkt auf die Zuschauer-Anziehung (z. B. als Faktor in `MiscMod` oder als eigener Faktor) und auf die Premieren-Bewertung, nicht auf Tempo/Kritik/Ergebnis. Dann gibt es genau **eine** Zufallsstelle für diesen Effekt (neben dem vorhandenen Produktions-Glück, das das Handwerk betrifft).

---

## F2-04 – Kultur, Franchise, Rechte, Fortsetzungen

**F2-04.1 – Kultur** [V-CODE, V-DATA]
- **Kursives „Kultur“** = das Flag **CULTURE (4)**, angehängt an die Genre-Zeile: `TProgrammeLicence` (programmelicence.bmx ~1681: `"|i|" + GetLocale("PROGRAMME_FLAG_CULTURE") + "|/i|"`) und im Drehbuch-Datenblatt (script.bmx ~1351). Es ist **kein Genre**.
- **Wirkung des Flags:** eigene Zielgruppen-Vorlieben (Manager/Rentner +0,2, Kinder −0,1, Jugendliche/Arbeitslose −0,2) und eigene Qualitätsgewichte (Kritik 0,7 / Tempo 0,2 / Ergebnis 0,1, über den Flag-Durchschnitt); Abnutzung ×0,95 [V-DATA, V-CODE].
- **Kultur-Sammy** (`game.award.culture.bmx`): Punkte für jedes ausgestrahlte Programm **mit CULTURE-Flag**: `1000 × Qualität / Blöcke` je Block; LIVE +10 %, TRASH −10 %, BMOVIE −10 %, PAID −20 %. Dazu Nachrichten der Kategorie Kultur mit Gewicht 25 % (`1000 × Qualität × Platzgewicht`). **Gewinn:** 1 Tag lang +10 % Attraktivität für eigene Kultur-Programme und Kultur-Nachrichten (zusätzlich zu den allgemeinen Sammy-Belohnungen).
- **Abgrenzung:** CULTURE (4) = kulturell; **CULT (8)** = Kultstatus (eigene Zielgruppen, Ergebnis 0,3, langsamer Aktualitätsverlust, siehe EXT-005); Nachrichtenkategorie Kultur = Nachrichtensystem. Keine automatische Kopplung im Code [V-CODE].
- **Kulturmagazin ohne neue Genre-ID:** z. B. Hauptgenre **Reportage (300)** oder **Dokumentation (6)** bzw. Show (100) + Flag **CULTURE** [V-DATA: „Was ist Sache“ nutzt Polittalk + CULTURE + LIVE]. Eine Spieler-Auswahl für Flags gibt es heute nicht [N]; Flags kommen aus der Vorlage (fest oder optional/zufällig, `GetFinalFlags`).

**F2-04.2 – Filmreihen und Status** [V-CODE, V-DATA]
- **Keine** wirksame Reihen-Beziehung: Felder `franchiseGUID`, `franchisees[]` und Typ `FRANCHISE` sind im Code angelegt (mit Hinweisen „ignore franchise-licences“ in Filmagentur/Lizenzlisten), werden aber vom Datenbank-Lader **nicht gesetzt**. Die Datenbank hat keine Franchise-Einträge. Nummerierte Titel sind unabhängig.
- Serien (Kopf + Episoden, `parentDataID`) sind etwas anderes und bleiben getrennt.
- **Blockbuster:** kein Status [N]. Nur Achievement „Blockbuster Bronze“ usw.: 40 % Einschaltquote um 20 und 21 Uhr.
- **Kultfilm:** Flag CULT aus der Datenbank (905 Programme laut früherer Zählung).
- **Definitionsvorschlag Blockbuster** [H]: aus messbaren Werten der Premiere, z. B. `outcomeTV` über einer Schwelle **und** relative Quote (Zuschauer / eigenes Zuschauerpotenzial) über einer Schwelle. Nicht allein das Ergebnis.

**F2-04.3 – Minimale Verknüpfung** [H]
- **Vorhanden und wiederverwendbar:** `franchiseGUID` (je Programm ein Franchise) und `franchisees[]`. Sie werden schon gespeichert, weil sie normale Felder sind.
- **Neu nötig:** `relationType` (original/sequel/remake/spinoff), Reihenposition, Bezug auf den Vorgänger (GUID), Rechte (siehe .4), gespeicherte Premierenreaktion (vorhanden: `outcomeTV`) und ggf. Resonanz (F2-04.7).
- **Zuordnung bestehender Reihen:** kuratierte Liste (eigene XML-Datei mit GUID-Gruppen). Hilfreich sind die vorhandenen `tmdb_id`/`imdb_id`/`wikidata_id` je Programm [V-DATA] als sichere Schlüssel. Zuordnung von Hand bzw. halbautomatisch über Wikidata **außerhalb** des Spiels, nicht über Titel-Nummern.

**F2-04.4 – Rechte** [V-CODE, H]
- **Kein** vorhandenes Modell für ein getrenntes Fortsetzungsrecht [N]. Lizenzen kennen nur Senderechte (Besitz, Ausstrahlungslimit, Lizenzflags).
- Möglicher Erwerbsort [H]: Filmagentur (Kauf) oder Drehbuchagentur (Option bei einer eigenen Lizenz); Preisbasis z. B. vom Lizenzpreis des Vorgängers abgeleitet.
- **Wurde ein Vorgänger ausgestrahlt?** [V-CODE] Pro Programm werden Ausstrahlungen gezählt (`GetTimesBroadcasted(owner)`, pro Sender), ebenso `outcomeTV ≥ 0` (erste Ausstrahlung erfolgt). „Eigener Sender hat gesendet“ ist damit prüfbar, „irgendein Sender“ über die Summe.
- **Abgebrochene Sendungen:** Ein Programm zählt als gesendet, wenn `FinishBroadcasting` läuft (also Block für Block). Ob ein unterbrochenes Programm als „vollständig“ zählt, müsste über die Blockzählung entschieden werden [O].
- **Zukünftige/nicht verfügbare Teile:** Über das Erscheinungsdatum (`releaseTime`) prüfbar. Teile, die im Spieljahr noch nicht erschienen sind, einfach ignorieren [H].
- **Teil 3 nach Flop:** Wenn das Recht einmal erworben und gespeichert ist (ein Feld beim Franchise bzw. beim Sender), hängt es nicht an der Quote. Der Code kennt keine automatische Entziehung [H].

**F2-04.5 – Crew früherer Filme** [V-CODE]
- Abrufbar: `TProgrammeData.cast` (`TPersonProductionJob[]` mit Person-ID, Job, Rolle/role-ID). Bei Datenbankfilmen aus `<staff>`, bei Eigenproduktionen aus der Besetzung.
- Vorauswahl in der Studioplanung ist möglich: dieselben Personen in `TProductionConcept.cast` eintragen. Alle Prüfungen (Gage, Alter, Beruf, Verfügbarkeit, Eignung) laufen unverändert [H].
- Achtung: Datenbank-Personen ohne „castbar“-Status können nicht besetzt werden (Laien/Prominente unterscheiden sich, z. B. `IsCastable`) [H].

**F2-04.6 – Hype-Stelle ohne Doppelzählung** [V-CODE]
- Vorhanden: **Trailer/Eigenwerbung** (`TrailerMod`, 50 % Einfluss, je Sender, wird nach der Ausstrahlung zurückgesetzt), **Bekanntheit** (`CastMod`, 20 % Einfluss), **Senderimage** (`PublicImageMod`), **Aktualität** (`GetTopicalityModifier`: ×1,05 bei voller Aktualität, bis ×0,6 darunter).
- **Geeignete Stelle für einen Premierenbonus** [H]: als Faktor **nur vor der ersten Ausstrahlung** (Bedingung `outcomeTV < 0` bzw. eigener Zähler), z. B. gemeinsam mit dem Trailer-Faktor oder als eigener Faktor im selben Block der Attraktivitätsrechnung. `outcomeTV ≥ 0` nach der Premiere schaltet ihn automatisch ab.
- Ein Ableger mit 50 % des Hypes ist rechnerisch trivial (Faktor × 0,5).

**F2-04.7 – Trennung Qualität / Erwartung / Resonanz / Erfolg** [H]
- **Kleinste Lösung:** ein neues gespeichertes Feld `resonance` am Programm, **einmal beim Fertigstellen der Produktion** gewürfelt (dort gibt es schon den einmaligen Glücks-Wurf in `FixProductionMods`). Wirkung nur auf die Zuschauer-Anziehung (begrenzter Faktor) und auf die Premieren-Bewertung. Tempo, Kritik und Ergebnis bleiben unberührt.
- **Wiederverwendung von outcome** wäre schlechter: Ergebnis steckt schon in Rohqualität, Preis und `outcomeTV`. Eine Änderung würde mehrfach wirken.
- **Speichern/Laden:** normales Feld → automatisch gespeichert. Wird nur einmal gesetzt (Bedingung „noch nicht gesetzt“) → kein Neu-Würfeln.
- **Keine Genre-Strafe:** Der Wurf hängt nicht von der Genre-Mischung ab, außer das Konzept bestimmt das bewusst.

**F2-04.8 – Vergleichsgröße der Premiere** [V-CODE]
- Vorhanden: `GetAudienceQuotePercentage` = **Zuschauer / eigenes Zuschauerpotenzial** (berücksichtigt Reichweite und Uhrzeit) und `GetWholeMarketAudienceQuotePercentage` = Zuschauer / Gesamtmarkt (benachteiligt kleine Sender und Nachtzeiten). `outcomeTV` nutzt heute die **zweite**.
- **Robuste Alternative** [H]: die erste Größe (relativ zum eigenen Potenzial). Für Genre und Konkurrenz gibt es keine fertige Referenz [N]; eine einfache, transparente Regel wäre besser als eine Scheingenauigkeit.
- **Beispielkette (Testannahmen, getrennt)**:

| | Qualität (Handwerk) | Erwartung (Hype) | Resonanz (Wurf) | Premiere (relative Quote) | Reaktion | Profit |
|---|---|---|---|---|---|---|
| Teil 1 | 0,82 | gering | +0,06 | hoch | „Erwartungen übertroffen“ | separat (F2-10) |
| Teil 2 | 0,92 | hoch | −0,25 | mittel (Hype hilft beim Start) | „enttäuscht“ | separat |
| Teil 3 | 0,76 | keiner | +0,07 | gut | „positiv überrascht“ → neuer Hype möglich | separat |

Alle Werte sind Annahmen, nicht aus dem Spiel berechnet.

**F2-04.9 – Aufwand und Stufen** [H]

| Stufe | Inhalt | Aufwand | Risiko |
|---|---|---|---|
| 1 | Eigene Fortsetzungen: Franchise-Felder nutzen, Vorgänger-Bezug, Crew-Vorauswahl, Premierenbonus | mittel | gering–mittel (neue Felder, Spielstände) |
| 2 | Bestehende Reihen: kuratierte Zuordnungsdatei, Rechte-Kauf | mittel–aufwendig | mittel (Datenpflege, KI-Lizenzen) |
| 3 | Remake/Spin-off über dieselbe Struktur | gering zusätzlich | gering |

Gemeinsamer Code: Franchise-Felder, Prüfung der Vorgänger, Premieren-Auswertung. Echte Risiken: Serien (nicht vermischen), Mehrfachauslösung (nur einmal setzen), Altspielstände (Standardwerte).

---

## F2-05 – Formate und geldbringende Shows

**F2-05.1 – Auswahlstruktur** [V-CODE, V-DATA]

| Auswahl | product | licence_type | Flags | funktional heute |
|---|---|---|---|---|
| Spielfilm | 1 | 1 | – | ja |
| Dokumentarfilm | 1 (Genre 6) | 1 | – | ja |
| Serie | 2 | 3 + Episoden 2 | – | ja |
| Show aufgezeichnet | 3 | 1 oder 3 | – | ja |
| Live-Show | 3 | 1 | LIVE | ja (Live-Termin bzw. „immer live“) |
| Reportage | 4 | 1 oder 3 | – | ja |
| Live-Reportage | 4 | 1 | LIVE | technisch ja, in den Vorlagen selten [H] |
| Event (z. B. Sport) | 6 | 1/3 | oft LIVE | ja |
| Sonstiges | 7 | – | – | nur vereinzelt [V-DATA] |

LIVEONTAPE wird **automatisch** nach der Live-Ausstrahlung gesetzt (keine Auswahl) [V-CODE].

**F2-05.2 – Direkte Einnahmen** [V-CODE, V-DATA]
- **Call-in (Flag PAID, 128):** pro gesendetem Block `Zuschauer × Erlös je Zuschauer` (`CheckHourlyBroadcastingRevenue` → `EarnCallerRevenue`).
  - Erlös je Zuschauer: `(Tempo × 23 + Kritik × 12) × 0,15 × Aktualität/maxAktualität × Modifikator`, dann `× (1 − 0,85 × eigene Reichweite / Bevölkerung) × Schwierigkeitsfaktor`. Maximal etwa 5,25 je Zuschauer vor Reichweitenabzug.
  - Daten: **12 PAID-Programme** (z. B. „TED am Morgen“, „TED am Abend“, „Der Hammer fällt LIVE“), meist Spielshow/Show, 1–2 Blöcke [V-DATA, Näherung].
  - Das PAID-Flag hat eigene, stark negative Zielgruppenwerte (Kinder −1,5, Jugendliche −0,8, Manager −1,9) [V-DATA].
- **Dauerwerbesendung/Infomercial:** keine Programmlizenz, sondern ein **Werbevertrag**, der als Programm gesendet wird. Erlös `Zuschauer × CPV des Vertrags` (`EarnInfomercialRevenue`), Genre 400, PAID-Zielgruppenwerte [V-CODE].
- **Sponsoring:** Für Nicht-PAID-Programme gibt es denselben Weg (`EarnSponsorshipRevenue`), aber der Erlös je Zuschauer ist standardmäßig 0 [V-CODE].
- Berücksichtigt werden: Zuschauerzahl, Tempo/Kritik, Aktualität, Reichweite, Schwierigkeit. **Nicht** berücksichtigt: Uhrzeit (direkt), Produktionskosten.

**F2-05.3 – Eigenproduktion mit Einnahmen?** [V-CODE] Ja, über das Flag **PAID** im Drehbuch: Flags werden bei der Produktion ins Programm übernommen (`programmeData.SetFlag(script.flags)`). Live und aufgezeichnet verhalten sich gleich (Erlös pro Block). Effekte (`effects`) werden ebenfalls weitergegeben.

**F2-05.4 – Grenze 1 Block, begrenzte Anziehung** [H]
- **1 Block:** beim Erzeugen im Planer erzwingen (Blöcke = 1, wenn PAID).
- **Begrenzte Anziehung:** Das PAID-Flag senkt die Anziehung schon heute über die Flag-Zielgruppen. Zusätzlich wäre ein fester Faktor nur für **eigene** PAID-Produktionen möglich (Bedingung `CUSTOMPRODUCTION` und `PAID`), z. B. in `GetTargetGroupAttractivityMod` oder als `MiscMod`.
- **Prüfung über Uhrzeit, Prime-Tage, Zuschauerfluss:** Ein relativer Faktor bleibt in allen Situationen relativ. Prüfen lässt sich das im Stresstest durch Vergleich mit einem gleichwertigen Nicht-PAID-Programm im selben Slot.
- Normale Spielshows sind nicht betroffen, weil die Regel am Flag hängt, nicht am Genre.

**F2-05.5 – Wirtschaftlichkeit 1-Block-Call-in** [V-TEST Formel, Annahmen]
- Annahmen: Tempo 0,6, Kritik 0,3, volle Aktualität, Reichweite 20 % der Bevölkerung, Schwierigkeit 1,0 → Erlös je Zuschauer `(0,6×23 + 0,3×12) × 0,15 × (1 − 0,85×0,2) ≈ 2,17`.
- Bei 100.000 Zuschauern ≈ 217.000 pro Block; bei 20.000 ≈ 43.000.
- Produktion 1 Block (Firma ohne Erfahrung 30.000 + Schwerpunkte ≈ 15.000 + Gagen) ≈ 60.000–90.000 [Annahme].
- Werbung: Im Werbeplatz dieser Stunde kann trotzdem ein Spot laufen, aber die Zuschauerzahl ist wegen der negativen PAID-Werte niedrig → Werbeziele schwerer erreichbar.
- Wiederholungen: Ausstrahlungslimit aus der Vorlage (z. B. 2×). Aktualität sinkt → Erlös je Zuschauer sinkt.
- Das sind keine Zielwerte. Die tatsächlichen Zuschauerzahlen hängen von Uhrzeit, Konkurrenz und Qualität ab [O].

**F2-05.6 – Formatmatrix** [H, auf Code abgestimmt]
- „Bewertung“ intern: Es gibt **Tempo/Kritik/Ergebnis** (Werte), **Rohqualität/Qualität** (berechnet), **outcomeTV** (Premiere), **Quote** (Ergebnis einer Ausstrahlung). Einen Status „Blockbuster“ gibt es nicht.
- Umsetzung ohne Eingriff ins Original: Blockbuster-Auftrag nur anbieten, wenn `product = 1` (Film) bzw. nach Entscheidung Serie; Knopf sonst deaktiviert mit Tooltip. Eine spätere Klassifikation „Blockbuster“ als neues Feld bzw. aus `outcomeTV` + relativer Quote, nur für Programme, bei denen das erlaubt ist (Film, Live-Show, Live-Event). Reportage (`product = 4`) und aufgezeichnete Show (`product = 3` ohne LIVE) ausnehmen.
- Abgrenzung: Live-Reportage = `product 4` + LIVE → Reportage-Regel greift (Produkttyp vor Flag). Aufgezeichnetes Live-Event (LIVEONTAPE) → war live, gilt als Event.

---

## F2-10 – Risiko, Amortisation, Kosten

**F2-10.1 – Geldbuchungen** [V-CODE] `game.player.finance.bmx`

| Buchung | Typ | einmalig / je … | mit Objektbezug? |
|---|---|---|---|
| Drehbuch kaufen | PAY_SCRIPT | einmalig | ja (Drehbuch) |
| Produktion (Anzahlung 10 % + Rest) | PAY_PRODUCTIONSTUFF | zweimal je Produktion | **nein** (nur Betrag) |
| Lizenz kaufen/verkaufen | PAY/SELL_PROGRAMMELICENCE | einmalig | ja |
| Werbevertrag erfüllt | EARN_ADPROFIT | **einmal bei Vertragsende** | ja (Vertrag) |
| Werbevertrag gescheitert | PAY_PENALTY | einmal | ja |
| Call-in | EARN_CALLERREVENUE | je Block | ja (Programm) |
| Dauerwerbesendung | EARN_INFOMERCIALREVENUE | je Sendung | ja (Vertrag) |
| Sponsoring | EARN_SPONSORSHIPREVENUE | je Block | ja (Programm) |

- Hooks für eine Auswertung: Produktion (`TProduction.PayProduction`/`PayBalance`, kennt Konzept und spätere Lizenz), Ausstrahlung (`FinishBroadcasting` je Block), Werbespot gesendet (`TAdvertisement.FinishBroadcasting` mit Stunde → Programm derselben Stunde), Vertragsende (`EarnAdProfit`). Keine neuen Buchungen nötig.
- PR als eigene Buchung gibt es nicht [N] (Eigenwerbung/Trailer kostet nur den Sendeplatz).

**F2-10.2 – Werbeerlöse verursachungsgerecht verteilen** [H]
- Ein Vertrag zahlt **einmal** beim Ende (`Gewinn` für alle `spotCount` Spots). Jeder gesendete Spot läuft in einer bestimmten Stunde, also nach einem bestimmten Programm.
- Faire Schätzung: `Anteil = Vertragsgewinn / spotCount` je erfolgreich gesendetem Spot, dem Programm der Stunde zugerechnet; erst bei Vertragsende verbuchen (bei Scheitern: Strafe anteilig). Das ist eine **Schätzung** (der Spot zählt auch dann, wenn ein anderes Programm die Zuschauer gebracht hat).
- Ausstrahlungslimits und sinkende Aktualität begrenzen die Anzahl bzw. die Zuschauer weiterer Ausstrahlungen und damit die zurechenbaren Spots.

**F2-10.3 – Drei Verläufe** [Testannahmen, keine Codewerte]
Gleiche Investition 600.000:
- (a) Erste Ausstrahlung mit sehr hoher Quote, drei teure Spots erfüllt + Lizenzverkauf → Gewinn nach Ausstrahlung 1.
- (b) Wie im Konzeptprotokoll (230k, 145k, 100k, 75k, 60k) → Gewinn nach Ausstrahlung 5.
- (c) Werbeziele verfehlt (Strafen), Aktualität fällt → nie amortisiert.
- Mit echten Codeformeln rechenbar wäre das erst mit festgelegten Verträgen, Zuschauerzahlen und Uhrzeiten; am besten als Stresstest-Messung [O].

**F2-10.4 – Preisbasis Rechte/Blockbuster** [H]: Lizenzpreis des Vorgängers (`TProgrammeData.GetPrice`: Qualität, Alter, Blöcke, Ausstrahlungen) bzw. Drehbuchpreis. Doppelkosten-Risiko, wenn derselbe Faktor in Drehbuchpreis **und** Produktion steckt. Frühes Spiel: hohe Fixkosten wirken stark; spätes Spiel: wenig.

**F2-10.5 – Neue gespeicherte Minimaldaten** [H]
- Drehbuch: Wunschwerte, Ausrichtungs-Stufe, Blockbuster-Auftrag (ja/nein), Franchise-/Vorgänger-GUID, Beziehungstyp.
- Programm: `resonance` (einmalig), Premiere ausgewertet (vorhanden: `outcomeTV ≥ 0`), Premierenreaktion (aus `outcomeTV` ableitbar oder eigenes Feld), Franchise-Felder (vorhanden).
- Franchise/Sender: erworbene Rechte (je Sender).
- Alles als normale Felder → automatische Speicherung. Altspielstände: Standardwerte (−1 = „noch nicht gesetzt“). Einmal-Ereignisse immer mit „schon gesetzt?“-Prüfung.

---

## F2-01 – Custom-Script-Datei

1. **XML-Export für Drehbücher/Vorlagen:** [N] Kein Exporter für `TScript`/`TScriptTemplate`. Vorhanden: allgemeine XML-Bausteine (`TxmlDoc.newDoc`, `TDataXmlStorage`) und die Spielstand-Serialisierung [V-CODE]. Ein Writer für konkrete Werte (als `<scripttemplate>` mit `value=`-Feldern) ist machbar. Inhalt: GUID, Titel/Beschreibung je Sprache, product/licence_type, Genres, Flags, Blöcke, Werte (fest), Rollen (`<job … />`), Kind-Vorlagen (Episoden), Zielgruppen (`target_groups` und `_male/_female`-Schlüssel, siehe OBS-004), Studiogröße, Preis, Limits.
2. **Archiv ohne Seiteneffekte:** Wichtig: **Jede XML-Datei im Datenbank-Ordner wird beim Spielstart automatisch geladen** (`TDatabaseLoader.LoadDir` lädt alle `.xml` im Ordner) [V-CODE]. Eine Datei dort würde die Drehbücher als **Vorlagen für alle** (auch die KI-Agentur) einspielen. Deshalb: Archiv **außerhalb** von `res/database/`; „In neuer Partie verfügbar machen“ als bewusster Import, der Vorlagen mit `available="0"` bzw. nur für den Spieler anlegt [H].
3. **Speicherort:** Das Spiel speichert Spielstände im Spielordner (`savegames/`), nicht im Nutzerprofil [V-CODE]. Vorschlag: `savegames/custom_scripts/` oder ein eigener Ordner daneben [H]. Atomar speichern (erst Temp-Datei, dann umbenennen); eigene GUIDs mit Präfix (z. B. `custom-<datum>-<zähler>`); Versionsattribut in der Datei für spätere Formatwechsel.

## F2-02 – Genregewichtung und Laufzeit

1. **OBS-005 bestätigt** [V-CODE]: Nur bei 4 und mehr Genres betrifft es ausschließlich die **Zielgruppen-Vorlieben** (`AudienceAttraction`) des 4. Genres: `attr(all[2], 0,08)` statt `all[3]`. Gewichtung 60/20/12/8 und alle anderen Eigenschaften (Qualitätsgewichte, Tageszeit, Darsteller-Eigenschaften, Schwerpunkte) sind korrekt. Gezielte Korrektur möglich (ein Index).
2. **OBS-006** [V-CODE, V-TEST]:
   - Ist: `rG' = rG/(rG+sG)`; `sG' = sG/(rG' + sG)` (nutzt bereits geändertes rG') → Summe ≠ 1.
   - Richtig: `rG' = rG/(rG+sG)`, `sG' = sG/(rG+sG)`.
   - Passung = `1 − (|rG' − rA| + |sG' − sA|)` mit `rA = Kritik/(Kritik+Tempo)`, `sA = Tempo/(Kritik+Tempo)`.
   - Beispiele: Action (Kritik-Gew. 0,2, Tempo-Gew. 0,3), Drehbuch Kritik 20 / Tempo 80 → Ist **0,429**, richtig **0,600**. Kritiklastiges Genre (0,5/0,1), Drehbuch Kritik 80 / Tempo 20 → Ist **0,874**, richtig **0,933**. Action mit Kritik 75 / Tempo 80 → Ist 0,829, richtig 0,832.
   - Wirkung: geht mit 25 % in den Produktionswert ein → Unterschiede bis etwa 0,04 Produktionswert. Im Original trifft es vor allem unausgewogene Drehbücher. Bei Wunschwerten würde die Korrektur die „ehrliche“ Passung zeigen.
3. **Film-Laufzeit-Toleranz nur für neue Drehbücher:** ja, über eine Konfiguration je Genre, angewandt nur im Planer [H]. Trennung: `scriptProductType = 1` und `scriptLicenceType = 1` = Film; Episoden = `licence_type 2` (1–3 Blöcke); Shows/Live über `product 3/4/6` [V-CODE]. **6 Blöcke über Mitternacht: ungetestet [O]** (Test: 6-Block-Programm um 22 Uhr einplanen und senden).

## F2-06 – Live-Termine [V-CODE]

1. Entstehung: Vorlage mit `live_date` (Code: z. B. „in A–B Stunden“, „in A–B Tagen um C–D Uhr“, „nächster Wochentag A um B–C Uhr“) → `TScript.fixedLiveTime` beim Erzeugen (`_calculateLiveTime`, immer zur Minute :05). Ohne Code → `ALWAYS_LIVE` (frei planbar, jede Ausstrahlung „live“). Vorlagen mit mehr als einer Produktion verlieren ihren festen Termin (main.bmx ~3229).
   - Programm: `releaseTime = Live-Termin`; nach der Ausstrahlung wird LIVE zu LIVEONTAPE.
   - **Verpasster Termin / zu späte Vorproduktion:** Die Prüfung („Live-Termin erreicht, Vorproduktion nicht fertig → abbrechen“) ist im Code **auskommentiert (TODO)**. Was dann genau passiert, ist ungetestet [O].
2. **Fester Tag/Uhrzeit durch den Spieler:** technisch möglich (`fixedLiveTime` setzen). „Flexibel“ = `ALWAYS_LIVE` (vorhanden). Kollisionen: Produktion braucht Zeit (A6.2), Studio muss frei sein, Sendeplatz muss frei sein. Der 24-Tage-Kalender ändert Stunden und Tage nicht; Wochentags-Codes bleiben gültig [H].
3. **Vorlauf-Prüfung** [H]: Termin ≥ jetzt + geschätzte Drehzeit (Konzept-Formel) + Puffer; bei festem Termin Warnung im Planer. Wegen des fehlenden Abbruch-Codes ist diese Prüfung wichtig.

## F2-07 – Beschreibung und Titel

1. **Wiederverwendung von Vorlagentexten** [V-CODE]: Titel/Beschreibungen der Vorlagen enthalten Variablen und Rollenbezüge (`${.self:"role":1:"firstname"}`). Diese hängen an der jeweiligen Vorlage. Eine Synopsis aus **freiem Titel + Format + Genre + Rollen** gibt es nicht [N]. Machbar [H]: kleine Genre-/Format-Textbausteine mit Platzhaltern für Titel und Rollennamen (die Ersetzungs-Mechanik `_ReplaceScriptExpressions` ist vorhanden).
2. **Einmalig bei leerem Feld:** ja, beim Erzeugen, wenn die Beschreibung leer ist; danach normal editierbar. Keine semantische Titeldeutung möglich; robuster Ersatz = Genre-/Format-Bausteine.
3. **Grenzen:** Beschreibung max. 512, Titel max. 128 Zeichen (Eingabefeld). Eigene Texte werden als **ein** Text gespeichert (nicht je Sprache) [V-CODE]. Unicode wird von den Schriften (Noto Sans) unterstützt [H]. Kein Neu-Würfeln: Text einmal setzen und speichern.
4. **Titelvorschläge:** Vorlagentitel können zufällig erzeugt werden (inkl. Schutz vor Doppelung: 5 neue Versuche, sonst „#2“, „#3“ …) [V-CODE]. Für Spieler-Titel wären eigene Titel-Bausteinlisten sinnvoll [H].
5. **Duplikatprüfung:** Vorhanden ist ein **Titelschutz nur für Drehbücher** (`IsTitleProtected`, je Sprache, Kleinschreibung) [V-CODE]. Programmtitel der Datenbank und Originaltitel (`title_original`, EXT-017) sind **nicht** geschützt [N]. Ergänzbar: einmalige Liste aller Programmtitel (alle Sprachen + Original), normalisiert (klein, Rand-Leerzeichen entfernt), plus eigene Drehbücher und Produktionen. Berechtigung für Fortsetzungen über Franchise-GUID und Rechte, nicht über Titelzusätze.

## F2-09 – Dynamische Hilfe

1. **Genre-Gewichte dynamisch anzeigen:** ja. `GetMovieGenreDefinitionCollection().Get([haupt] + neben)` liefert die kombinierten Gewichte (Ergebnis/Kritik/Tempo) jederzeit [V-CODE]. Potenzial: kein Gewicht in der Rohqualität, sondern Hebel für erfahrene Besetzung (A5.4).
2. **Schwerpunkt-Prioritäten:** Die kombinierten `focusPointPriorities` sind ebenso abrufbar [V-CODE]. Eine Rückmeldung zur Verteilung gibt es schon im Studio/Supermarkt (Kommentare des Studio-Managers) [V-CODE, Texte]. Einfache Anzeige „besonders wichtig“ (Priorität ≥ 1,2) / „normal“ ist machbar [H].
3. **Ergebnis im Drehbuch-Datenblatt:** eine weitere Zeile mit vorhandenem `RenderBar` (wie Tempo/Kritik/Potenzial) [V-CODE]. Die Höhe des Datenblatts passt sich dem Inhalt an [H]. Bezeichnung: das Lizenz-Datenblatt nennt den Wert schon **„Zuschauer“** (`MOVIE_TVAUDIENCE`) bzw. Kino-Ergebnis. Vorschlag: „Publikumswirkung“, klar unterschieden von „Potenzial“ [H].

---

## OBS-004 bis OBS-008 (getrennt, keine Änderung ohne Freigabe)

| Nr. | Stand | für EXT-001 relevant, weil … |
|---|---|---|
| OBS-004 | men/women in XML ignoriert | Custom-Script-Datei muss _male/_female nutzen |
| OBS-005 | 4. Genre: falscher Index nur bei Zielgruppen | nur bei Planer mit 3 Nebengenres |
| OBS-006 | Genre-Passung rechnet falsch | Wunschwerte machen den Fehler sichtbarer |
| OBS-007 | undefinierte Genres → Absturzgefahr | Planer darf nur definierte Genres anbieten |
| OBS-008 | Qualitätsverlauf über Blöcke abgeschaltet | relevant für Laufzeit-Ideen |
| neu: Hinweis | Live: Abbruch bei verpasstem Termin auskommentiert (TODO) | Live-Planer braucht Vorlauf-Prüfung |

## Offene Entscheidungen für Fabian und ChatGPT

1. **Premieren-Bewertung:** vorhandenes `outcomeTV` nutzen (dann mit relativer statt Gesamtmarkt-Quote?) oder eigenes Feld?
2. **Resonanz:** eigener einmaliger Wert (empfohlen) statt Eingriff ins Ergebnis?
3. **Blockbuster-Auftrag:** Da das Drehbuch-Ergebnis kaum wirkt – soll der Auftrag stattdessen die **Resonanz-Chance** verbessern oder einen Bonus nach dem Dreh geben?
4. **Zielgruppen:** Regel „stärkster Rang“ bei Überschneidungen bestätigen; wie mit der 2,0-Grenze umgehen?
5. **Franchise:** vorhandene Felder nutzen; Rechte je Sender oder je Franchise; muss der eigene Sender die Vorgänger gesendet haben?
6. **Call-in-Formate:** PAID-Flag als Kennzeichen bestätigen; Höhe des Zusatz-Malus.
7. **Archiv-Datei:** Ordner außerhalb der Datenbank; Import nur bewusst?
8. **Live:** feste Termine mit Vorlauf-Prüfung; flexible über „immer live“.
9. Korrektur der OBS-Befunde (Balancing-Entscheidung).

## Status aller Fragen

| Frage | Status |
|---|---|
| F2-01.1–3 | beantwortet |
| F2-02.1–2 | beantwortet; F2-02.3: 6 Blöcke über Mitternacht offen [O] |
| F2-03.1–4 | beantwortet (Anzeige der neuen Ausrichtung braucht kleine Erweiterung) |
| F2-04.1–3, .5–.7, .9 | beantwortet |
| F2-04.4 | beantwortet; „vollständig gesendet“ bei Abbruch offen [O] |
| F2-04.8 | beantwortet; Referenz für Genre/Konkurrenz nicht vorhanden [N] |
| F2-05.1–4, .6 | beantwortet |
| F2-05.5 | Formel belegt, Zahlen sind Annahmen; echte Zuschauerzahlen offen [O] |
| F2-06.1–3 | beantwortet; Verhalten bei verpasstem Live-Termin ungetestet [O] |
| F2-07.1–5 | beantwortet |
| F2-08.1–8 | beantwortet (Beispiele als Testannahmen) |
| F2-09.1–3 | beantwortet |
| F2-10.1, .2, .4, .5 | beantwortet |
| F2-10.3 | nur als Testannahmen; echte Verläufe brauchen Stresstest-Messung [O] |
