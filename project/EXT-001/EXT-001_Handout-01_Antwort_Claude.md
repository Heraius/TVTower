# TVTower – Personal Edition
## EXT-001 · Rückgabe-Handout 01 – Antworten zum Drehbuchplaner

**Von:** Claude (technischer Hauptentwickler) → Fabian → ChatGPT
**Stand:** 26.12.2026 · **Art:** reine Quellcode- und Datenanalyse. Es wurde **nichts** an Code, Datenbank, Grafik oder Balancing geändert.

---

## 1. Untersuchter Stand

| Punkt | Wert |
|---|---|
| Repository | Fork `Heraius/TVTower`, Branch `experiment/stresstest` |
| Commit | `ab29cda` (26.12.2026); Spielcode identisch mit Upstream `f54ce66` (28.10.2026) plus unsere Absturz-Korrekturen (die Produktion nicht rechnerisch verändern) |
| Datenbank | `res/database/Default/` inkl. `user/*.xml` (Stand Upstream 10/2026): 5.825 Programme, rund 1.260 Drehbuchvorlagen inkl. Episoden |
| Kennzeichnung | **[V-CODE]** im Code geprüft · **[V-DATA]** in den Daten belegt · **[V-TEST]** gemessen · **[H]** Hypothese · **[N]** nicht vorhanden · **[O]** offen |

Hinweis: Es wurde in dieser Runde **kein** Spieltest ausgeführt. Alle Zahlenbeispiele sind mit den Formeln aus dem Code von Hand nachgerechnet (Python), nicht im laufenden Spiel gemessen.

---

## 2. Kurzfassung

**Bereits vorhanden (gute Nachricht):**
- Eine **vollständige Produktionskette** Drehbuch → Konzept → Besetzung → Produktionsfirma → Schwerpunkte → fertige Lizenz. Ein selbst erzeugtes Drehbuch (`TScript`) kann diese Kette unverändert nutzen.
- **Datengetriebene Genre-Definitionen** (`config/programmedatamods.xml`): je Genre Gewichte für Kritik/Tempo/Ergebnis, Zielgruppen-Vorlieben, Tageszeit-Faktoren, Darsteller-Eigenschaften, Schwerpunkt-Prioritäten, gute/schlechte Nachfolger.
- **Mischgenres werden schon gewichtet verrechnet**: Hauptgenre 75 %, ein Nebengenre 25 % (bei zwei Nebengenres 60/25/15).
- **Eigene Titel und Beschreibungen** kann der Spieler schon heute eingeben (Fenster „Texte bearbeiten“ im Supermarkt, Titel max. 128, Beschreibung max. 512 Zeichen).
- Geeignete **GUI-Bausteine** sind vorhanden: Regler mit Stufen (die Produktionsschwerpunkte sind `TGUISlider`), Dropdown, Eingabefeld, Listen, modale Fenster, Datenblatt mit Balken.
- Der schreibende **Drehbuchautor ist bereits ein eigenes Objekt** mit eigener Fläche (heute nur Ablageziel zum Zurückverkaufen).

**Fehlt:**
- Eine Bewertung, wie gut Genres **innerhalb eines Programms** zusammenpassen [N]. Die vorhandene „Kompatibilität“ betrifft nur aufeinanderfolgende Sendungen.
- Eine **genreabhängige Laufzeitbewertung** [N]. Die Blockzahl wirkt nur allgemein (Kosten, Zeit, Preis, Ablauf), nicht je Genre.
- Eine **Schreibdauer** für Drehbücher [N]. Drehbücher entstehen sofort.
- Eine Oberfläche zur **Zielgruppenwahl** [N].

**Überraschend / Korrekturen zu ChatGPTs Annahmen:**
1. **`potential` ist NICHT ungenutzt** (die XML-Doku ist veraltet). Es ist der Balken „Potenzial“ und wirkt in der Produktion (A5.2).
2. **Der Balken „Ergebnis“ (`outcome`) wird im Drehbuch-Datenblatt gar nicht angezeigt**, zählt aber mit (A5.2).
3. **„Optionale“ Rollen (`required="0"`) sind nicht optional für den Spieler.** Sie werden beim Erzeugen des Drehbuchs zufällig mit aufgenommen oder weggelassen; danach muss **jede** Rolle besetzt werden (A3.1).
4. **`slope` ist nicht linear.** Schon `slope="25"` liefert im Mittel fast die Bereichsmitte (A5.3).
5. **Die Datenblatt-Drehzeit („7,5 h“) ist eine andere Formel** als die tatsächliche Drehzeit im Studio (A6.2).
6. Schrift ist **Noto Sans**, nicht Source Sans Pro (B2.4).
7. Der im Code vorgesehene **Qualitätsverlauf über mehrere Blöcke ist abgeschaltet** (berechnet, aber nicht angewendet). Lange Sendungen haben heute keinen Qualitätseffekt (A2.3).
8. Nebenbefunde (Fehler im Original, nicht EXT-001-spezifisch): siehe Abschnitt 9.

---

## 3. Priorität A – Spielmechanik und Mathematik

### A1 – Genres

**A1.1 – Vorhandene Genres** [V-CODE] `TVTProgrammeGenre` (game.gameconstants.bmx), Namen aus den Sprachdateien.

| ID | Deutsch | Art |
|---|---|---|
| 0 | Sonstiges | allgemein |
| 1 | Abenteuer | Film/Serie |
| 2 | Action | Film/Serie |
| 3 | Trickfilm | Film/Serie |
| 4 | Krimi | Film/Serie |
| 5 | Komödie | Film/Serie |
| 6 | Dokumentation | Film/Serie (auch nicht-fiktional genutzt) |
| 7 | Drama | Film/Serie |
| 8 | Erotik | Film/Serie |
| 9 | Familie | Film/Serie |
| 10 | Fantasy | Film/Serie |
| 11 | Historisch | Film/Serie |
| 12 | Horror | Film/Serie |
| 13 | Monumental | Film/Serie |
| 14 | Mystery | Film/Serie |
| 15 | Liebesfilm | Film/Serie |
| 16 | SciFi | Film/Serie |
| 17 | Thriller | Film/Serie |
| 18 | Western | Film/Serie |
| 100 | Show | Show (Obergruppe) |
| 101 | Polittalk | Show |
| 102 | Musikshow | Show |
| 103 | Talkshow | Show |
| 104 | Spielshow | Show |
| 200 | Event | Event (Obergruppe) |
| 201 | Politik | Event |
| 202 | Musik und Gesang | Event |
| 203 | Sport | Event |
| 204 | Showbiz | Event |
| 300 | Reportage | Reportage (Obergruppe) |
| 301 | Boulevard | Reportage |
| 400 | Infomercial | intern (Dauerwerbesendung) |
| 401 | NewsSpecial | intern |

- Die „Hierarchie“ besteht nur aus den Nummernbereichen (100er Shows, 200er Events, 300er Reportagen). Es gibt keine echte Eltern-Kind-Beziehung im Code [V-CODE].
- **Nachrichtenthemen sind ein eigenes System** (Politik/Wirtschaft, Showbiz, Sport, Technik/Medien, Tagesgeschehen, Kultur; `config/newsgenres.xml`) und haben mit Programmgenres nichts zu tun [V-CODE].
- Für 401 (NewsSpecial) gibt es **keine** Genre-Definition in `programmedatamods.xml` [V-DATA] → darf im Planer nicht angeboten werden (siehe A1.2).

**A1.2 – Regeln für Haupt-/Nebengenres**
- Es gibt **keine** Liste erlaubter Kombinationen und keine Prüfung auf „unsinnige“ Mischungen [N; geprüft: Datenbank-Lader `game.database.bmx` ~1511 und ~1900, `TScriptTemplate`, `TScript`, Produktion].
- Anzahl: technisch beliebig viele Nebengenres. Rechnerisch genutzt werden aber nur die **ersten vier Genres** insgesamt (Haupt + 3 Neben), weitere werden ignoriert [V-CODE] `createAggregatedMovieGenreDefinition`. In den Daten kommen höchstens **2 Nebengenres** vor (0: 278, 1: 813, 2: 4.734 Programme) [V-DATA].
- Doppelte Nebengenres werden beim Laden verworfen; Nebengenre 0 wird bei der Produktion übersprungen [V-CODE] (`game.database.bmx`, `TProduction.FillProgrammeData`).
- **Risiko:** Ein Genre ohne Definition (z. B. 401) in einer Mischung führt beim Zusammenrechnen zu einem Zugriff auf ein leeres Objekt → **Absturzgefahr** [H, aus dem Code abgeleitet: `all[i]` wird ohne Prüfung benutzt]. Der Planer darf nur Genres anbieten, die in `programmedatamods.xml` definiert sind.

**A1.3 – Rechnerische Wirkung der Genres** [V-CODE]

Aus Haupt- und Nebengenres wird eine **kombinierte Genre-Definition** gebildet (`TMovieGenreDefinitionCollection.Get([haupt]+neben)`):

| Anzahl Genres | Gewichte |
|---|---|
| 1 | 100 % |
| 2 | 75 % / 25 % |
| 3 | 60 % / 25 % / 15 % |
| 4 | 60 % / 20 % / 12 % / 8 % |

Die Gewichtung gilt für:
- **Rohqualität:** `Rohqualität = Kritik × KritikGewicht + Tempo × TempoGewicht + Ergebnis × ErgebnisGewicht` (`TProgrammeData.GetQualityRaw`). Die drei Gewichte stehen je Genre in `programmedatamods.xml` (`review-mod`, `speed-mod`, `outcome-mod`, Summe meist 1,0; Tabelle in Anhang A).
- **Zielgruppen-Vorlieben** (`audienceAttractions`, Werte −2 bis +2 → Faktor 0 bis 2 via `1 + 0,5 × Wert`).
- **Tageszeit-Faktoren** (`timeMods`, je Stunde).
- **Abnutzung/Erholung der Aktualität** (`wearoff-mod`, `refresh-mod`).
- **Darsteller-Eigenschaften** (`castAttributes`, z. B. Kraft bei Action) und **Schwerpunkt-Prioritäten** (`focusPointPriorities`, z. B. Stunts 1,3 bei Action).

**Nur das Hauptgenre** zählt für:
- **Beliebtheit/Trend** (`GenrePopularityMod = 1 + Beliebtheit/100`, begrenzt 0–2) und die Aktualitätserholung.
- **Zuschauerfluss** zum nächsten Programm (gute/schlechte Nachfolger).
- **„Top-Genre“-Bonus** der Besetzung und Genreerfahrung (Nebengenre: 40 % Anteil an der Genre-Eignung, halbe Erfahrung).

Preis: Das Genre wirkt **indirekt** über die Rohqualität auf den Lizenzpreis, nicht direkt [V-CODE] `TProgrammeData.GetPrice`.

**A1.4 – Gibt es eine Genre-Harmonie innerhalb eines Programms?**
- **[N]** Es gibt keine Bewertung, ob zwei Genres in **einem** Programm zusammenpassen.
- Die vorhandenen Listen `goodFollower`/`badFollower` bewerten **aufeinanderfolgende Sendungen** (Zuschauerfluss: gleiches Genre ×1,0, guter Nachfolger ×0,7, neutral ×0,35, schlechter Nachfolger ×0,1) [V-CODE] `GetAudienceFlowMod`.
- **Fachlich ungeeignet** für die Programm-Mischung: „Horror nach Komödie ist ein schlechter Übergang“ ist etwas anderes als „Horror-Komödie ist ein schlechtes Konzept“. Die Matrix würde die falsche Sache bewerten [H, inhaltlich].
- Vorhanden ist nur `CalculateGenreCriteriaFit` (A1.6): Sie prüft, ob das **Verhältnis Kritik zu Tempo** des Drehbuchs zum Genre passt.

**A1.5 – Beispiel Fantasy + SciFi gegenüber nur Fantasy** [V-CODE, V-DATA]
- **Rohqualitäts-Gewichte:** Fantasy (0,6/0,2/0,2) und SciFi (0,6/0,2/0,2) sind identisch → **keine Änderung**.
- **Zielgruppen:** 75 % Fantasy-Werte + 25 % SciFi-Werte. Wer SciFi mehr mag als Fantasy, wird etwas stärker angesprochen und umgekehrt.
- **Schwerpunkt-Prioritäten:** Kulissen 0,75×1,3 + 0,25×1,4 = **1,325**; Ausstattung 0,75×1,3 + 0,25×1,0 = **1,225**; VFX 0,75×1,1 + 0,25×1,3 = **1,15**.
- **Beliebtheit und Zuschauerfluss:** nur Fantasy.
- **Ungewohnte Mischungen sind erlaubt und neutral.** Es gibt keine automatische Benachteiligung [N].
- **Die Reihenfolge zählt:** Das erste Genre bekommt 75 % Gewicht und bestimmt Beliebtheit und Zuschauerfluss allein. „SciFi + Fantasy“ verhält sich also anders als „Fantasy + SciFi“.

**A1.6 – Grundlage für eine einfache Ergänzung (noch kein Entwurf)**
- Vorhandene Daten, die sich eignen würden: die **Zielgruppenprofile** je Genre (wie stark sich zwei Genres in ihrem Publikum überschneiden) und die **Rohqualitäts-Gewichte** (wie ähnlich die Genres „funktionieren“).
- Beide lassen sich **automatisch** aus der vorhandenen Konfiguration berechnen. Eine von Hand gepflegte Harmonie-Matrix mit 31×31 Werten wäre dann unnötig [H].
- `CalculateGenreCriteriaFit` ist ebenfalls vorhanden, enthält aber einen **Rechenfehler** (siehe Abschnitt 9, OBS-006) und müsste vorher korrigiert werden.

### A2 – Laufzeit und Sendeblöcke

**A2.1 – Grenzen** [V-CODE, V-DATA]
- **Datenbank:** keine Ober-/Untergrenze im Lader; Werte 1 bis 12 kommen vor (12 Blöcke: ein Monumentalfilm) [V-DATA].
- **Code:** keine feste Obergrenze gefunden [N; gesucht nach Begrenzungen von `blocks` in Lader, Script, Produktion, Planer].
- **Produktion:** Bei Kosten und Drehzeit werden **4 und mehr Blöcke gleich behandelt** (Fall „Default“) [V-CODE] `GetProductionCost`, `GetBaseProductionTime`.
- **Programmplaner:** Blöcke belegen aufeinanderfolgende Stunden; sehr lange Sendungen werden mit Mittelteil-Grafiken gezeichnet [V-CODE] `TGUIProgrammePlanElement` (`pp_programmeblock…`). Ob über Mitternacht hinaus korrekt geplant und angezeigt wird, ist ungetestet [O; Test: 6-Block-Programm um 22 Uhr einplanen].
- Sonderfälle: Sendezeit-Fenster (`broadcastTimeSlotStart/End`) werden aus der Blockzahl ergänzt [V-CODE] `TScript.CreateFromTemplate`.

**A2.2 – Was ist ein Block?**
- Ein Block = **eine Stunde** im Sendeplan [V-CODE/V-DATA, Planer].
- Pro Stunde gibt es einen eigenen Werbeplatz, und die Zuschauer werden **pro Block** neu berechnet. Nachrichten liegen zwischen den Stunden [V-CODE].
- **Drehzeit ist keine Blockzahl:** Sie wird in Spielminuten/-stunden berechnet und hängt nur teilweise von der Blockzahl ab (A6.2).
- Richtige Einheit: **Block = Sendestunde**; Drehzeit = Spielstunden.

**A2.3 – Wo wirkt die Blockzahl?** [V-CODE] (keine Genre-Abhängigkeit [N])

| Bereich | Formel / Wirkung | Fundstelle |
|---|---|---|
| Drehbuch erzeugen | `blocks = BiasedRandRange(min, max, slope)` | `TScriptTemplate.GetBlocks` |
| Drehzeit (Grundwert) | Grundzeit ×0,6 / ×1,0 / ×1,25 / ×1,4 (1 / 2 / 3 / ≥4 Blöcke) und steilere Zeit je Schwerpunktpunkt | `TProductionConcept.GetBaseProductionTime` |
| Schwerpunkt-Kosten | Grundpreis je Punkt 750 / 1.000 / 1.150 / 1.200 (1 / 2 / 3 / ≥4) | `GetProductionCost` |
| Produktionsfirma | Faktor `0,3 + 0,7 × Blöcke` | `TProductionCompanyBase.GetFee` |
| Gagen | Faktor `0,25 + 0,75 × Blöcke` | `TPersonProductionData.GetBaseFee` |
| Lizenzpreis | Faktor `Blöcke × 0,92^(Blöcke−1)` | `TProgrammeData.GetPrice` |
| Qualitätsverlauf beim Senden | wird berechnet (ab Block 2: gute Qualität bis +0,1, schlechte bis −0,2), **die Anwendung ist im Code aber auskommentiert → wirkt nicht** | `GetQualityOverTimeEffectMod`, `TAudienceAttraction.Recalculate` |
| Genre-Trend | Ausstrahlung zählt ×1,0 / 1,4 / 1,6 / 1,8 | `TGenrePopularity.FinishBroadcastingProgramme` |
| Rohqualität, Tempo, Zuschauerwert | **keine** direkte Wirkung | – |
| Studiogröße | **keine** Wirkung (kommt aus der Vorlage) | – |

**A2.4 – Blockverteilung in der Datenbank** [V-DATA] (vollständige Tabellen in Anhang B)

Filme (Einzellizenz, nicht live), n = 5.040 (davon 5.024 in den 18 Filmgenres):

| Genre | n | Median | typisch (10–90 %) | min–max |
|---|---|---|---|---|
| Abenteuer | 165 | 2 | 2–3 | 1–3 |
| Action | 436 | 2 | 2–3 | 1–3 |
| Trickfilm | 385 | 2 | 1–2 | 1–5 |
| Krimi | 138 | 2 | 2–2 | 1–4 |
| Komödie | 889 | 2 | 2–2 | 1–4 |
| Dokumentation | 71 | 2 | 1–2 | 1–4 |
| Drama | 539 | 2 | 2–3 | 1–4 |
| Erotik | 202 | 2 | 2–2 | 1–4 |
| Familie | 221 | 2 | 2–2 | 1–3 |
| Fantasy | 133 | 2 | 2–3 | 1–5 |
| Historisch | 8 | 2 | 2–3 | 2–4 |
| Horror | 475 | 2 | 2–2 | 1–3 |
| **Monumental** | 82 | **3** | **3–4** | 2–12 |
| Mystery | 9 | 2 | 2–3 | 2–3 |
| Liebesfilm | 278 | 2 | 2–2 | 2–4 |
| SciFi | 392 | 2 | 2–3 | 1–3 |
| Thriller | 499 | 2 | 2–3 | 2–4 |
| Western | 102 | 2 | 2–3 | 2–4 |

- **Serien** (537 Serien, Episoden erben die Blockzahl): fast immer **1 Block** je Folge (Krimi/Drama/Doku teils 2). Episoden je Serie: Median 6, typisch 4–9, max. 31.
- **Live:** Sport 3, Musikshow 3 (teils 2), Event 2–3, Talkshow 1, Spielshow 1–2.
- **Drehbuchvorlagen** (Filme, n = 157): meist fest 2 Blöcke (108×), dann 3 (20×), 2–3 (15×).
- Beobachtung, keine Designregel: Abgesehen von Monumental (3–4) und Serien (1) ist **2 Blöcke** fast überall der Normalfall.

**A2.5 – Bevorzugter Bereich je Genre als Konfiguration**
- Technisch gut geeignet: ein zusätzliches Attribut je Genre in `programmedatamods.xml` (z. B. `blocks-min`/`blocks-max`). Das Lesen läuft schon über `TMovieGenreDefinition.LoadFromMap` [V-CODE]. Die Mischung mit Nebengenres könnte die vorhandene Gewichtung (75/25 …) übernehmen.
- Gründe dagegen [H]: (1) Die Daten zeigen kaum Unterschiede außer bei Monumental und Serien → wenig spielerischer Gewinn. (2) Lange Sendungen werden schon über Kosten und Zeit geregelt (A2.6). (3) Gegenüber der KI: Ihre gekauften Drehbücher kennen keine Genre-Laufzeitregel.

**A2.6 – Abweichungen und Vergleich im IST-System** [V-CODE, Rechnung]

Annahmen: Produktionsfirma ohne Erfahrung, keine Sympathie, 10 Schwerpunktpunkte (3/3/2/2) in Qualitätskategorien, fiktional, Schwierigkeit „normal“.

| | 1 Block | 2 Blöcke | 3 Blöcke | 6 Blöcke |
|---|---|---|---|---|
| Produktionsfirma | 30.000 | 51.000 | 72.000 | 135.000 |
| Schwerpunkt-Kosten | 15.000 | 20.000 | 23.000 | 24.000 |
| Gagen-Faktor | ×1,00 | ×1,75 | ×2,50 | ×4,75 |
| Drehzeit | 19,7 h | 23,4 h | 25,8 h | 27,2 h (= wie 4 Blöcke) |
| Lizenzpreis-Faktor | ×1,00 | ×1,84 | ×2,54 | ×3,95 |
| Qualitätsverlauf (berechnet, aber ohne Wirkung) | – | – | – | – |

- Eine **1-Block-Komödie** und ein **1-Block-Monumentalfilm** werden heute exakt gleich behandelt; ebenso 6-Block-Komödie und 6-Block-Monumentalfilm. Unterschiede entstehen nur durch die Genre-Werte (Zielgruppen, Gewichte), **nicht** durch die Länge [N].
- **Schon vorhandene Laufzeitfolgen:** Kosten, Gagen, Preis, Werbeplätze, Genre-Trend. Ein zusätzlicher Abzug sollte diese **nicht** noch einmal treffen. Der vorgesehene „Qualitätsverlauf“ über die Blöcke ist im Original abgeschaltet (OBS-008); er wäre der natürliche Ort für „zu lange Sendungen ermüden“.
- Geeignet für einen Laufzeit-Abzug wären am ehesten **Tempo** (zu lang = langatmig) oder **Kritik**. Ungeeignet: **Ergebnis** (würde die Ausstrahlungs-Qualität doppelt treffen), Preis und Drehzeit (schon belegt) [H].

### A3 – Besetzung und Rollen

**A3.1 – Jobs und Rollen** [V-CODE] `TVTPersonJob`, `TPersonProductionJob`

| ID | Job | in Produktionen |
|---|---|---|
| 1 | Regisseur | ja |
| 2 | Darsteller (Hauptrolle) | ja |
| 4 | Drehbuchautor | ja |
| 8 | Moderator | ja |
| 16 | Musiker | ja |
| 32 | Nebendarsteller | ja |
| 64 | Gast | ja |
| 128 | Reporter | ja |
| 256–4096 | Politiker, Maler, Schriftsteller, Model, Sportler | nur als Beruf, nicht besetzbar |

Felder je Rolle: `function` (Job), `required`, `gender` (0 egal, 1 männlich, 2 weiblich), `country`, `role_guid` (feste Figur), `random_role` (Figur wird erzeugt), `person` (vorbesetzt), `index` (Position/Überschreiben bei Episoden).

- **`required="1"`:** Rolle ist immer im Drehbuch.
- **`required="0"`:** Rolle kommt beim **Erzeugen** des Drehbuchs zufällig dazu (0 bis alle, stark Richtung 0; `BiasedRandRange(0, n, 0,15)`). Danach ist sie eine normale Rolle [V-CODE] `GetFinalJobs`.
- **Wichtig:** Ein Konzept ist erst „geplant“, wenn **alle** Rollen besetzt sind (`IsCastComplete`). Für den Spieler gibt es keine optionalen Rollen [V-CODE].
- **Geschlecht:** Wird es nicht eingehalten, sinkt die Eignung mit 80 % Wahrscheinlichkeit auf 10–20 %; 8 % Glück (110–120 %), sonst keine Änderung [V-CODE] `CalculateCastFit`.

**A3.2 – Mindest-/Höchstzahlen**
- Keine festen Mindest- oder Höchstzahlen je Format oder Genre im Code [N]. Die Besetzung kommt allein aus der Vorlage.
- Grenzen: Die Rollenzahl erhöht die „Komplexität“ (A3.3). Die Besetzungsliste im Supermarkt ist scrollbar [V-CODE] `TGUICastSlotList`. Eine harte Obergrenze im Code wurde nicht gefunden [N]; die Vorlagen haben 0 bis 16 Pflichtrollen [V-DATA].

**A3.3 – Wirkung der Besetzung** [V-CODE] (Reihenfolge der Verrechnung)

1. **Eignung je Person** (`CalculateCastFit`):
   - Genre-Eignung: 60 % Hauptgenre + 40 % Nebengenres, aus der **Anzahl** bisheriger Produktionen im Genre (nicht aus dem Erfahrungsbalken).
   - Job-Eignung aus Anzahl erledigter Jobs.
   - `Personeneignung = (0,3 × Genre + 0,7 × Job) × Geschlecht`; ohne Jobwissen mit 85 % Wahrscheinlichkeit ×0,25; dann ×0,75 × Eigenschafts-Faktor (grüne/rote Eigenschaften); danach 60 % davon + 40 % Berufserfahrung; zum Schluss eine Kurve, die kleine Werte anhebt.
   - Dieselbe Person zweimal: anderer Job mit 75 % Wahrscheinlichkeit halbiert, gleicher Job mit 95 % Wahrscheinlichkeit −0,05.
2. **Mittelwert** aller Personen, gewichtet (Regisseur, Darsteller, Drehbuchautor, Moderator ×2, übrige ×1) → `castFit`.
3. **Komplexität:** `1 − 0,9^Rollenzahl` (1 Rolle 0,10; 5 Rollen 0,41; 10 Rollen 0,65).
4. **Sympathie:** Mittelwert aller Rollen (leere zählen als 0).
5. **Produktionswert** (`TProduction.GetProductionValueMod`):
   `Wert = 0,25 × Genre-Passung des Drehbuchs + 0,25 × (castFit − 0,1) + 0,2 × castFit × Komplexität + 0,3 × (Firmenqualität − 0,2)`, mindestens 0; dann `× (0,8 + 0,2 × Sympathie)`; dann `× (1 + 0,4 × (Schwerpunkt-Verteilung − 0,5))`; dazu ein Punkte-Bonus, der praktisch 0 ist (Abschnitt 9, OBS-002).
6. **Potenzial-Faktor:** `1 + gewichtete Erfahrung der Besetzung × Drehbuch-Potenzial` (A5.4).
7. **Bekanntheit:** gewichteter Mittelwert `1 + 0,75 × Bekanntheit + 0,25 × Erfahrung` (Gast ×3, Musiker ×2) → wirkt nur auf **Ergebnis** (A5.4).
8. **Kosten:** Summe aller Gagen (abhängig von Job, Eigenschaften, Bekanntheit, Erfahrung, Sympathie bis −25 %, Blöcke). **Dauer:** Die Besetzung beeinflusst die Drehzeit **nicht**.

- Sehr kleine Besetzung: geringe Komplexität → kleiner Bonus-Anteil (0,2 × castFit × Komplexität), aber günstig.
- Große Besetzung: höherer Bonus-Anteil möglich, aber teurer, und jede schlecht passende Person drückt den Mittelwert.

**A3.4 – Sonderformate**
- Doku nur mit Moderator/Reporter, Doku mit 2–5 Darstellern, Film mit nur einem Darsteller: **technisch möglich**, da die Rollen frei aus der Vorlage kommen [V-CODE]. Beispiele in den Daten: Shows mit Regisseur + Moderator („Was ist Sache“) [V-DATA].
- **Ohne Regisseur:** technisch möglich (keine Pflicht im Code), Vorlagen mit 0 Pflichtrollen existieren [V-DATA]. Wie sich ein Konzept mit **null** Rollen verhält (Mittelwerte durch 0 werden abgefangen, `castFit = 0`), ist ungetestet [O].

**A3.5 – Hat eine große Besetzung schon Nachteile?**
- Ja: **Kosten** (jede Person kostet), **Mittelwert-Risiko** (eine schlechte Wahl zieht alle runter), **mehr Aufwand** für den Spieler [V-CODE].
- Vorteil großer Besetzung: Komplexitäts-Bonus bis +0,2 bei guter Eignung.
- Ein zusätzliches Genre-Strafsystem für die Rollenzahl erscheint **überflüssig** [H].
- **Ausnutzbar** wäre im Planer: sehr wenige, sehr erfahrene Personen (hohe Eignung, kleine Kosten). Der Komplexitäts-Bonus fehlt dann aber [H]. Die bloße Darstellerzahl ist als Qualitätskriterium nicht sinnvoll.

**A3.6 – Vorlagen wiederverwenden**
- Ja, empfehlenswert: Die Rollenlisten vorhandener Vorlagen je Format (Film, Serie, Show, Reportage) als **Grundbesetzung** nehmen und optional Rollen ergänzen lassen [H].
- Zu prüfen im Planer: nur besetzbare Jobs (IDs 1–128), Geschlecht 0/1/2, mindestens eine Rolle (Sicherheitsregel), sinnvolle Höchstzahl (Vorschlag aus Daten: ≤ 16).
- Datenbeispiele: Film-Komödie: Regisseur + 2 Darsteller (w/m) + bis zu 2 zufällige Nebendarsteller; Polittalk: Regisseur + Moderator [V-DATA].

### A4 – Zielgruppen, Trends, Attraktivität

**A4.1 – Bedeutung** [V-CODE, V-DATA]
- Zielgruppen (Bitmaske): Kinder 1, Jugendliche 2, Hausfrauen 4, Arbeitnehmer 8, Arbeitslose 16, Manager 32, Rentner 64, Frauen 128, Männer 256.
- **`target_groups`** (Bitmaske): ausgewählte Zielgruppen bekommen **+25 % Attraktivität** (`GetTargetGroupAttractivityMod`). Bei Frauen/Männer nur der jeweilige Anteil.
- **`targetgroupattractivity`**: Feinfaktoren je Zielgruppe (Standard 1,0; z. B. `teenagers="2"` = doppelt). Mit `_male`/`_female` getrennt.
- **Achtung, Fehler im Original:** Die Schlüssel `men=` und `women=` werden vom Lader **nicht gelesen** (gesucht werden nur die sieben Grundgruppen). Das betrifft **2.393 von 5.019** Einträgen in den Daten (siehe Abschnitt 9, OBS-004) [V-CODE, V-DATA].
- Wertebereich insgesamt: Die Zielgruppen-Attraktivität wird am Ende auf 0–2 begrenzt [V-CODE] `GetTargetGroupAttractivity`.

**A4.2 – Zusammenspiel** [V-CODE] `TAudienceAttraction.GetTargetGroupAttractivity`
- `Genre-Vorliebe (0–2, Einfluss 95 %) × Flags-Vorliebe (0–2, 95 %) × targetgroupattractivity × (+25 % für target_groups)` → begrenzt 0–2.
- Die explizite Zielgruppe **ergänzt** (multipliziert) die Genre-Vorliebe, sie überschreibt sie nicht.
- Kennzeichnung (`target_groups`) = pauschaler Bonus und Anzeige; tatsächliche Attraktivität = Produkt aller Faktoren.

**A4.3 – Oberfläche und Weitergabe**
- **[N]** Keine Oberfläche zur Zielgruppenwahl.
- Weitergabe funktioniert: `TScript.targetGroup` und `targetGroupAttractivityMod` werden bei der Produktion ins Programm übernommen [V-CODE] `GenerateProgrammeData`, `FillProgrammeData`. Ein neues Drehbuch **kann** also eine Zielgruppe mitbringen.
- Optionale Zielgruppen in Vorlagen werden zufällig (je 25 %) aktiviert [V-CODE] `GetFinalTargetGroup`.

**A4.4 – Trends/Beliebtheit** [V-CODE] `game.popularity.genre.bmx`, `game.popularity.bmx`
- **Pro Genre** ein Beliebtheitswert (−50 … +100) mit langfristigem Wert, Trend und Übersättigung. **Nicht** pro Zielgruppe oder Sender.
- Aktualisierung: zufällig (alle 720 Spielminuten), nach jeder Ausstrahlung (gute Quote hebt den Trend, häufiges Senden senkt die Beliebtheit, ab 3 Sendungen sinkt auch der Langzeitwert).
- Anwendung: Faktor `1 + Beliebtheit/100` auf die Genre-Vorliebe beim Senden, Aktualitätserholung (0,75–1,25).
- **Trendvorschau:** problemlos möglich, weil der Wert jederzeit abfragbar ist. Ein **Anzeige-Hinweis** im Planer vergibt keinen doppelten Bonus [H].

**A4.5 – Beispiel SciFi-Serie für Jugendliche** [V-CODE]
- Mit `target_groups = Jugendliche`: bei jeder Ausstrahlung **+25 %** Attraktivität bei Jugendlichen. Zusammen mit der SciFi-Vorliebe der Jugendlichen gilt die Grenze von 2,0. Andere Gruppen bleiben unverändert.
- Mit `targetgroupattractivity teenagers="1,5"`: zusätzlich ×1,5 bei Jugendlichen.
- Wirkt **beim Senden**, nicht bei der Produktion. Qualität, Preis und Kosten ändern sich nicht.

**A4.6 – Machbarkeit:** Eine optionale Zielgruppenausrichtung ist **mit dem vorhandenen System** machbar (`targetGroup` setzen), ohne neue Kategorien und ohne Änderung der Quotenformel [V-CODE]. Balancing-Frage: ob die Ausrichtung etwas kosten oder anderen Gruppen etwas nehmen soll.

### A5 – Drehbuchwerte und Qualitätskette

**A5.1 – Felder** [V-CODE]

| UI (Deutsch) | intern | XML | Bereich | entsteht / ändert sich | gespeichert |
|---|---|---|---|---|---|
| Tempo | `speed` | `<speed>` | 0–1 (XML 0–100) | Vorlage → Drehbuch (zufällig, einmal) → Produktion → Programm | ja |
| Kritik | `review` | `<review>` | 0–1 | wie oben | ja |
| (nicht angezeigt) | `outcome` | `<outcome>` | 0–1 | wie oben; im Programm durch Bekanntheit verändert | ja |
| Potenzial | `potential` | `<potential>` | 0–1 | Vorlage → Drehbuch; **nicht** im Programm | ja (Drehbuch) |
| Sendeblöcke | `blocks` | `<blocks>` | ganzzahlig ≥ 1 | Vorlage → Drehbuch → Programm | ja |
| Preis | `price` | `<price>` | Spielgeld | Vorlage → Drehbuch (auf 100 gerundet) | ja |
| Studiogröße | `requiredStudioSize` | `<studio_size>` | 1–3 | Vorlage → Drehbuch | ja |
| Drehzeit (Datenblatt) | `productionTime` / Formel | `<production_time>` | Spielzeit | Vorlage oder berechnet | ja |
| Zielgruppen | `targetGroup`, `targetGroupAttractivityMod` | `target_groups`, `<targetgroupattractivity>` | s. A4 | Vorlage → Drehbuch → Programm | ja |
| Genres | `mainGenre`, `subGenres` | `<genres>` | IDs | Vorlage → Drehbuch → Programm | ja |

Im fertigen Programm: `review`, `speed`, `outcome` (0–1), daraus Rohqualität, Qualität, Aktualität (A5.4).

**A5.2 – Balken im Datenblatt** [V-CODE] `TScript.ShowSheet`
- **Tempo** = `speed`, **Kritik** = `review`, **Potenzial** = `potential`.
- **`outcome` hat keinen Balken** im Drehbuch-Datenblatt, fließt aber in die Rohqualität ein (mit dem höchsten Gewicht bei vielen Genres).
- **`potential` ist benutzt**, und zwar an vier Stellen: Potenzial-Faktor der Besetzung (A5.4), Abzug bei hochwertigen Drehbüchern (A5.4), Drehbuchagentur (verhindert „zu gute“ Drehbücher beim normalen Auffüllen, Grenze 0,3) und KI-Bewertung beim Drehbuchkauf.
- Unterschiede: `review/speed/outcome` = Grundwerte des Inhalts → Rohqualität (gewichtet je Genre) → Qualität (mit Alter/Wiederholungen) × Aktualität → Zuschauerberechnung (mit Zielgruppen, Zeit, Konkurrenz) → tatsächliche Quote. `potential` = wie viel eine erfahrene Besetzung **zusätzlich** herausholen kann.

**A5.3 – Von der Vorlage zum Drehbuch** [V-CODE] `BiasedRandRange` (game.util.mersenne)
- `value` = fester Wert. `min`/`max` = Bereich. `slope` = Neigung (XML 0–100, intern 0–1).
- Formel: `slope < 50`: `max − r^√(2·slope) × (max−min)`; sonst `min + r^√(2−2·slope) × (max−min)`, gerundet. `r` gleichverteilt.
- **Nicht linear.** Simulation für Bereich 20–50 (200.000 Ziehungen) [V-TEST, nur die Formel, nicht das Spiel]:

| slope | Mittel | 10 % | 90 % |
|---|---|---|---|
| 0 | 20,0 (immer min) | 20 | 20 |
| 25 | 32,4 | 22 | 44 |
| 40 | 34,2 | 23 | 46 |
| 50 | 35,0 (gleichverteilt) | 23 | 47 |
| 60 | 35,8 | 24 | 47 |
| 75 | 37,6 | 26 | 48 |
| 100 | 50,0 (immer max) | 50 | 50 |

- Grenzen: Werte werden auf 0–1 begrenzt (`_LimitValues`). Prozentwerte intern mit 0,1 % Genauigkeit.
- **Einmalig:** Die Werte werden beim Erzeugen gezogen und im Drehbuch gespeichert. Laden oder erneutes Öffnen würfelt **nicht** neu [V-CODE]. Ausnahme: `RandomizeBaseAttributes` existiert für wiederverwendete Drehbücher aus dem Pool [V-CODE].

**A5.4 – Rechenkette** [V-CODE] `TProduction.FixProductionMods`, `FixProgrammeDataValues`
1. `Grundqualität = (Tempo + Ergebnis + Kritik) / 3` des Drehbuchs.
2. `Produktionswert` aus A3.3 (etwa 0 bis 0,9); mit 5 % Glück ×1,20–1,35, mit 5 % Pech ×0,65–0,75 (Zufall „Glück“ ist eingeschaltet).
3. Abschwächung für schwache Drehbücher: `prodMod = Wert + (1−Grundqualität) × (1−Wert) / (1+Grundqualität)^4`. Schwache Drehbücher werden also kaum verschlechtert.
4. `Potenzial-Faktor = 1 + Erfahrung × Potenzial`, minus `max(0, Grundqualität − Potenzial/2)^1,5`, mindestens 0,9.
5. `Kritik_Programm = clamp(prodMod × Kritik × Potenzial-Faktor, 0, 1)`; Tempo und Ergebnis genauso.
6. `Ergebnis_Programm × Bekanntheits-Faktor` (nur Ergebnis), wieder auf 0–1 begrenzt.
7. Programm: `Rohqualität = Σ Wert × Genregewicht` → `Qualität = Alter-Bonus (bis ×1,5 neu) × Rohqualität × (0,10 + 0,90 × Aktualität²)` → Zuschauerberechnung.

- **Feste Grenzen:** alle Wertungen 0–1; Zielgruppen-Attraktivität 0–2; Potenzial-Faktor ≥ 0,9.
- **Während der Produktion** ändern sich die Werte nicht mehr. Berechnet wird einmal beim Fertigstellen; Glück/Pech einmal beim Drehbeginn.

**A5.5 – Was die Datenblattwerte sind:** **Ausgangswerte** vor der Produktion, keine garantierten Mindest- oder Höchstwerte. Sie können durch die Produktion sinken (Produktionswert < 1) oder steigen (Potenzial-Faktor > 1, Glück), begrenzt auf 100 % [V-CODE].

**A5.6 – Wunschwerte 0–100 %**
- Technisch direkt möglich: Tempo, Kritik, Potenzial sind einfache Felder [V-CODE].
- Inhaltlich [H]: **Ergebnis** fehlt in der Aufzählung, ist aber die wichtigste Stellgröße für die Rohqualität (Gewicht oft 0,5–0,6). Ohne Ergebnis ist das Drehbuch nur halb beschrieben.
- **Nicht direkt einstellbar** sollten sein [H]: Studiogröße, Sendezeit-Fenster, Flags wie LIVE (Formatentscheidung), Preis (Folge der Wahl).

**A5.7 – Wo die Abweichung (±15) hingehört**
- Am sinnvollsten **einmalig beim Erzeugen des Drehbuchs**, also dort, wo heute schon der Zufall wirkt (`TScript.CreateFromTemplate` bzw. eine eigene Erzeugungsfunktion) [H].
- Die vorhandene Zufallsfunktion (`BiasedRandRange`) kann für den Zufallsanteil genutzt werden [V-CODE].
- Grenzen: Ergebnis auf 0–1 begrenzen; das Ergebnis wird mit dem Drehbuch gespeichert (kein Neu-Würfeln beim Laden).
- **Nicht** in der Produktion: Dort wirken schon Glück/Pech (±25–35 %) und der Produktionswert. Eine zweite Zufallsstelle würde doppeln.

**A5.8 – Wunsch vs. Ergebnis:** Möglich, wenn der Wunschwert im Planer zwischengespeichert und erst beim Erzeugen in den endgültigen Wert umgerechnet wird [H]. Anzeigevorschlag: Wunschwert, erwarteter Bereich (Wunsch ± Abweichung) und nach dem Erzeugen das tatsächliche Drehbuch. Im vorhandenen Datenblatt gibt es nur einfache Balken (eine Füllung) [V-CODE] `RenderBar`. Für einen Bereich bräuchte es eine kleine Erweiterung.

**A5.9 – Beispiel Tempo 80, Kritik 75, Potenzial 90**
- Es fehlt eine Pflichtangabe: **Ergebnis**. Ohne sie ist keine Endrechnung möglich [O].
- Weitere fehlende Eingaben für ein reproduzierbares Ergebnis: Genre (für Gewichte), Eignung der Besetzung, Firmenqualität, Schwerpunkt-Verteilung, Glück/Pech.
- Mit den Formeln aus A5.4 lässt sich nur der **Potenzial-Abzug** zeigen. Bei angenommenem Ergebnis 70: Grundqualität 0,75 → Abzug `max(0; 0,75 − 0,45)^1,5 = 0,16`.
  - **Schwache Besetzung** (Erfahrung ≈ 0,2): Faktor `1 + 0,2 × 0,9 − 0,16 = 1,02`.
  - **Starke Besetzung** (Erfahrung ≈ 0,8): `1 + 0,8 × 0,9 − 0,16 = 1,56`.
  - Endwerte werden bewusst **nicht** genannt, weil der Produktionswert ohne konkrete Besetzung und Firma nicht festliegt. Vorschlag für die nächste Runde: Fabian/ChatGPT legen zwei Beispielfälle mit allen Eingaben fest, dann rechne ich sie vollständig durch und prüfe sie im Spiel.

### A6 – Preise, Aufwand, Zeiten

**A6.1 – Drehbuchpreis** [V-CODE]
- Einzeldrehbuch: Zufallspreis aus der Vorlage `BiasedRandRange(min, max, slope)`, auf 100 abgerundet. **Keine** Abhängigkeit von Qualität, Länge, Rollen oder Format.
- Serie: **Summe der Episodenpreise × 0,75**.
- Keine weiteren Rabatte gefunden [N].

**A6.2 – Produktionskosten und Drehzeit** [V-CODE]
- **Gagen:** je Person `Grundgage + dynamischer Anteil × Erfahrungsfaktor × Sympathie × Preisfaktor` mit einer Erfahrungskurve, dann × Blockfaktor (`0,25 + 0,75 × Blöcke`), „schön“ gerundet. Grundgagen: Darsteller 11.000, Nebendarsteller 6.500, Moderator 3.500, Regisseur 13.500, Drehbuchautor 5.000, Musiker 9.000, Reporter 4.000, Gast 3.500.
- **Produktionsfirma:** `(1 − 0,5 × Sympathie) × Preisfaktor × (20.000 + 10.000 × (1 + 100 × Erfahrung%)) × (0,3 + 0,7 × Blöcke)`.
- **Schwerpunkte:** je Kategorie verdoppelt sich der Preis pro Punkt (Grundpreis 750–1.200 je nach Blöcken).
- **Gesamt = Gagen + Firma + Schwerpunkte**; 10 % Anzahlung.
- **Zwei verschiedene Drehzeiten:**
  - **Datenblatt des Drehbuchs** (z. B. 7,5 h): `9 h × Zeitfaktor` (LIVE ×0,9, Trash ×0,8, B-Movie ×0,9, nicht fiktional ×0,9, Schwierigkeit) → bei „Was ist Sache“ (live, nicht fiktional) 9 × 0,81 = 7,3 h [V-CODE]; die Rundung auf 7,5 in der Anzeige ist [H].
  - **Tatsächliche Drehzeit im Studio** (`GetBaseProductionTime`): Grundzeit nach Blöcken (×0,6/1/1,25/1,4) **plus** Zeit je Schwerpunktpunkt, verkürzt durch Tempo- und Team-Punkte, × derselbe Zeitfaktor, Serien ×0,75.
  - Das Datenblatt zeigt also **nicht** die spätere echte Drehzeit.

**A6.3 – Schreibdauer:** **[N]** Drehbücher werden sofort erzeugt bzw. gekauft. Wiederverwendbar wären [H]: die **Vorproduktions-Phase** der Produktion (zeitgesteuerter Schritt mit Endzeit, `TVTProductionStep.PREPRODUCTION`) oder ein einfacher Zeitstempel „fertig um“ im Drehbuch, den die Agentur bei jedem Update prüft.

**A6.4 – Kalender 24 statt 12 Tage** [V-CODE, H]
- **Spielstunden** (Drehzeit, Schreibzeit): unverändert. Ein Tag bleibt ein Tag.
- **Spieltage:** Die Agentur füllt täglich auf. Pro Spieljahr gibt es also doppelt so viele Auffüllungen.
- **Kalenderjahre:** Vorlagen mit Jahres-Verfügbarkeit (`availableYearRangeFrom/To`, `${currentyear}`) sind über doppelt so viele Spieltage verfügbar. Live-Termine (`liveDateCode`) rechnen mit Jahr/Tag und müssen bei 24 Tagen geprüft werden [O].
- Keine automatische Anpassung vorgesehen. Messung nötig.

**A6.5 – Typische Preise** [V-DATA] (Vorlagen der obersten Ebene, n = 313, Näherung)

| Format | n | Preis-Untergrenze (Median) | Preis-Obergrenze (Median) |
|---|---|---|---|
| Film | 157 | 150.000 | 300.000 |
| Serie | 97 | 100.000 | 200.000 |
| Show | 43 | 10.000 | 18.000 |
| Reportage | 13 | 15.000 | 30.000 |

Produktion (Beispiel aus A2.6): Firma 51.000 + Schwerpunkte 20.000 + Gagen (z. B. Regisseur + 2 Darsteller ohne Erfahrung grob 40.000–80.000 × 1,75) für einen 2-Block-Film → **Produktion kostet ähnlich viel wie oder mehr als das Drehbuch** [H; genaue Gagen hängen von den Personenwerten ab].

**A6.6 – Was perfekte Produktionen heute verhindert** [V-CODE]
- Besetzung muss passen (Eignung braucht Erfahrung, sonst ×0,25-Gefahr).
- Firmenqualität wächst langsam (100 perfekte Produktionen bis 100 %).
- Schwerpunkt-Kosten verdoppeln sich je Punkt.
- Potenzial-Abzug bei hochwertigen Drehbüchern (braucht erfahrene Besetzung).
- 5 % Pech-Wahrscheinlichkeit.
- **Aber:** Drehbuchwerte selbst sind heute nicht wählbar. Mit 100 %-Wunschwerten fiele die wichtigste Begrenzung (Zufall der Agentur) weg. Eine zusätzliche Kostenkurve gehört dann an den **Drehbuchpreis** (nicht an die Produktion, die schon eigene Kosten hat) [H].

**A6.7 – Eigener Komplexitätswert?** Nicht erforderlich [H]. Vorhanden sind schon: Blöcke (Kosten, Zeit, Gagen), Rollenzahl (Komplexität, Gagen), Episoden (Preis Summe × 0,75). Für den Drehbuchpreis genügt eine Formel aus Wunschqualität, Blöcken, Episoden und Rollen.

**A6.8 – Überarbeitung nachträglich?** [V-CODE, H]
- Sicher **vor** dem ersten Produktionskonzept: Das Drehbuch ist dann nur im Besitz und nicht verknüpft.
- **Riskant ab** Konzept/Besetzung: Konzepte verweisen auf das Drehbuch und die Rollen (Index-gebunden: `cast[i]` ↔ `script.jobs[i]`). Eine Änderung der Rollenliste würde die Besetzung verschieben → Fehler bzw. Absturzgefahr (vgl. BUG-002).
- Nicht ändern: ID/GUID, Besitzer, bereits produzierte Episoden.

---

## 4. Priorität B – Integration, Bedienung, Sicherheit

### B1 – Datenmodell

**B1.1 – Klassen und Ablauf** [V-CODE]

`TScriptTemplate` (Vorlage, `game.production.scripttemplate.bmx`) → `TScriptCollection.GenerateRandom` / `TScript.CreateFromTemplate` (`game.production.script.bmx`) → Drehbuchagentur `RoomHandler_ScriptAgency` (Angebot, Kauf `SellScriptToPlayer`, Rückkauf `BuyScriptFromPlayer`) → Spielerbestand `TPlayerProgrammeCollection` (Koffer/Drehbücher) → Studio `RoomHandler_Studio` (Drehbuch ablegen, Konzepte) → `TProductionConcept` (`game.production.productionconcept.bmx`, Besetzung, Firma, Schwerpunkte) → Supermarkt `TScreenHandler_SupermarketProduction` (Planung) → `TProduction` (`game.production.bmx`, Drehen, Fertigstellen) → `TProgrammeLicence` + `TProgrammeData` (fertiges Programm im Archiv/Planer).

**B1.2 – Eigenes Drehbuch in den Bestand**
- Ja, technisch der gleiche Weg wie ein gekauftes Drehbuch: `TScript` erzeugen, `GetScriptCollection().Add(script)`, Besitzer setzen (`SetScriptOwner`), dem Spielerbestand hinzufügen [V-CODE].
- Pflichtdaten: Titel (lokalisiert), Beschreibung, `scriptProductType`, `scriptLicenceType`, `mainGenre`, Werte, `blocks`, `jobs` (mindestens eine), `requiredStudioSize`, `price`, Produktionslimit; GUID/ID erzeugt das System.
- Zustand: Besitzer > 0, Flag „handelbar“ nach Wunsch.

**B1.3 – Temporäre Vorlage oder direktes Objekt?** [H]
- **Direktes Erzeugen** eines `TScript` ist sauberer: keine Änderung an globalen Vorlagen, kein Risiko, dass die Agentur sie anderen Sendern anbietet.
- Vorhandene Hilfen wiederverwendbar: `BiasedRandRange`, `GetFinalJobs`-Logik (Rollen erzeugen), Titelschutz (`AddTitleProtection`), Rollen-Erzeugung (`CreateRandomRole`).
- Eine temporäre Vorlage würde `usedForScripts`-Zähler und Verfügbarkeitslogik berühren und wäre fehleranfälliger.

**B1.4 – Serien** [V-CODE]
- Serien-Drehbuch = Kopf + `subScripts` (Episoden). Episoden aus Kind-Vorlagen; Anzahl über `episodes` (min/max) oder je Kind.
- **Geerbt:** Genres (vom Kopf), Flags (an Episoden weitergegeben), Effekte, Programmdaten-Modifikatoren.
- **Pro Folge:** Werte (Tempo, Kritik, Ergebnis, Potenzial), Titel/Beschreibung, Blöcke, Preis, Rollen (Index-Überschreibung möglich).
- Kopfwerte = **Mittelwert** der Episoden; Preis = Summe × 0,75.
- Relevant nach BUG-002b: Je Serie/Drehbuch gibt es begrenzte Konzept-Plätze im Studio. Ein Konzept darf nur erzeugt werden, wenn ein Platz frei ist (unsere Korrektur). Bei BUG-002a: Episoden vor dem Serienkopf entfernen. Lange Serien (viele Folgen) testen.

**B1.5 – Formate** [V-CODE, V-DATA]

| Format | product | licence_type | typische Flags | Besonderheit |
|---|---|---|---|---|
| Film | 1 | 1 | – | fiktional |
| Serie | 2 | 3 (Kopf) / 2 (Folge) | – | fiktional, Episoden |
| Show (aufgezeichnet) | 3 | 1 oder 3 | – | nicht fiktional (Zeit ×0,9) |
| Live-Show | 3 | 1 | LIVE (1) | Live-Termin, nach Ausstrahlung LIVEONTAPE; Zeit ×0,9 |
| Reportage | 4 | 1 oder 3 | – | nicht fiktional |
| Event | 6 | 1/3 | oft LIVE | |
| Flags | | | CULTURE 4, CULT 8, TRASH 16, BMOVIE 32, XRATED 64, PAID 128, SCRIPTED 512 … | wirken auf Zielgruppen, Zeit, Preis |

Ausstrahlungslimits: `production_broadcast_limit` (z. B. 2× bei „Was ist Sache“), Lizenz-/Sendeflags (`production_licence_flags`, `production_broadcast_flags`). XRATED wird automatisch entfernt, wenn ein Sendezeitfenster am Tag liegt (`CanBeXRated`).

**B1.6 – Automatisch gesetzt** [V-CODE] `GenerateProgrammeData`, `Finalize`
- Automatisch: Land (Sendegebiet), Vertriebsweg TV, Erscheinungszeit (beim Fertigstellen bzw. Live-Termin), Flag CUSTOMPRODUCTION, Besitzer, Aktualität (Startwert), Lizenzpreis.
- Vom Drehbuch zu liefern: Titel/Beschreibung, Genres, Flags, Zielgruppe(n), Blöcke, Rollen, Ausstrahlungslimit, Sendezeitfenster, Werte.

**B1.7 – Texte** [V-CODE]
- Vorlagen: lokalisierte Titel/Beschreibungen (de/en/pl …), Variablen `${…}`, Funktionen (`${.self:"role":1:"firstname"}`).
- Spieler-Eingabe gibt es schon (`TGUIProductionEditTextsModalWindow`): Titel max. 128, Beschreibung max. 512 Zeichen.
- Eigene Texte werden als **ein** Text gespeichert (`New TLocalizedString.Set(text)`). Beim Sprachwechsel bleibt der eingegebene Text stehen [H, aus Code abgeleitet; Test: Sprache wechseln].
- Validierung: nur Längenbegrenzung gefunden [N weitere]. Doppelte Titel: Titelschutz existiert für erzeugte Titel (`IsTitleProtected`).

### B2 – Raum und Oberfläche

**B2.1 – Drehbuchagentur** [V-CODE] `game.roomhandler.scriptagency.bmx`
- Raum-Handler `RoomHandler_ScriptAgency`. Registrierte Bereiche: zwei Regal-Listen (4 + 1 Drehbuch), Koffer-Liste, **Autoren-Fläche `VendorArea`**.
- Der **Autor** ist ein eigenes animiertes Objekt `entity_scriptagency_vendor` mit eigener Fläche. Diese ist heute **nicht klickbar** (`GUI_OBJECT_CLICKABLE = False`), sondern nimmt nur abgelegte Drehbücher an (Zurückverkaufen).
- **Klickbar machen ist möglich**; die Animation läuft davon unabhängig weiter (`VendorEntity.Update()`). Achtung: Klick und Ablegen müssen sich unterscheiden lassen (Klick ohne Drehbuch an der Maus = Planer öffnen) [H].

**B2.2 – Fenster/Dialoge:** Ja. Vorbild: `TGUIProductionModalWindow` / `TGUISelectCastWindow` / `TGUIProductionEditTextsModalWindow` im Supermarkt (modale Fenster mit Eingabefeldern, Listen, Knöpfen). Weitere Referenz: Supermarkt-Planung (Dropdown Produktionsfirma, Schwerpunkt-Regler, Besetzungsliste, Datenblatt-Tooltip) [V-CODE].

**B2.3 – Fläche** [V-CODE, teils O]
- Das Spiel arbeitet mit einer **logischen Auflösung von 800 × 600**; Räume belegen den oberen Teil, unten liegt die Bedienleiste (Fernseher, Werte, Sofa).
- Beispiel vorhandener Fenster: Texte bearbeiten 300 × 220 bei (250, 60); Besetzungsliste 200 × 200; Schwerpunkt-Regler 150 × 22.
- Genaue Innenabstände der Fensterrahmen stehen im Grafikbogen (`config/gui.xml`, 9-Teile-Rahmen). Eine Liste aller Abstände ist noch nicht erstellt [O].

**B2.4 – Schriften** [V-CODE] `config/fonts.xml`
- **Noto Sans** (Regular, Bold, Italic, BoldItalic, Light, SemiBold) plus Noto Sans Symbols 1/2. (Source Sans Pro wird nicht verwendet.)
- Größen: `default` 11 px (Standard, auch fett/kursiv), `defaultSmall` 10 px, `defaultThin` 13 px (Light/SemiBold), `headerFont` 20 px. Zeilenhöhe ×1,1.
- Datenblätter verwenden u. a. 9-px-Varianten (z. B. Planer-Hinweise). Farben stehen im jeweiligen Skin (`TDatasheetSkin`) [O: vollständige Farbliste].

**B2.5 – Wertvorgabe-Bausteine** [V-CODE]
- **`TGUISlider`** mit Stufen: genau das Element der Produktionsschwerpunkte. Passt optisch und technisch ohne neue Grafik.
- Dazu vorhanden: Dropdown, Eingabefeld, Knöpfe (+/−), Datenblatt-Balken (`RenderBar`).
- Wunsch, Bereich und Ergebnis in **einem** Element: Mit dem vorhandenen Balken geht nur eine Füllung. Eine kleine Erweiterung (zweite Füllung/Markierung) wäre Code, keine neue Grafik [H].

**B2.6 – Große Listen:** Scrollbare Listen (`TGUISelectList`, `TGUISlotList`), seitenweise Listen mit Blätter-Knöpfen (Programmliste im Planer), Tabs (`TGUITabGroup`) und modale Fenster sind vorhanden [V-CODE]. Praktikabel: ein modales Fenster mit 2–3 Tabs oder Schritten (Format/Genre → Werte → Rollen/Texte) [H].

**B2.7 – Neue Grafiken:** Nach heutigem Stand **keine zwingend nötig** [H]. Rahmen, Regler, Listen, Datenblätter existieren. Optional: kleine Symbole (z. B. Format-Icons). Maße/Pfade liefere ich, sobald das Layout feststeht.

### B3 – Spielstände, KI, Stabilität

**B3.1 – Speichern** [V-CODE]
- Drehbücher, Vorlagen-Zähler, Besitz, Konzepte und Produktionen werden über die allgemeine Objekt-Serialisierung (TPersist) gespeichert. Felder ohne `{nosave}` werden automatisch gespeichert.
- Ein selbst erstelltes `TScript` braucht **keine** Erweiterung. Neue Felder (z. B. „Wunschwert“) würden ebenfalls automatisch gespeichert.
- Alte Spielstände: Fehlende neue Felder bekommen beim Laden ihren Standardwert [H, übliches TPersist-Verhalten; Test nötig].

**B3.2 – Doppelte Kosten/Objekte vermeiden** [H]
- Drehbuchwerte werden einmal erzeugt und gespeichert → kein Neu-Würfeln.
- Für den Planer gilt: Kosten erst beim **endgültigen Erzeugen** buchen, im selben Schritt Drehbuch erzeugen und dem Bestand hinzufügen. Speichern ist während des Spielzugs möglich, aber KI-Threads sind beim Speichern angehalten (unsere Korrektur BUG-001b/c).
- Mit Schreibdauer: Zustand „in Arbeit“ (Fertig-Zeitpunkt) im Drehbuch oder einer kleinen Auftragsliste speichern; Kosten beim Auftrag buchen; Fertigstellung prüft „schon fertig?“.

**B3.3 – KI** [V-CODE] `res/ai/DefaultAIPlayer/TaskScripts.lua`
- Die KI kauft Drehbücher in der Agentur (bewertet u. a. **Potenzial** und Preis, prüft Studiogröße), legt sie ins Studio und produziert über dieselbe Kette.
- Der Planer kann **zunächst nur für den Spieler** gelten. Die KI nutzt weiter die Agentur.
- Fairness [H]: Ein Spieler mit wählbaren Werten ist deutlich stärker. Gegengewichte: Preis/Schreibdauer, oder später eine einfache KI-Regel („KI erzeugt gelegentlich ein Drehbuch mit Durchschnittswerten ihres Lieblingsgenres“).

**B3.4 – Grenzen gegen bekannte Abstürze** [V-CODE, H]
- Nur definierte Genres (A1.2), höchstens 3 Nebengenres, keine doppelten.
- Mindestens eine Rolle; nur Job-IDs 1–128; Geschlecht 0/1/2.
- Blöcke 1 bis höchstens 6 (Vorschlag; Planer-Darstellung > 6 ungetestet).
- Episoden: Obergrenze (Daten max. 31–64; Vorschlag ≤ 26); BUG-002a-Reihenfolge beachten.
- Konzept nur mit freiem Studioplatz (BUG-002b-Korrektur ist im Fork).
- Studiogröße passend zu vorhandenen Studios.
- Titel nicht leer, Länge begrenzen.
- Rollen-Liste nach dem ersten Konzept nicht mehr ändern (A6.8).

**B3.5 – Tests**
- Vorhanden: unser **Stresstest** (`-stresstest`, Linux/Windows, viele Spieltage, KI produziert laufend, Speichern/Laden-Zyklen) und Debug-Build-Läufe; Lua-`UnitTests.lua` der KI.
- Minimal nötige neue Tests: Drehbuch erzeugen → produzieren → senden, für Film/Serie/Live; lange Serie (z. B. 26 Folgen); 1 Rolle / viele Rollen; Werte 0 % und 100 %; Besetzung austauschen; Speichern/Laden in jedem Schritt (Planer offen, Konzept, Dreh, fertig); Abbruch der Produktion; alter Spielstand.

**B3.6 – Hybridlösung: Machbarkeit** [H]

| Funktion | Aufwand | Risiko |
|---|---|---|
| Autor anklickbar → Fenster öffnen | einfach | gering |
| Format/Genre/Blöcke wählen (Dropdowns/Regler) | einfach | gering (mit Grenzen) |
| Werte als Wunsch + einmaliger Zufall | mittel | gering |
| Drehbuch erzeugen und in Bestand legen | mittel | gering–mittel |
| Rollen aus Format-Vorlagen + optionale Rollen | mittel | mittel (Index-Bindung) |
| Eigene Texte | einfach (vorhanden) | gering |
| Zielgruppen-Ausrichtung | einfach | gering (Balancing offen) |
| Serien mit Episoden-Planung | aufwendig | mittel (BUG-002-Umfeld) |
| Live-Formate mit Termin | mittel–aufwendig | mittel (Live-Logik, Kalender 24) |
| Schreibdauer/Auftrag | mittel | mittel (Speichern/Laden) |
| Genre-Laufzeit-Regel | einfach (Konfiguration) | gering |
| Genre-Harmonie aus vorhandenen Daten | mittel | gering |
| KI-Nutzung | mittel | mittel |

Unbekannte Risiken: Planer-Darstellung sehr langer Sendungen, Live-Termine im 24-Tage-Kalender, Verhalten bei 0 Rollen, Sprachwechsel mit eigenen Texten.

---

## 5. Empfehlung: Wiederverwenden, neu bauen

**Wiederverwenden:** `TScript` + gesamte Produktionskette; Genre-Definitionen und Mischgewichtung; `BiasedRandRange`; Rollen-/Figuren-Erzeugung; Titel-Eingabefenster; `TGUISlider`, Dropdown, modale Fenster, Datenblatt; Zielgruppen-Felder; Serialisierung.

**Neu nötig:** Planer-Fenster (aus vorhandenen Bausteinen); Erzeugungsfunktion „Drehbuch aus Spielerwahl“; Preisformel für Spieler-Drehbücher; ggf. Laufzeit-Konfiguration je Genre; ggf. Schreibauftrag; Prüfregeln (B3.4).

**Vorher zu klären/korrigieren:** OBS-006 (Genre-Passung des Drehbuchs rechnet falsch), OBS-004 (men/women-Zielgruppen), OBS-007 (Absturzrisiko bei undefinierten Genres), OBS-008 (Qualitätsverlauf abgeschaltet – wichtig, falls Laufzeit eine Rolle spielen soll).

---

## 6. Offene Entscheidungen für Fabian und ChatGPT

1. **Ergebnis (`outcome`)** als vierte Stellgröße aufnehmen? Sie ist die wichtigste für die Qualität, wird heute aber nicht angezeigt.
2. Soll **Potenzial** wählbar sein oder sich aus der Wahl ergeben (es entscheidet, wie viel eine gute Besetzung herausholt)?
3. **Wo kostet Qualität?** Beim Drehbuchpreis, bei der Schreibdauer oder bei beidem?
4. **Laufzeit:** Genre-Bereich wirklich nötig? Die Daten zeigen fast überall 2 Blöcke. Wenn ja, welcher Wert bekommt den Abzug (Vorschlag aus dem System: Tempo)?
5. **Rollen:** Grundbesetzung je Format aus Vorlagen + frei ergänzbar? Mit Obergrenze?
6. **Genre-Mischung:** neutral lassen (wie heute) oder Harmonie aus vorhandenen Zielgruppen-Daten ableiten?
7. **Zielgruppenwahl:** kostenlos, mit Preis oder mit Nachteil für andere Gruppen?
8. **Serien und Live** gleich in Stufe 1 oder später?
9. **KI:** Planer nur für den Spieler (Stufe 1) und später einfache KI-Regel?
10. Sollen die gefundenen **Fehler im Original** (Abschnitt 9) vorher korrigiert werden? Das ist Fabians Entscheidung, weil sie das Balancing berühren.

---

## 7. Status aller Fragen

| ID | Status |
|---|---|
| A1.1–A1.6 | beantwortet (A1.6 nur Datenlage, kein Entwurf) |
| A2.1 | beantwortet; Planer > 6 Blöcke über Mitternacht offen [O] |
| A2.2–A2.6 | beantwortet |
| A3.1–A3.6 | beantwortet; Konzept mit 0 Rollen offen [O] |
| A4.1–A4.6 | beantwortet |
| A5.1–A5.8 | beantwortet |
| A5.9 | teilweise – Eingaben fehlen (Ergebnis, Besetzung, Firma) [O] |
| A6.1–A6.8 | beantwortet; A6.4 Live-Termine im 24-Tage-Kalender offen [O] |
| B1.1–B1.7 | beantwortet; Sprachwechsel mit eigenen Texten ungetestet [H] |
| B2.1, B2.2, B2.4–B2.7 | beantwortet |
| B2.3 | teilweise – Rahmen-Innenabstände nicht aufgelistet [O] |
| B3.1–B3.6 | beantwortet; Altspielstand-Verhalten neuer Felder ungetestet [H] |

---

## 8. Mögliche nicht-destruktive Tests für die nächste Runde

- 6-Block-Programm um 22 Uhr einplanen (A2.1).
- Zwei vollständige Beispielproduktionen (schwach/stark) mit Protokoll der Zwischenwerte im Debug-Build (A5.9).
- Sprache wechseln nach eigenem Titel (B1.7).
- Spielstand mit neuem Testfeld laden (B3.1).

---

## 9. Nebenbefunde (Fehler im Original, in BUG_TRACKER.md eingetragen)

| Nr. | Befund | Wirkung |
|---|---|---|
| OBS-004 | `targetgroupattractivity` mit `men=`/`women=` wird nicht gelesen (2.393 von 5.019 Einträgen) | Geschlechter-Feinwerte vieler Programme/Drehbücher wirken nicht; Balancing |
| OBS-005 | Genre-Mischung mit 4 Genres: das 4. Genre wird mit den Werten des 3. gerechnet (`attr(all[2],0.08)`) | in heutigen Daten ohne Wirkung (max. 2 Nebengenres) |
| OBS-006 | `CalculateGenreCriteriaFit`: Normierung nutzt den schon geänderten Kritik-Wert → Tempo-Anteil falsch | „Genre-Passung des Drehbuchs“ (bis 25 % des Produktionswerts) wird verzerrt |
| OBS-007 | Mischgenre mit nicht definiertem Genre (z. B. 401) → Zugriff auf leeres Objekt | Absturzgefahr, wenn ein Planer solche Genres erlaubt |
| OBS-008 | Qualitätsverlauf über die Blöcke (`GetQualityOverTimeEffectMod`) wird berechnet, die Anwendung in `TAudienceAttraction.Recalculate` ist auskommentiert | gute/schlechte Programme gewinnen/verlieren über lange Laufzeit nichts |
| OBS-002 | (bekannt) Punkte-Bonus der Schwerpunkte praktisch 0 | siehe Projektakte |

---

## Anhang A – Genre-Gewichte (aus `config/programmedatamods.xml`)

Spalten: ID | Name | Ergebnis | Kritik | Tempo | Erholung | Abnutzung | gute Nachfolger | schlechte Nachfolger | Schwerpunkt-Prioritäten

```
0|various|0.1|0.3|0.6|1.0|1.0 | good:  | bad: monumental | fp: 
1|adventure|0.45|0.25|0.3|1.0|1.0 | good: 2,10 | bad: 7,11,15 | fp: coulisse=1.2,outfit_and_mask=1.1,stunts=1.2
2|action|0.5|0.2|0.3|1.0|1.05 | good: 1,4,17 | bad: 6,7 | fp: vfx_and_sfx=1.2,stunts=1.3
3|animation|0.5|0.3|0.2|1.1|1.0 | good: 5,9 | bad: 17,12,8,13 | fp: coulisse=0.5,outfit_and_mask=0.5,vfx_and_sfx=1.4,stunts=0.5
4|crime|0.3|0.4|0.3|1.0|1.05 | good: 2,17 | bad: 3,6 | fp: coulisse=1.2,vfx_and_sfx=1.1
5|comedy|0.5|0.2|0.3|1.15|0.9 | good: 0,9,10,15 | bad: 6,7,8,12 | fp: outfit_and_mask=1.2
6|documentary|0.2|0.5|0.3|1.1|0.85 | good: 0,7,11,200,201,202,203 | bad: 1,2,3,4,5,8,9,10,12,14,15,17 | fp: coulisse=1.2,vfx_and_sfx=1.1
7|drama|0.5|0.3|0.2|1.05|0.95 | good: 4, 6,13 | bad: 1,2,5,10,12,16 | fp: coulisse=1.2,outfit_and_mask=1.2
8|erotic|0.2|0.2|0.6|0.9|0.9 | good:  | bad: 3,5,6,7,9,11,200,201,202,203 | fp: coulisse=1.2,outfit_and_mask=0.9,stunts=0.5,vfx_and_sfx=0.5
9|family|0.40|0.3|0.3|1.15|0.85 | good: 1,3,5 | bad: 2,4,8,12,17 | fp: coulisse=1.2
10|fantasy|0.6|0.2|0.2|1.1|1.05 | good: 2,14,16 | bad: 6,7,8 | fp: coulisse=1.3,outfit_and_mask=1.3,vfx_and_sfx=1.1
11|history|0.5|0.3|0.2|1.0|1.0 | good: 6,7,13,201 | bad: 3,8 | fp: coulisse=1.3,outfit_and_mask=1.3,stunts=0.5,vfx_and_sfx=0.9
12|horror|0.4|0.2|0.4|1.0|1.0 | good: 2,10,16,17 | bad: 3,5,6,7,8,9,200,201,202,203 | fp: coulisse=1.3,outfit_and_mask=1.3,vfx_and_sfx=1.2
13|monumental|0.4|0.4|0.2|0.95|1.1 | good: 6,10,11,18 | bad: 1,2,3,5,8,12 | fp: coulisse=1.3,outfit_and_mask=1.3
14|mystery|0.6|0.2|0.2|0.95|1.05 | good: 4,11,17 | bad: 3,8 | fp: coulisse=1.2,outfit_and_mask=0.9,vfx_and_sfx=1.2
15|romance|0.5|0.3|0.2|1.1|1.0 | good: 5,9,202,203 | bad: 3,11 | fp: coulisse=1.2,outfit_and_mask=1.2,stunts=0.5,vfx_and_sfx=0.7
16|scifi|0.6|0.2|0.2|0.95|1.1 | good: 1,2,10,14,17 | bad: 8,15 | fp: coulisse=1.4,vfx_and_sfx=1.3
17|thriller|0.3|0.4|0.3|1.0|1.05 | good: 2,4,14 | bad: 5,8,201 | fp: coulisse=1.2,vfx_and_sfx=1.3,stunts=0.8
18|western|0.4|0.3|0.3|0.95|1.1 | good: 2,13 | bad: 8 | fp: coulisse=1.2,outfit_and_mask=1.2,stunts=1.3
100|show|0|0.5|0.5|0.9|1.1 | good: 5,9,11 | bad: 8,12 | fp: stunts=0.5
101|show_politics|0.2|0.6|0.2|0.9|1.1 | good: 4,6,17 | bad: 15 | fp: stunts=0.5,vfx_and_sfx=0.5
102|show_music|0.3|0.2|0.5|0.9|1.1 | good: 5,9,100,102 | bad: 6,101,201 | fp: stunts=0.5,vfx_and_sfx=1.4
103|show_talk|0.2|0.30|0.50|0.9|1.1 | good: 5,9 | bad: 12,13 | fp: stunts=0.5,vfx_and_sfx=0.5
104|show_game|0.3|0.2|0.5|0.9|1.1 | good: 5,9,100,102 | bad: 6,101,201 | fp: stunts=0.5,vfx_and_sfx=1.3
200|event|0|0.5|0.5|0.9|1.15 | good: 5,9,11 | bad: 8,12 | fp: stunts=0.5
201|event_politics|0.15|0.65|0.2|0.9|1.15 | good: 4,6,17 | bad: 15 | fp: stunts=0.5,vfx_and_sfx=0.5
202|event_music|0.15|0.35|0.5|0.9|1.15 | good: 5,9 | bad: 12,13 | fp: stunts=0.5,vfx_and_sfx=1.3
203|event_sport|0.15|0.3|0.55|0.9|1.15 | good: 0,1,2 | bad:  | fp: stunts=0.5,vfx_and_sfx=1.3
204|event_showbiz|0.2|0.3|0.5|0.9|1.15 | good: 5,6,9 | bad: 8,12 | fp: stunts=0.5,vfx_and_sfx=1.3
300|feature|0.1|0.4|0.5|0.95|1.05 | good: feature_yellowpress,history,documentary | bad:  | fp: stunts=0.5,vfx_and_sfx=0.9
301|feature_yellowpress|0.1|0.4|0.5|0.95|1.05 | good: feature_yellowpress,romance,drama | bad: action,scifi,thriller | fp: stunts=0.5
400|infomercial|0.1|0.3|0.6|1.0|1.0 | good:  | bad:  | fp:
```

## Anhang B – Blockverteilung (vollständig)

```
Programme gesamt: 5825
product/licence_type: [(('1', '1'), 5040), (('2', '2'), 22), (('2', '3'), 503), (('3', '1'), 69), (('3', '3'), 3), (('4', '1'), 53), (('4', '2'), 3), (('4', '3'), 7), (('6', '1'), 93), (('7', '1'), 3), (('7', '2'), 5), (('7', '3'), 24)]
Nebengenres-Anzahl: [(0, 278), (1, 813), (2, 4734)]
Blocks min/max: 1 12 Verteilung: [(1, 638), (2, 4446), (3, 666), (4, 47), (5, 6), (6, 3), (12, 1)]

## Filme (product 1, Einzellizenz, nicht live)
| Genre | n | Median | typisch (10–90 %) | min–max | Verteilung |
| Sonstiges (0) | 6 | 2 | 1–2 | 1–6 | 1:1, 2:4, 6:1 |
| Abenteuer (1) | 165 | 2 | 2–3 | 1–3 | 1:1, 2:140, 3:24 |
| Action (2) | 436 | 2 | 2–3 | 1–3 | 1:1, 2:386, 3:49 |
| Trickfilm (3) | 385 | 2 | 1–2 | 1–5 | 1:44, 2:336, 3:4, 5:1 |
| Krimi (4) | 138 | 2 | 2–2 | 1–4 | 1:2, 2:126, 3:9, 4:1 |
| Komödie (5) | 889 | 2 | 2–2 | 1–4 | 1:16, 2:849, 3:23, 4:1 |
| Dokumentation (6) | 71 | 2 | 1–2 | 1–4 | 1:19, 2:49, 3:2, 4:1 |
| Drama (7) | 539 | 2 | 2–3 | 1–4 | 1:7, 2:423, 3:106, 4:3 |
| Erotik (8) | 202 | 2 | 2–2 | 1–4 | 1:5, 2:188, 3:8, 4:1 |
| Familie (9) | 221 | 2 | 2–2 | 1–3 | 1:1, 2:213, 3:7 |
| Fantasy (10) | 133 | 2 | 2–3 | 1–5 | 1:1, 2:111, 3:17, 4:3, 5:1 |
| Historisch (11) | 8 | 2 | 2–3 | 2–4 | 2:6, 3:1, 4:1 |
| Horror (12) | 475 | 2 | 2–2 | 1–3 | 1:10, 2:454, 3:11 |
| Monumental (13) | 82 | 3 | 3–4 | 2–12 | 2:2, 3:52, 4:24, 5:3, 12:1 |
| Mystery (14) | 9 | 2 | 2–3 | 2–3 | 2:7, 3:2 |
| Liebesfilm (15) | 278 | 2 | 2–2 | 2–4 | 2:251, 3:26, 4:1 |
| SciFi (16) | 392 | 2 | 2–3 | 1–3 | 1:6, 2:298, 3:88 |
| Thriller (17) | 499 | 2 | 2–3 | 2–4 | 2:406, 3:89, 4:4 |
| Western (18) | 102 | 2 | 2–3 | 2–4 | 2:85, 3:14, 4:3 |
| Musikshow (102) | 1 | 1 | 1–1 | 1–1 | 1:1 |
| Event Musik (202) | 8 | 2 | 1–3 | 1–3 | 1:1, 2:4, 3:3 |
| Boulevard (301) | 1 | 1 | 1–1 | 1–1 | 1:1 |

## Serienepisoden (licence_type 2)
| Genre | n | Median | typisch (10–90 %) | min–max | Verteilung |
| Sonstiges (0) | 12 | 2 | 2–3 | 2–4 | 2:9, 3:2, 4:1 |

## Live-Programme (Flag LIVE)
| Genre | n | Median | typisch (10–90 %) | min–max | Verteilung |
| Show (100) | 7 | 1 | 1–2 | 1–3 | 1:5, 2:1, 3:1 |
| Polittalk (101) | 1 | 1 | 1–1 | 1–1 | 1:1 |
| Musikshow (102) | 53 | 3 | 2–3 | 2–3 | 2:9, 3:44 |
| Talkshow (103) | 15 | 1 | 1–2 | 1–4 | 1:12, 2:2, 4:1 |
| Spielshow (104) | 8 | 2 | 1–2 | 1–2 | 1:3, 2:5 |
| Event (200) | 18 | 3 | 2–3 | 2–3 | 2:6, 3:12 |
| Sport (203) | 67 | 3 | 3–3 | 3–4 | 3:66, 4:1 |
| Showbiz (204) | 1 | 2 | 2–2 | 2–2 | 2:1 |
| Reportage (300) | 1 | 1 | 1–1 | 1–1 | 1:1 |
| Boulevard (301) | 2 | 6 | 6–6 | 6–6 | 6:2 |

## Shows/Reportagen/Events (Einzellizenz, nicht live)
| Genre | n | Median | typisch (10–90 %) | min–max | Verteilung |
| Dokumentation (6) | 26 | 1 | 1–2 | 1–5 | 1:14, 2:10, 3:1, 5:1 |
| Show (100) | 4 | 2 | 2–2 | 2–2 | 2:4 |
| Polittalk (101) | 1 | 3 | 3–3 | 3–3 | 3:1 |
| Talkshow (103) | 4 | 1 | 1–1 | 1–3 | 1:3, 3:1 |
| Event Politik (201) | 1 | 3 | 3–3 | 3–3 | 3:1 |
| Sport (203) | 1 | 1 | 1–1 | 1–1 | 1:1 |
| Reportage (300) | 13 | 2 | 1–2 | 1–2 | 1:5, 2:8 |
| Boulevard (301) | 3 | 2 | 1–2 | 1–4 | 1:1, 2:1, 4:1 |


## Serien (Kopf-Eintrag, Episoden erben Blocks/Genre; product 2)
| Genre | n | Median | typisch (10–90 %) | min–max | Verteilung |
| Abenteuer (1) | 6 | 2 | 1–2 | 1–2 | 1:2, 2:4 |
| Action (2) | 38 | 1 | 1–1 | 1–1 | 1:38 |
| Trickfilm (3) | 100 | 1 | 1–1 | 1–1 | 1:100 |
| Krimi (4) | 64 | 1 | 1–2 | 1–2 | 1:52, 2:12 |
| Komödie (5) | 48 | 1 | 1–1 | 1–1 | 1:48 |
| Dokumentation (6) | 20 | 1 | 1–2 | 1–2 | 1:13, 2:7 |
| Drama (7) | 27 | 1 | 1–2 | 1–3 | 1:22, 2:4, 3:1 |
| Familie (9) | 35 | 1 | 1–1 | 1–2 | 1:34, 2:1 |
| Fantasy (10) | 33 | 1 | 1–1 | 1–2 | 1:29, 2:4 |
| Horror (12) | 5 | 2 | 1–2 | 1–2 | 1:1, 2:4 |
| Mystery (14) | 5 | 1 | 1–1 | 1–1 | 1:5 |
| Liebesfilm (15) | 19 | 1 | 1–1 | 1–2 | 1:17, 2:2 |
| SciFi (16) | 35 | 1 | 1–1 | 1–2 | 1:32, 2:3 |
| Thriller (17) | 41 | 1 | 1–1 | 1–2 | 1:37, 2:4 |
| Western (18) | 22 | 1 | 1–1 | 1–1 | 1:22 |
| Reportage (300) | 2 | 1 | 1–1 | 1–1 | 1:2 |
| Boulevard (301) | 3 | 1 | 1–1 | 1–1 | 1:3 |

Episoden je Serie: n= 537 Median 6 min 2 max 31 10–90 %: 4 – 9

Vorlagen (oberste Ebene): 313 [(('1', '1'), 157), (('2', '3'), 97), (('3', '1'), 40), (('4', '1'), 13), (('3', '3'), 3), (('6', '3'), 2), (('7', '3'), 1)]
Film: n=157  Preis-min Median 150000 (Spanne 1000–167000), Preis-max Median 300000 (Spanne 12000–500000)
   Blocks-Bereiche (min–max) häufigste: [('2–2', 108), ('3–3', 20), ('2–3', 15), ('1–2', 4), ('2–4', 4), ('1–1', 2)]
   Pflichtrollen Median 8 Spanne 2 – 16 | optionale (zufällig) Median 0 max 3
Serie: n=97  Preis-min Median 100000 (Spanne 0–150000), Preis-max Median 200000 (Spanne 999–300000)
   Blocks-Bereiche (min–max) häufigste: [('1–1', 56), ('2–2', 14), ('1–2', 13), ('6–6', 7), ('3–3', 6), ('2–4', 1)]
   Pflichtrollen Median 0 Spanne 0 – 8 | optionale (zufällig) Median 0 max 0
   Episoden-Vorlagen je Serie Median 6 Spanne 1 – 64
Show: n=43  Preis-min Median 10000 (Spanne 100–350000), Preis-max Median 18000 (Spanne 3000–600000)
   Blocks-Bereiche (min–max) häufigste: [('1–1', 17), ('2–2', 8), ('1–2', 7), ('3–3', 4), ('2–3', 2), ('2–4', 2)]
   Pflichtrollen Median 3 Spanne 0 – 9 | optionale (zufällig) Median 0 max 3
Reportage: n=13  Preis-min Median 15000 (Spanne 2000–500000), Preis-max Median 30000 (Spanne 8000–900000)
   Blocks-Bereiche (min–max) häufigste: [('1–1', 7), ('2–2', 2), ('1–2', 2), ('2–4', 2)]
   Pflichtrollen Median 3 Spanne 2 – 4 | optionale (zufällig) Median 1 max 2
Event: n=2  Preis-min Median 50000 (Spanne 50000–50000), Preis-max Median 100000 (Spanne 100000–100000)
   Blocks-Bereiche (min–max) häufigste: [('1–1', 2)]
   Pflichtrollen Median 0.0 Spanne 0 – 0 | optionale (zufällig) Median 0.0 max 0
```
