# TVTower – Personal Edition: Alle Erweiterungen (EXT-001 bis EXT-017)

**Stand:** 26.12.2026 · **Für:** ChatGPT (Game Design und Grafik) · **Von:** Claude (technischer Hauptentwickler) über Fabian (Projektleiter)

## Hinweise für ChatGPT

- Diese Datei ist eine **Gesamtübersicht** aller geplanten Erweiterungen, damit du das große Ganze kennst. **Gearbeitet wird pro Chat immer nur an einem Thema**, das Fabian dir nennt.
- Ausführliche **Briefings bzw. Konzepte** mit Aufgaben stehen im Anhang: **A** EXT-004 (Pay-TV/VoD), **B** EXT-005/006 (Kult und Anlass-Programme), **C** EXT-013 (Prime-Tage), **D** EXT-014 bis 016 (Charakterlevel, Senderlevel, Forschung).
- Technische Angaben (Dateinamen, Code-Stellen, Kürzel wie **[V]** = von Claude im Code geprüft, **[H]** = Vermutung) sind Notizen für Claude. Du kannst sie überspringen.
- **Vorhandene Oberfläche nutzen:** Neue Fenster baut Claude aus den vorhandenen GUI-Bausteinen des Spiels (Fensterrahmen, Knöpfe, Listen, Regler, Tabs, Tooltips). Rahmen und Farben musst du also **nicht neu zeichnen**. Neu gestaltet werden nur Inhalte wie Symbole, Hintergrundbilder oder Illustrationen. Vorlagen: `res/gfx/gui/gui.png` (Standard-Bausteine), `res/gfx/misc/datasheet_general.png` (Datenblätter/Tooltips), `res/gfx/<raum>/screen_<raum>_elements.png` (Raumelemente).
- Grundregeln des Projekts: Stabilität geht vor neuen Funktionen. Änderungen am Balancing (Quoten, Preise, Qualität) entscheidet Fabian. Kein Programmcode von dir, Claude setzt um. Neue Grafiken brauchen eine klare Lizenz (eigene Motive, keine geschützten Figuren oder Filmbilder).

## Übersicht

| Nr. | Thema | Stand |
|---|---|---|
| EXT-001 | Drehbuchautorenbüro | Konzeptidee, keine Umsetzungsfreigabe |
| EXT-002 | Animiertes Fernsehpublikum (Sofa unten rechts) | Idee, Grafik durch ChatGPT |
| EXT-003 | Knopf „Kommt noch ;-)“ im Programmplaner | Idee |
| EXT-004 | Pay-TV und Video-on-Demand | Fabian brainstormt mit ChatGPT (Briefing im Anhang A) |
| EXT-005 | Balancing: Alterswertung und Kultstatus | notiert, Umsetzung später (Briefing im Anhang B) |
| EXT-006 | Anlass-/Saisonprogramme | Idee, später mit EXT-005 (Briefing im Anhang B) |
| EXT-007 | Tooltip Nachrichtenthemen: Zielgruppen anzeigen | **eingebaut** |
| EXT-008 | Ingame-Hilfe Nachrichtenstudio erweitern | **eingebaut** |
| EXT-009 | Mehr und lebendigere Bilder im kleinen Fernseher | Gestaltung durch ChatGPT |
| EXT-010 | Unterhaltung im Leerlauf | Ideensammlung, Entscheidung Fabian |
| EXT-011 | Besetzung: Erfahrung, Ränge, Schulung | Entscheidung Fabian |
| EXT-012 | Ingame-Hilfe Produktion erweitern | Textentwurf durch Claude |
| EXT-013 | Prime-Tage / Feiertage | Fabian arbeitet Details mit ChatGPT aus (Briefing im Anhang C) |
| EXT-014 | Charakterlevel und Charakterfähigkeiten | Konzeptidee (Konzept im Anhang D) |
| EXT-015 | Senderlevel und Senderfähigkeiten | Konzeptidee (Konzept im Anhang D) |
| EXT-016 | Forschung und Innovation | Konzeptidee (Konzept im Anhang D) |
| EXT-017 | Versteckter Schalter: fiktive oder echte Namen | aufgenommen, Umsetzung nach Freigabe |

---

# Teil 1: Die Erweiterungen im Einzelnen


## EXT-001 – Drehbuchautorenbüro

(Aus dem Masterprotokoll, Kapitel 11)

**Alternativer Arbeitsname:** Kreativbüro / Denkfabrik

**Status:** Konzeptidee

**Programmierfreigabe:** Noch nicht erteilt

**Priorität:** Nach ausreichender Stabilisierung des bestehenden Produktionssystems

### 11.1 Grundidee

Der Spieler soll eigene Drehbücher und Fernsehformate entwickeln können.

Anstatt ausschließlich auf bereits vorhandene Drehbücher angewiesen zu sein, soll er eigene Produktionen nach persönlichen Vorstellungen konzipieren können.

Das Drehbuchautorenbüro bildet dabei die kreative Vorstufe zum bestehenden Produktionsstudio.

Das Büro soll sich organisch in den Fernsehturm und dessen vorhandene Spielmechaniken integrieren.

### 11.2 Mögliche Raumvarianten

A. Ein exklusiv für den Spieler mietbares Drehbuchautorenbüro.

B. Ein neuer dauerhaft vorhandener Raum im Fernsehturm.

C. Eine allgemein zugängliche Einrichtung, vergleichbar mit einer Bibliothek oder kreativen Denkfabrik.

D. Erweiterung eines bereits vorhandenen Raums, falls dies technisch und spielerisch sinnvoller ist.

Keine dieser Varianten ist bislang verbindlich festgelegt.

### 11.3 Mögliche Produktionsarten

- Spielfilm
- Fernsehfilm
- Fernsehserie
- Liveshow
- Weitere Formate zu einem späteren Zeitpunkt

Die Kompatibilität mit den vorhandenen Produktionsarten ist zu prüfen.

### 11.4 Mögliche Drehbucheigenschaften

- Titel
- Produktionsart
- Hauptgenre
- Nebengenre
- Laufzeit
- Anzahl der Sendeblöcke
- Anzahl der Episoden
- Schauspieleranzahl
- Hauptrollen
- Nebenrollen
- Benötigte Mitwirkende
- Zielgruppe
- Drehbuchqualität
- Originalität
- Unterhaltungspotenzial
- Anspruch
- Trendfaktor
- Entwicklungszeit
- Entwicklungskosten
- Produktionsaufwand
- Positive Zufallsmodifikatoren
- Negative Zufallsmodifikatoren

Diese Auflistung dient ausschließlich der Ideensammlung.

Sie ist keine endgültige Funktionsspezifikation.

### 11.5 Erstellungsmethoden

#### Manuelle Erstellung

Der Spieler bestimmt ausgewählte Eigenschaften eines Drehbuchs selbst.

#### Prozedurale Erstellung

Das Spiel erzeugt ein Drehbuch anhand interner Regeln und Zufallsfaktoren.

#### Hybride Erstellung

Der Spieler definiert die grundlegenden Eigenschaften.

Weitere Werte werden automatisch anhand eines regelbasierten Systems generiert.

Beispielsweise könnte der Spieler Genre, Produktionsart, Laufzeit und Schauspieleranzahl festlegen.

Das Spiel bewertet anschließend die Eignung dieser Kombination anhand vorhandener Spielmechaniken, aktueller Trends und zufälliger positiver oder negativer Abweichungen.

Welche Variante letztendlich eingesetzt wird, ist noch offen.

### 11.6 Qualitätsberechnung

Mögliche Einflussfaktoren:

- Beliebtheit des Genres
- Eignung der Filmlänge
- Anzahl der Schauspieler
- Produktionsart
- Zielgruppe
- Aktuelle Zuschauertrends
- Originalität
- Zufallsfaktoren
- Mögliche Fähigkeiten beschäftigter Drehbuchautoren

Die endgültigen Formeln, Gewichtungen, Wertebereiche und Balancingregeln werden später entwickelt.

Bestehende Berechnungsmodelle des Spiels sollen nach Möglichkeit wiederverwendet werden.

### 11.7 Angestrebter Spielablauf

1. Drehbuchautorenbüro betreten.
2. Produktionsart auswählen.
3. Grundlegende Drehbucheigenschaften festlegen.
4. Drehbuch entwickeln beziehungsweise generieren.
5. Fertiges Drehbuch erhalten.
6. Drehbuch in der bestehenden Drehbuchverwaltung verfügbar machen.
7. Produktionsstudio aufsuchen.
8. Produktion beauftragen.
9. Schauspieler und weitere Mitwirkende zuweisen.
10. Produktion fertigstellen.
11. Eigenes Fernsehformat ausstrahlen.

Der Ablauf ist vorläufig und muss mit der bestehenden Spielarchitektur abgeglichen werden.

Es soll kein unnötiges paralleles Produktionssystem entwickelt werden.

### 11.8 Offene Entscheidungen

- Raumtyp
- Raumgestaltung
- Zugang für KI-Gegner
- Mietkosten
- Entwicklungskosten
- Anzahl gleichzeitig entwickelbarer Drehbücher
- Entwicklungsdauer
- Personalbedarf
- Drehbuchautoren als neue Berufsgruppe
- Erfahrungssystem
- Qualitätsgrenzen
- Editierbarkeit der Werte
- Zufallssystem
- Trendberechnung
- Verkauf eigener Drehbücher
- Benutzeroberfläche
- Wirtschaftliches Balancing

Alle diese Entscheidungen werden später gemeinsam ausgearbeitet.

Claude darf bereits die technische Machbarkeit untersuchen, aber die eigentliche Erweiterung noch nicht implementieren.

---

## EXT-002 – Animiertes Fernsehpublikum (Sofa unten rechts)
**Wunsch (Fabian, 15.12.2026):** wie im Original Mad TV leicht animierte Zuschauer, z. B. Popcorn essen, Kopf/Beine wackeln, bei langweiligen oder späten Sendungen einschlafen, dabei fällt die (Bier-)Dose aus der Hand; Mama strickt, Opa schläft ein.

**Ist-Zustand [V] (Code `TWatchingFamily`, `source/game.ingameinterface.bmx` ab Z. 1176):**
- 15 Figurenbilder in `res/gfx/interface/interface_elements.png`, definiert in `config/interface.xml`: Kind, Teenager, Hausfrau/-mann, Angestellte(r), Arbeitslose(r), Manager(in), Rentner(in), jeweils männlich/weiblich, plus „unemployed.bored“ (schlafend, Dose am Boden). Jeweils **ein Einzelbild**, keine Animation.
- Wer sitzt, wird **bei jeder Sendung neu** aus der Einschaltquote berechnet (auch bei Werbung und Nachrichten):
  - Quote 5–10 % (tagsüber; nachts 3–7 %) → nur der schlafende Arbeitslose
  - darüber 1–3 Figuren, je nach Quote, ausgewählt nach den Zielgruppen mit der höchsten Quote; Geschlecht nach Zuschaueranteil
  - Kinder nur zwischen 4 und 22 Uhr
- **Beobachtung Fabian [V im Code erklärt]:** Bei Nachrichten/Werbung wird der Arbeitslose plötzlich wach und hat die Dose wieder in der Hand, danach schläft er wieder. Ursache: Es gibt kein „Gedächtnis“, jede Sendung hat ihre eigene Quote.

**Ansatzpunkte:**
- Das Sprite-System kann Mehrbild-Animationen (`f="…"` in den XML-Definitionen), es ist also kein neues Grafiksystem nötig.
- Zustand je Figur merken (wach → müde → schläft → wacht auf), damit Übergänge sichtbar werden statt Sprüngen.
- Grafikbedarf je Figur: Spritesheet mit Leerlauf-, Ess-, Einschlaf- und Schlafphasen → Asset-Spezifikation für ChatGPT erstellen (Maße, Rahmenanzahl, Ankerpunkt aus den vorhandenen Bildern ableiten).

## EXT-003 – Knopf „Kommt noch ;-)“ im Programmplaner
**Befund [V im Code]:** Der 6. Knopf (`ProgrammePlannerButtons[5]`, `source/game.screen.programmeplanner.bmx`) hat einen Klick-Handler mit Sprung zu `screen_office_archivedmessages`. Die Beschriftung wird aber mit „Kommt noch“ (`PLANNER_UNKNOWN`) überschrieben.
**Test Fabian (15.12.2026, Windows):** Der Knopf leuchtet beim Überfahren orange und klickt grafisch, **sonst passiert nichts**. Warum der Sprung wirkungslos ist, ist noch nicht untersucht [H: der Bildschirm hat dasselbe Hintergrundbild wie das Büro, oder der Sprung wird verworfen].
**Entscheidung Fabian:** Mitteilungen **nicht** auf diesen Knopf (die liegen schon auf dem Bürotisch). Ein Durchgang zu einem anderen Raum wäre eine „Schummelabkürzung“, also auch nicht. Der Knopf soll eine **echte Senderfunktion** bekommen → siehe EXT-004.
- Im offiziellen Issue-Tracker ist kein Plan für diesen Platz zu finden.

## EXT-004 – Pay-TV und Video-on-Demand (Idee Fabian, 15.12.2026)
- Zeitlich gestaffelt: zuerst Pay-TV (historisch Premiere ab 1991), später VoD (historisch ab ca. 2003/2006).
- Neuer Raum im Hochhaus für den Erwerb zusätzlicher Pay-TV/VoD-Lizenzen, eventuell als Miete.
- Bedienung minimalistisch, Inhalt umfangreich; Balancing-Risiko (Miete + Abo-Erlöse).
- Möglicher Platz für den 6. Knopf im Programmplaner (EXT-003).
- **Briefing für ChatGPT:** `EXT-004_PayTV_VoD_Briefing.md`. Kult/Anlass: `EXT-005-006_Kult_Anlass_Briefing.md`. Status: Fabian brainstormt mit ChatGPT, keine Umsetzungsfreigabe.

## EXT-005 – Balancing: Alterswertung und Kultstatus (Fabian, 16.12.2026)
**Ziel:** Balancing für die Personal Edition anpassen (siehe OBS-001). Filme altern, können aber Kult werden und sind dann zeitloser. Kult soll die Wirkung der Aktualität **abmildern, nicht aufheben** (alte Filme haben trotzdem kein besseres Bild oder besseren Ton).

### Ist-Zustand im Code [V] (`source/game.programme.programmedata.bmx`)
- **Zwei Aktualitätswerte** (der Balken im Datenblatt):
  - **Maximale Aktualität** `GetMaxTopicality()` (heller Balkenteil): sinkt dauerhaft mit dem **Alter** (Jahre seit Erscheinen) und der **Anzahl der Ausstrahlungen** (1×: 5, 2×: 12, … 10×: 98 Punkte, gewichtet).
  - **Aktuelle Aktualität** `GetTopicality()` (dunkler Balkenteil): wird bei **jeder Ausstrahlung gekürzt** (`CutTopicality`) und erholt sich danach Tag für Tag (`RefreshTopicality`), höchstens bis zur maximalen Aktualität.
- **Wirkung auf die Qualität** (`GetQuality()`): `Qualität = Altersbonus × Rohqualität × (0,10 + 0,90 × Aktualität²)`
  - Aktualität 100 % → Faktor 1,00 · 75 % → 0,61 · 50 % → 0,33 · 25 % → 0,16 · 0 % → 0,10 (Untergrenze)
  - Die Aktualität wirkt **quadratisch**, schon mittlere Werte kosten also viel.
- **Kult existiert bereits** als Programm-Eigenschaft `TVTProgrammeDataFlag.CULT` (Wert 8). **905 von 5.527** Programmen der Datenbank tragen sie. Wirkung heute:
  - maximale Aktualität: Alterseinfluss ×0,75, Ausstrahlungseinfluss ×0,50
  - Kürzung pro Ausstrahlung ×0,85 (geringer)
  - schnellere Erholung (Faktor 1,2 im Mittel mit dem Genre)
  - Preis +5 %
  - **kein** Einfluss auf den Altersbonus (`GetQuality`)
- Fabians Beispiele: Familie Feuerstein, Monty Python, Shining und Kampfstern Galactica sind derzeit **nicht** als Kult markiert, Transformers schon.

### Vorschlag Fabian
- Kult hebt die **maximale Aktualität** um **50 % des Abstands zum Höchstwert** an: `neu = max + 0,5 × (1 − max)`.
  - Beispiele: 50 % → 75 % · 25 % → 62,5 % · 90 % → 95 % · 100 % → 100 %.
- Die **vorübergehende Kürzung durch Ausstrahlung** (aktuelle Aktualität) bleibt davon unberührt. Sie erholt sich aber bis zur höheren Obergrenze.

### Offene Entscheidungen
1. Kommt die neue Regel **zusätzlich** zu den vorhandenen Kult-Effekten (Alter ×0,75, Ausstrahlungen ×0,5), oder **ersetzt** sie diese bei der maximalen Aktualität? (Vorschlag Claude: ersetzen, sonst wirkt Kult doppelt.)
2. Welche Programme sind Kult? Datenbank ergänzen (z. B. Feuerstein, Monty Python, Shining).
3. Kann ein Film im Spielverlauf Kult **werden** (Trend, Jubiläum, häufig gute Quoten)? Fabian: „Filme können in Trend kommen oder Kultstatus bekommen.“
4. Zusätzlich die Alterswertung (`de3ec09`) abmildern, oder reicht Kult?

**Status:** notiert, Umsetzung später nach Abschluss der Stabilisierung und Freigabe durch Fabian.

### Vergleich (berechnet 16.12.2026, Qualitätsfaktor bei voll erholter Aktualität)
| Film | ohne Kult | Kult heute | Vorschlag Fabian (50 %) |
|---|---|---|---|
| 5 J., 0× gesendet | 82 % | 86 % | 91 % |
| 17 J., 0× | 48 % | 58 % | 71 % |
| 17 J., 3× | 33 % | 47 % | 61 % |
| 17 J., 6× | 18 % | 33 % | 48 % |
| 30 J., 8× | 12 % | 20 % | 39 % |
| 50 J., 10× | 10 % | 13 % | 33 % |

**Empfehlung Claude:** Fabians Formel übernehmen (verständlich, ein Regler) und den bisherigen Kult-Effekt auf die maximale Aktualität ersetzen. Anteil einstellbar machen, Start bei ca. **35 %**, weil bei 50 % Kultfilme nie unter 50 % maximale Aktualität fallen und 905 Programme (jedes sechste) Kult sind. Kult-Preisaufschlag von +5 % auf ca. +20–25 % erhöhen. Danach per Stresstest prüfen. **Entscheidung: Fabian.**

### Überarbeitung (Fabian, 16.12.2026 nachmittags) – ersetzt den 50-%-Vorschlag
Fabian verwirft den pauschalen 50-%-Bonus. Neue Richtung:
1. **Vorhandenen Kult-Effekt behalten** und gezielt nachbessern:
   - **Untergrenze:** Die maximale Aktualität eines Kultfilms fällt nie unter **25 %**.
   - **Blütezeit 5–25 Jahre:** In diesem Alter hat Kult den größten Vorteil. Vorschlag Claude: In diesem Fenster verliert ein Kultfilm durch Alter kaum oder keine maximale Aktualität; davor normal, danach langsam altern (Kurve mit Höhepunkt).
   - **Offen:** Soll häufiges Senden bei Kult sogar **positiv** wirken („je öfter, desto kultiger“) oder nur weniger schaden als bisher?
2. **Kult grundsätzlich vorgegeben**, aber auch **erwerbbar** – ohne Unsinn („Talk um 10 Spezial“ nie Kult, „Zugeinfahrt in den Bahnhof“ schon):
   - Vorschlag Claude: neue Datenbank-Kennzeichnung **Kult-Potenzial** (kann Kult werden ja/nein). Talkshows, Nachrichten, Dauerwerbung, Live grundsätzlich nein; die 905 vorhandenen Kult-Titel als Ausgangspunkt.
   - Voraussetzungen im Spiel z. B.: Alter ≥ 5 Jahre, gute Kritik, mehrfach mit guter Quote gesendet.
3. **Idee Fabian:** Raum im Hochhaus, in dem man Kultstatus **erkaufen** kann, wenn die Voraussetzungen erfüllt sind (z. B. Fanclub-/Werbeagentur: Retro-Nacht, Fanclub, Kino-Wiederaufführung). Nach Fabians Idee nur für den Spieler; Claude empfiehlt, die Benachteiligung der KI später zu prüfen.
   - Möglicher gemeinsamer Raum mit EXT-004 („Rechte & Vermarktung“) → Thema für ChatGPT.

### Entscheidung Fabian (16.12.2026): „Je öfter gesendet, desto kultiger“ – aber „oft“ ist relativ
Beispiel „Dinner for One“: jedes Jahr zu Silvester, dadurch Kult. Nicht die Menge macht Kult, sondern die Regelmäßigkeit.
- **[V] Ist-Zustand:** Das Spiel zählt nur die Gesamtzahl der Ausstrahlungen (`GetTimesBroadcasted`), nicht deren Zeitpunkt. Es gibt keine Jahreszeit- oder Anlass-Mechanik (Weihnachtsfilme stehen in der Datenbank, wirken aber ganzjährig gleich). Jedes Programm existiert nur einmal und gehört immer nur einem Sender.
- **Vorschlag Claude A – Kult durch gut verteilte Ausstrahlungen:** Eine Ausstrahlung zählt für den Kultaufbau nur, wenn seit der letzten zählenden Ausstrahlung genug Zeit vergangen ist (z. B. 1 Spieljahr) und die Quote gut war. Ständiges Senden nutzt weiterhin ab (aktuelle Aktualität). Benötigt neu: Speicherung des letzten zählenden Sendezeitpunkts je Programm (Spielstandformat → dokumentieren).

## EXT-006 – Anlass-/Saisonprogramme (Idee aus EXT-005, 16.12.2026)
- Neue Datenbank-Kennzeichnung „Anlass“: Silvester, Weihnachten, Ostern, Sommer, …
- Zur passenden Zeit stärkere Wirkung und kaum Abnutzung, außerhalb schwächer.
- Jährliche Ausstrahlung zum Anlass baut **Tradition** auf → natürlichster Weg zu Kultstatus.
- Weil jedes Programm nur einem Sender gehört, werden Anlass-Klassiker zu begehrten Rechten (Konkurrenz um z. B. den Silvester-Klassiker).
- Status: Idee, Umsetzung später zusammen mit EXT-005.

## EXT-007 – Tooltip Nachrichtenthemen: Zielgruppen anzeigen (Wunsch Fabian, 17.12.2026)
Beim Überfahren der farbigen Themenknöpfe im Nachrichtenstudio soll der Tooltip zusätzlich zeigen, wer das Thema mag:
```
Showbiz - nicht abonniert
Genre abonnieren Level 1:   10.000 €/Tag
Mögen: Teenager, Hausfrauen, Arbeitslose
Mögen nicht: Manager
```
- **[V] Ort:** Tooltip in `source/game.roomhandler.news.bmx` (ca. Zeile 470–490, `NewsGenreTooltip`); Texte in `res/lang/news/news_de.txt` / `news_en.txt`.
- **Vorschlag Claude:** Die Werte nicht von Hand eintragen, sondern aus `config/newsgenres.xml` lesen (`TNewsGenreDefinition`, audienceAttraction). Dann stimmt der Tooltip auch nach einer späteren Balancing-Änderung. Männer/Frauen gemittelt; „mögen“ ab Wert > +0,1, „mögen nicht“ ab < −0,1. Mit dieser Grenze ergibt Showbiz genau Fabians Beispiel.
- Ergebnis mit dieser Regel (aus der aktuellen Konfiguration berechnet):
  - Politik/Wirtschaft – mögen: Manager · mögen nicht: Kinder, Teenager, Hausfrauen, Arbeitslose
  - Showbiz – mögen: Teenager, Hausfrauen, Arbeitslose · mögen nicht: Manager
  - Sport – mögen: Teenager · mögen nicht: Manager
  - Technik/Medien – mögen: Teenager · mögen nicht: Hausfrauen, Rentner
  - Tagesgeschehen – mögen: Hausfrauen, Rentner · mögen nicht: Kinder, Teenager, Arbeitslose, Manager
  - Kultur – mögen: Manager, Rentner · mögen nicht: Kinder, Teenager, Hausfrauen, Arbeitslose
- Reine Anzeige, kein Balancing, Spielstände unberührt.
- **Status 17.12.2026: freigegeben und umgesetzt** (Branch `ext/news-tooltip-help`, Funktion `RoomHandler_News.GetNewsGenreAudienceInfo`, Texte `NEWSSTUDIO_GENRE_LIKED_BY/DISLIKED_BY` in news_de/en). Grenze ±0,11. Das Spiel nennt Teenager „Jugendliche“.
- **[V]** Laufzeit-Ausgabe geprüft. Wegen BUG-006 stehen Hausfrauen derzeit bei jedem Thema unter „Mögen“ – das entspricht dem, was das Spiel wirklich rechnet. Nach einer Korrektur von BUG-006 passt sich der Tooltip automatisch an.
- **Offen:** Optik im Spiel (Tooltip-Größe) von Fabian unter Windows prüfen.

## EXT-008 – Ingame-Hilfe Nachrichtenstudio erweitern (Wunsch Fabian, 17.12.2026)
Die Hilfe (F1 / Fragezeichen) erklärt bisher nur Abos und Pinnwand. Ergänzen: Preis, Qualität, Aktualität, Thema, Positionen, Wirkung.
- **[V] Ort:** `INGAME_HELP_TEXT_SCREEN_NEWSSTUDIO` in `res/lang/rooms/rooms_de.txt` (Zeile 139) und `rooms_en.txt`. Nur Text, kein Code.
- **Entwurf (zur Abstimmung mit Fabian):**

> Ausgangspunkt für die Planung der Nachrichtensendung sind die abonnierten Nachrichtenkategorien. Mit den farbigen Knöpfen auf der linken Seite wählst Du das Abo-Level verschiedener Kategorien. Je höher es ist, desto schneller stehen die Nachrichten der jeweiligen Kategorie zur Ausstrahlung zur Verfügung.
>
> Ein Klick auf die Pinnwand bringt Dich auf die Seite zum Planen der Nachrichtensendung.
>
> So wirken Deine Nachrichten:
> - Qualität: Jede Meldung hat eine verborgene Qualität. Der Preis verrät sie ungefähr – teurer ist meist besser, aber nicht immer.
> - Aktualität (Balken unter der Meldung): Frische Meldungen wirken am stärksten. Mit der Zeit und mit jeder Ausstrahlung sinkt der Balken. Bei halbem Balken bleibt nur noch knapp die Hälfte der Wirkung. Die erste Ausstrahlung bringt einen kleinen Bonus.
> - Thema (Farbe): Jedes Thema mögen andere Zielgruppen. Fahre mit der Maus über die farbigen Knöpfe, um zu sehen, wer es mag. Passt das Thema zu den Zuschauern Deines Programms davor, bleiben mehr dran.
> - Position: Die oberste Meldung zählt am meisten (45 %), die zweite 35 %, die dritte 20 %. Ein leerer Platz zählt nichts – fülle immer alle drei.
> - Wirkung: Nachrichten haben eigene Zuschauer und sind die Brücke zwischen zwei Programmen. Schwache Nachrichten lassen Zuschauer abspringen – auch nach einem guten Film.

- **Status 17.12.2026: Text von Fabian freigegeben und eingebaut** (rooms_de.txt, rooms_en.txt; andere Sprachen unverändert). Fettdruck der Stichworte mit `|b|…|/b|` wie in anderen Hilfetexten.
- **[V]** Text wird vollständig geladen (Laufzeit-Ausgabe). **Offen:** Darstellung im Hilfefenster von Fabian prüfen (Textfeld mit Bildlauf, ähnlich lang wie die Programmplaner-Hilfe).

## EXT-009 – Mehr und lebendigere Bilder im kleinen Fernseher (Wunsch Fabian, 21.12.2026)
Heute gibt es **ein festes Bild pro Genre** (z. B. Popeye für Familie & Trickfilm), egal welche Sendung läuft.
- **[V] Ort:** Bilder in einem gemeinsamen Bildbogen `res/gfx/interface/tv_programme.png` (512×1024, je Bild 110×85 Pixel), Zuordnung in `config/interface.xml` (`gfx_interface_tv_programme_genre_<genre>`), Auswahl im Code `source/game.ingameinterface.bmx` (Zeile ~400 und ~428).
- **Stufe 1 – mehrere Bilder je Genre:** zusätzliche Bilder `..._genre_<genre>_2`, `_3` …; das Spiel wählt pro Sendung fest eines aus (z. B. über die Sendung, damit es beim gleichen Film gleich bleibt). Kleiner Code-Eingriff mit Rückfall auf das bisherige Bild.
- **Stufe 2 – kleine Animationen:** 2–4 Einzelbilder je Motiv, die sich abwechseln (Daumenkino), keine Videos. Technisch machbar mit vorhandenen Sprite-Funktionen.
- Auch denkbar: eigene Bilder für Nachrichten je Thema und für Werbung.
- **Wichtig – Lizenzen [V]:** Die vorhandenen Bilder sind gemeinfreie oder frei lizenzierte Fotos/Filmbilder, jede Quelle ist in `res/gfx/interface/Lizenzen.txt` vermerkt. Neue Bilder brauchen ebenfalls eine klare Lizenz. Keine Standbilder aus geschützten Filmen/Serien, keine bekannten Figuren. Selbst gezeichnete/generierte eigene Motive (ChatGPT) sind die sichere Wahl, im Format 110×85 und im schwarz-weißen Röhrenfernseher-Stil.
- Status: aufgenommen, Gestaltung durch ChatGPT, Umsetzung nach Freigabe.

## EXT-010 – Unterhaltung im Leerlauf (Ideensammlung 21.12.2026)
Problem (Fabian): Wenn alles geplant und produziert ist, passiert wenig. Ideen, die auf Vorhandenem aufbauen (Bewertung grob, nichts freigegeben):
1. **Sofa-Zuschauer reagieren aufs Genre** (Erweiterung der animierten Zuschauer): lachen bei Komödie, verstecken sich bei Horror, jubeln bei Sport. Rein optisch.
2. **Zuschauerpost / Anrufe** nach Sendungen: kurze Lob- oder Beschwerdezettel auf Grundlage echter Werte (Quote, Zielgruppe, Genre). Unterhaltsam und gleichzeitig nützliche Rückmeldung. Kein Balancing.
3. **Morgenzeitung**: am nächsten Morgen Schlagzeilen und Kritiken zu den eigenen Sendungen und Produktionen, z. B. „Kult-Klassiker begeistert erneut“ (passt zu EXT-005/006 Kult).
4. **Dreharbeiten ansehen**: während einer laufenden Produktion im Studio eine kleine animierte Drehszene (Kamera, Darsteller, Regisseur).
5. **Mehr Leben im Haus**: zusätzliche zufällige Figuren und Ereignisse im Gebäude (Besucher, Handwerker, Stars, die durchs Haus laufen). Vorhanden sind bereits UFO, Hausmeister u. a.
6. **Kleine Entscheidungs-Ereignisse** (Star will mehr Gage, Presseanfrage, Skandal) mit Auswahl. **Wirkt auf das Spiel → Balancing, nur mit Freigabe.**
- Empfehlung Claude: zuerst 1 und 2 (rein optisch bzw. nur Anzeige, wenig Risiko), danach 3. Alles erst nach dem Hauptziel (Stabilität).
- Status: Ideensammlung, Entscheidung Fabian.

## EXT-011 – Besetzung: Erfahrung, Ränge, Schulung (Wunsch Fabian, 21.12.2026)
Problem (Fabian): Das Angebot an Darstellern, Moderatoren, Reportern, Regisseuren usw. ist sehr schwach; kaum jemand hat Genre-Erfahrung; Aufleveln dauert viel zu lange.
- **[V] Ist-Stand Code:** Erfahrung pro Produktion = 2000 × Rohqualität (Maximum 10.000). Eine Eigenproduktion mit 30 % Rohqualität bringt also ca. 6 %, eine Serienfolge die Hälfte. Ab 5 %, 10 %, 25 %, 50 % Erfahrung wird der Zuwachs kleiner (×0,8/0,6/0,4, danach Affinität). Laien bekommen erst ab ihrer 3. Produktion Erfahrung und werden dann feste Personen (`UpgradeInsignificantOnProductionJobsCount = 3`).
- **Vorschläge (alle Balancing → Entscheidung Fabian):**
  1. **Mehr Erfahrung pro Dreh** – einfachste Lösung, z. B. Mindestzuwachs auch bei schwachen Produktionen oder höherer Grundwert. Gilt für alle Sender gleich (fair gegenüber KI).
  2. **Feste Verpflichtung + Schulungsraum** (Fabians Idee): Personen an den Sender binden und im Trainingsraum schulen; bezahlt wird weiterhin nur der Dreh. Großes Feature (neuer Raum, Spielstand-Daten, KI muss es nicht nutzen). Fabian lehnt allgemeines Training für alle ab, weil die KI es ausnutzen könnte.
  3. **Sortier-/Filterliste nach Rang:** Laie, Amateur, Erfahren, Profi – nach Berufserfahrung (und Gage). Reine Anzeige, wenig Risiko.
  4. **Genre im Profil**: BUG-008 beheben; zusätzlich im Tooltip die 2–3 Genres mit der meisten Erfahrung zeigen statt nur eines.
- Status: aufgenommen, Entscheidung Fabian.

## EXT-012 – Ingame-Hilfe Produktion erweitern (Wunsch Fabian, 21.12.2026)
Hilfe (F1/?) im Studio/Produktionsfenster soll erklären, was die Werte bewirken: Berufserfahrung, Genreerfahrung, Affinität, Bekanntheit, Kraft/Humor/Charisma/Aussehen (grün = hilft, rot = schadet, blass = egal), Sympathie, sowie Produktionsfirma (Level → Punkte und Qualität) und die Produktionsschwerpunkte. Grundlage: Erklärung vom 20.12.2026 (PROTOKOLL). Gleiches Vorgehen wie EXT-008 (Text in rooms_de/en). Status: aufgenommen, Textentwurf folgt.

## EXT-013 – Prime-Tage / Feiertage (Wunsch Fabian, 26.12.2026)
Besondere Tage, an denen mehr Menschen fernsehen und bestimmte Programme besonders gefragt sind. Gehört eng zu **EXT-006** (Anlass-Programme): Prime-Tage sind die Termine, Anlass-Programme der passende Inhalt.
- **[V] Ist-Stand Code:**
  - Keine Feiertags- oder Wochentags-Wirkung auf die Zuschauer. Das Zuschauerpotenzial hängt nur von **Uhrzeit** und **Wetter** ab (`GetPotentialAudienceModifier`, game.broadcast.base.bmx).
  - **Ein Spieljahr hat nur 12 Tage** (3 Tage pro Jahreszeit, `_daysPerSeason = 3`, game.world.worldtime.bmx). **Ein Spieltag entspricht also einem Monat.** Einstellbar nur über die Entwickler-Konfiguration (`DEV_WORLD_DAYS_PER_SEASON`).
  - Die Weihnachtsdeko (Bäume, Weihnachtsmann statt Terrorist) richtet sich nach dem **echten PC-Datum** (1.12.–14.1.), nicht nach dem Spieldatum (game.game.bmx, Zeile ~200) → siehe OBS-003.
- **Kandidaten (Fabian + Claude), Zeitraum des Spiels ab 1985 beachten:**
  - Weihnachten: Heiligabend, 1. und 2. Feiertag; Silvester; Neujahr
  - Ostern: Karfreitag bis Ostermontag
  - Christi Himmelfahrt, Pfingsten, 1. Mai
  - Tag der Deutschen Einheit: **17. Juni bis 1990**, **3. Oktober ab 1990** (historisch korrekt)
  - TV-Großereignisse statt Feiertag: Eurovision Song Contest (Mai), Fußball-WM/-EM (Sommer, im Wechsel), Olympische Spiele
  - Regional/kleiner: Rosenmontag/Karneval, Muttertag, Valentinstag, Halloween (eher ab den 90ern), Nikolaus
  - **„Stille Tage“** (Karfreitag, Totensonntag, Volkstrauertag): eher **gedämpft** – Komödie/Erotik/Show schwächer, Drama/Doku/Musik stärker. Spannend als Gegenstück zu den Prime-Tagen.
- **Mögliche Wirkungen (Balancing, Entscheidung Fabian):** mehr Zuschauerpotenzial tagsüber; Genre-Vorlieben je Anlass (Familie/Märchen an Weihnachten, Silvester-Klassiker, Sport bei Großereignissen); evtl. höhere Werbepreise; Anlass-Programme (EXT-006) wirken stärker.
- **Offene Grundsatzfrage:** Wie bilden wir Feiertage bei 1 Tag = 1 Monat ab? (a) ganzer Monatstag als Anlass (z. B. Dezember-Tag = Weihnachten, Silvester = dessen Abend), (b) mehr Tage pro Jahr (realistischer Kalender, aber Spieljahr deutlich länger), (c) nur bestimmte Stunden eines Tages.
- **Nachtrag 26.12.2026 (Fabians Vorschlag + Claude):**
  - **[V] Jahreszeiten wirken nur indirekt:** über das Wetter (Temperatur je Monat, Tageslicht). Das Wetter ändert das Zuschauerpotenzial um einige Prozent (Kälte, Regen, Wind → mehr Zuschauer; Hitze → weniger). Sonst nur Anzeige und Nachrichtentexte.
  - **[V] Jahresbeginn = Januar;** Winter = Jan/Feb am Jahresanfang **und** Dezember am Jahresende. Monate = Jahr / 12.
  - **[V] Die Jahreslänge ist schon einstellbar** (`config/DEV.xml`, `DEV_WORLD_DAYS_PER_SEASON`, von den Entwicklern vorgesehen). Wirkt beim Start eines neuen Spiels; laufende Spielstände behalten vermutlich ihren Wert [H].
  - Fabian: 7 Tage pro Jahreszeit (28 Tage/Jahr), Prime-Tage Weihnachten, Silvester, Karfreitag, Ostermontag, Himmelfahrt, Pfingsten, Buß- und Bettag, Tag der Einheit; Prime-Tag = 8–24 Uhr Primezeit, Nacht unverändert.
  - **Vorschlag Claude:** 6 Tage pro Jahreszeit (24 Tage/Jahr) → **genau 2 Spieltage pro Monat**, Feiertage liegen im richtigen Monat und in der richtigen Reihenfolge; Wochentag egal. Kalender: Tag 1 Neujahr · 7 Karfreitag · 8 Ostermontag · 10 Himmelfahrt · 11 Pfingsten · 19 Tag der Einheit / Nationalfeiertag · 21 Allerheiligen (still) · 22 Buß- und Bettag (still) · 23 Weihnachten · 24 Silvester. Alternativen für den Herbst: Erntedank (Anfang Oktober), Reformationstag (31.10.).
  - **Feiertagskurve statt 8–24 Uhr volle Primezeit (Vorschlag Claude):** Vormittag ungefähr wie ein normaler Vorabend, Nachmittag nahe Abendniveau, Abend +10–15 %. Grund: Volle Primezeit über 16 Stunden würde Werbeziele trivial machen und an einem Tag ein Vielfaches einbringen.
  - **Folgen einer längeren Jahreslänge [V]/[H]:** Alles, was pro Jahr läuft, wird relativ zur Spielzeit langsamer: neue Filme aus der Datenbank kommen seltener pro Spieltag, Programme altern langsamer, Personen altern langsamer, Jahres-Ereignisse kommen seltener. Muss im Stresstest und mit Fabian beobachtet werden.
- **Entscheidung Fabian 26.12.2026:** 6 Tage/Jahreszeit (24 Tage/Jahr). **4 Prime-Tage:** Ostermontag, Pfingsten **oder** Himmelfahrt (offen), Weihnachten, Silvester. Keine Prime-Tage: Neujahr, Karfreitag, Allerheiligen, Buß- und Bettag, Tag der Einheit. Stille Tage optional.
- **Anzeige (Fabian 26.12.):** Primetime-Markierung im Planer an Prime-Tagen ab 8 Uhr; Datumsfeld oben rechts zeigt den Namen des Tages statt des Wochentags. **[V] Ort:** `source/game.screen.programmeplanner.bmx` – Datumsfeld Zeile ~1166 (Feld 56×26 Pixel, Schrift 9 → ca. 11 Zeichen), Markierungen Zeile ~2076–2095 (heute fest 19–23 Uhr). Nicht `GetFormattedDayLong` ändern (wird auch von der KI benutzt), sondern nur die Anzeige im Planer. Uhr-Tooltip („Tag des Jahres“) bekommt den Langtext.
- **Briefing:** `EXT-013_PrimeTage_Briefing.md` (Zuschauerkurve, Aufgaben, Antwortformat).
- Status: Fabian arbeitet Details mit ChatGPT aus, danach Umsetzung durch Claude nach Freigabe.

## EXT-014 – Charakterlevel und Charakterfähigkeiten (Fabian + ChatGPT, 26.12.2026)
Der Senderchef (Spielfigur) sammelt eigene Erfahrung durch Tätigkeiten (kaufen, einplanen, Werbeaufträge erfüllen, produzieren, Nachrichten, Geschenke für Betty, Sammy gewinnen) und lernt Fähigkeiten (z. B. schneller laufen, Feilschen, günstigere/schnellere Drehs, Charmeur, PR-Liebling, Gesicht des Senders, Fahrstuhl-VIP). Höchstlevel 30 (Vorschlag). Betrifft nur den Senderchef, nicht die Besetzung (dafür EXT-011).
- **[V] Vorhanden im Spiel:** Betty mit Geschenken (`game.betty.bmx`, Geschenke im Supermarkt `game.screen.supermarket.presents.bmx`) und der Sammy-Preis (`game.award.*.bmx`). Daran kann später angeknüpft werden.
- Vollständiges Konzept: `EXT-014-016_Level_Forschung_Briefing.md`.
- Status: Konzeptidee, wird mit ChatGPT ausgearbeitet; keine Implementierungs- oder Balancingfreigabe.

## EXT-015 – Senderlevel und Senderfähigkeiten (Fabian + ChatGPT, 26.12.2026)
Der Sender sammelt eigene Erfahrung durch vollständige Ausstrahlungen (Basis + Quotenbonus), erfüllte Werbeverträge, Nachrichten und Sammys. Fähigkeiten: Beliebter Sender, Trendy, International bekannt, Nachrichtensender, Live-Spezialist, Werbegenie, Notfallplan. Höchstlevel 30 (Vorschlag).
- **[V] Verwandt:** Die Produktionsfirmen haben schon ein Erfahrungs-/Levelsystem (20 Level, `game.production.productioncompany.base.bmx`), Vorbild für Speicherung und Anzeige.
- Vollständiges Konzept: `EXT-014-016_Level_Forschung_Briefing.md`.
- Status: Konzeptidee, keine Freigabe.

## EXT-016 – Forschung und Innovation (Fabian + ChatGPT, 26.12.2026)
Forschung im vorhandenen Archiv: Gebiet und Projekt wählen, täglichen Investitionsgrad festlegen, daraus Innovationspunkte (IP); Zufallsereignisse (Durchbruch/Rückschlag) bezogen auf das Gesamtziel. Forschungsinhalte noch offen; Ideenpool u. a. Sendetechnik, Produktion, Marktforschung, Pay-TV.
- Vollständiges Konzept: `EXT-014-016_Level_Forschung_Briefing.md`.
- Status: Konzeptidee, keine Freigabe.

**Hinweis Claude zu EXT-014 bis 016 (für die spätere Ausarbeitung):** Alle drei bringen neue Daten in den Spielstand (Erfahrung, Level, Fähigkeiten, Forschungsfortschritt) und wirken stark auf das Balancing, auch zusammen mit Prime-Tagen (EXT-013), Pay-TV (EXT-004) und Kult (EXT-005). Fairness gegenüber der KI und alte Spielstände sind früh mitzudenken. Umsetzung frühestens nach der Stabilisierung und in kleinen Schritten.

## EXT-017 – Versteckter Schalter: fiktive oder echte Namen (Wunsch Fabian, 26.12.2026)
Per Einstellung zwischen den fiktiven Namen (Standard) und echten Namen für Filme, Serien, Personen, Werbung usw. wechseln, ohne die Datenbank von Hand zu ändern. Die Einstellung soll **nicht offensichtlich** im Menü stehen, damit das Projekt nach außen weiter mit fiktiven Namen arbeitet.
- **[V] Vorhanden im Original:**
  - Eine „Namens-Ebene“: `res/database/Default/lang/<sprache>.xml` überschreibt nach dem Laden Namen per GUID (`LoadDatabaseLocalizations`, game.database.bmx, Zeile ~265). Heute nur ca. 48 Personen und globale Variablen.
  - Daneben liegt `res/database/Default/lang_original/` mit Originalnamen für diese Personen (vom TVTower-Team gepflegt, zuletzt April 2026). **Wird vom Code nicht geladen.** Die Entwickler hatten also offenbar schon einen solchen Schalter im Sinn.
  - Fabians eigene Datenbank mit echten Namen (Version 0.8.3.2 vom 07.02.2025) liegt vor: ca. 3.950 von 4.020 gemeinsamen Programmen haben dort einen anderen Titel. Ein Teil davon sind Korrekturen des Teams seit 2025, der Großteil Fabians echte Namen. Die aktuelle Datenbank hat inzwischen ca. 8.600 Programme; neue Einträge seit 2025 hätten noch keine echten Namen.
- **Vorschlag Claude:**
  1. Die vorhandene Namens-Ebene auf Programme (Titel, Beschreibung), Personen und Werbung erweitern.
  2. Eine **private Namensdatei** nur auf Fabians PC (z. B. `res/database/Default/lang_private/de.xml`). Sie wird **automatisch** aus Fabians bearbeiteter Datenbank erzeugt (Abgleich per GUID), also ohne Abtippen. Sie kommt **nicht** ins GitHub-Projekt und nicht in Weitergabe-Pakete (Eintrag in `.gitignore`).
  3. Versteckter Schalter, z. B. eine Zeile in einer Konfigurationsdatei ohne Menüeintrag: `fiktiv` (Standard) oder `original`. Fehlt die private Datei, bleibt alles fiktiv.
  4. Wechsel wirkt beim Spielstart bzw. beim Laden eines Spielstands; Namen werden dafür auch nach dem Laden eines Spielstands neu angewendet [H: Titel stehen auch im Spielstand, muss geprüft werden].
- **Rechtliches (keine Rechtsberatung):** Heikel ist die **Weitergabe** echter Namen und Marken, nicht die private Nutzung. Der Mechanismus selbst enthält keine echten Namen; die private Datei bleibt lokal. Das TVTower-Team liefert `lang_original` allerdings selbst mit aus.
- **[V-DATA] Nachtrag 26.12.2026 (ausgezählt):**
  - **Programme:** In der Hauptdatenbank haben **alle** 5.576 Filme/Serien und alle 3.099 Episoden ein Feld `<title_original>` mit deutschem Originaltitel. Fiktive Programme (74) und Community-Zusatzdateien `user/` (145) haben keins – sie sind ohnehin erfunden.
  - **Personen:** Nur 313 von 11.734 Personen haben Originalnamen (`first_name_original` usw.) in der Datenbank. Fabians Datenbank (0.8.3.2) enthält echte Namen für 5.207 der 5.208 Personen, die es dort schon gab. Rund 6.500 seitdem hinzugekommene Personen haben keinen Originalnamen (die meisten haben aber IMDb-/TMDB-Kennungen).
  - **Marken** (Platzhalter wie `${brand_microsoft}` in Werbung, Nachrichten, Titeln): alle 604 haben ein Original in `lang_original/en.xml` (deutsche Abweichungen in `lang_original/de.xml`). Werbe-Produktnamen selbst (z. B. „ToughWhip“) sind frei erfunden, dafür gibt es kein Original.
  - Folgerung: Für Programme und Marken liefert die Datenbank die echten Namen schon mit; für Personen Fabians Datenbank plus Lücken.
- **Vorgabe Fabian 26.12.2026:** Originalnamen wie im ursprünglichen Prinzip **in den Daten hinterlegen** (Programme: `title_original`; Marken: `lang_original`; Personen: `*_name_original`, Lücken aus Fabians Datenbank ergänzen). Der Schalter steht **standardmäßig auf „aus“ (fiktiv)**, also wie im normalen Spiel. Erst der geplante versteckte Schalter wechselt **mit einem Klick** auf die Originalnamen – **jederzeit umkehrbar** in beide Richtungen, ohne manuelle Änderungen an Dateien.
- Kein Balancing, keine Spielwerte. Aufwand mittel.
- Status: aufgenommen, Umsetzung nach Freigabe.

---

# Teil 2: Briefings und Konzepte (Anhang)


## Anhang A: Briefing für ChatGPT – EXT-004: Pay-TV und Video-on-Demand

**Projekt:** TVTower – Personal Edition (Fork von TVTower, Hommage an Mad TV)
**Von:** Claude (technischer Hauptentwickler) für Fabian (Projektleiter) → ChatGPT (Game Design / Grafik)
**Stand:** 15.12.2026 · **Status:** Ideensammlung, **keine** Umsetzungsfreigabe

---

### 1. Deine Rolle in dieser Runde

Bitte entwickle mit Fabian ein **Spielkonzept** für Pay-TV und später Video-on-Demand (VoD) in TVTower. Gesucht sind Spielmechanik, Spielablauf, Balancing-Ideen und Raumgestaltung, **kein Programmcode**. Das Ergebnis geht über Fabian zurück an Claude zur technischen Prüfung.

Bitte unterscheide in deinem Konzept klar:
- **Muss** (Kern, damit es überhaupt Spaß macht)
- **Kann** (spätere Ausbaustufen)
- **Offene Fragen**, die Fabian entscheiden muss

### 2. Kurz zum Spiel (für den Kontext)

- Wirtschaftssimulation: Bis zu 4 Fernsehsender (1 Mensch, 3 KI) konkurrieren in einem Hochhaus. Spielbeginn standardmäßig 1985, ein Spieltag entspricht grob einem Monat der Spielzeit.
- Einnahmen bisher **nur aus Werbung** (Werbeverträge mit Mindestquote) plus Nebeneinnahmen. Ausgaben: Lizenzen, Sendemasten, Personal, Produktionen, Miete.
- Programm: Filme/Serien als **Lizenzen** (Kauf beim Filmhändler oder per Auktion, teils mit Ausstrahlungslimit), **Eigenproduktionen** im Studio, Nachrichten, Live-Sport.
- Zuschauer sind in **Zielgruppen** aufgeteilt: Kinder, Teenager, Hausfrauen, Angestellte, Arbeitslose, Manager, Rentner, jeweils nach Geschlecht. Genres und Uhrzeiten wirken unterschiedlich auf diese Gruppen.
- Reichweite über **Antennen, Kabelnetze und Satelliten**. Satelliten starten im Spielverlauf nach und nach (zeitliche Entwicklung ist also schon ein Spielprinzip).
- Räume im Hochhaus können **gemietet** werden (Raumvermittlung ist vorhanden, Räume haben Miete).
- Stil: Pixelgrafik und Humor wie bei Mad TV. Neue Räume müssen optisch zum vorhandenen Stil passen.

### 3. Fabians Idee (sinngemäß)

> Im Programmplaner gibt es rechts einen sechsten Knopf „Kommt noch ;-)“, der nichts tut. Er sollte eine Funktion bekommen, die zum Fernsehsender passt, entweder direkt im Programmbildschirm oder als Funktion im Büro.
>
> Idee: **Pay-TV** und später **VoD**, und zwar **zeitlich passend zur Geschichte**. Zuerst darf man Pay-TV bekommen (wie damals Premiere), viel später VoD.
>
> Dafür ein **eigener neuer Raum im Hochhaus**, in dem man **extra Lizenzen** für Pay-TV/VoD erwirbt, eventuell **gegen Miete** statt Kauf.
>
> Sorge: Das **Balancing** wird schwer, wenn man Lizenzen mietet und zusätzlich Abo-Kunden bekommt. Es soll **minimalistisch in der Bedienung, aber inhaltlich umfangreich** sein.

### 4. Historischer Rahmen (recherchiert, Deutschland)

| Jahr | Ereignis | Mögliche Bedeutung im Spiel |
|---|---|---|
| 1986 | Teleclub startet in Deutschland als kleines Kabel-Pilotprojekt in Hannover (Abo 29 DM/Monat) | frühestmöglicher Pay-TV-Versuch, nur über Kabel, wenige Kunden |
| 28.02.1991 | **Premiere** startet als erster deutscher Pay-TV-Sender, übernimmt die Teleclub-Abonnenten (ca. 100.000); ab 02.03.1991 Bundesliga live | „Pay-TV-Lizenz“ wird verfügbar; Sport als Zugpferd |
| 1996–1999 | Digitales Pay-TV (DF1), 1999 Fusion zu „Premiere World“ | Ausbaustufe: digitale Pakete, mehr Kanäle |
| 2003 / 2006 | Erste Online-Videotheken (Videoload der Telekom 2003, maxdome 2006) | **VoD** wird freigeschaltet |
| 2014 | Netflix startet in Deutschland | VoD-Boom, Konkurrenzdruck auf lineares Fernsehen |

Quellen: bpb-Chronik Premiere/Sky; TECHBOOK (Teleclub); DIGITALFERNSEHEN.de; ProSiebenSat.1-Pressemitteilungen (maxdome); HORIZONT (Videoload); Filmuniversität Babelsberg (Netflix-Start). Die Jahreszahlen dürfen im Spiel natürlich vereinfacht oder leicht verschoben werden.

### 5. Was technisch schon vorhanden ist (von Claude geprüft)

Darauf kann ein Konzept aufbauen, ohne Neues erfinden zu müssen:
- **Raumvermietung** mit Miete pro Raum → ein Pay-TV/VoD-Raum ist technisch gut machbar.
- **Lizenzsystem** mit Ausstrahlungslimits und Preisen → „Pay-TV-Rechte“ könnten eine Erweiterung bestehender Lizenzen sein statt eines komplett neuen Systems.
- **Zeitgesteuerte Freischaltung** (Satelliten starten nach und nach) → Pay-TV ab ~1991, VoD ab ~2006 ist abbildbar.
- **Zielgruppen und Genre-Vorlieben** → Abo-Kunden können aus bestehenden Zuschauerdaten abgeleitet werden.
- **Kabelnetze/Satelliten** → Pay-TV könnte z. B. nur über Kabel/Satellit empfangbar sein (historisch korrekt).
- **Finanzbildschirm/Statistiken** → neue Einnahmenart „Abo-Erlöse“ ist darstellbar.
- Der sechste Knopf im Programmplaner hat einen Platz, eine Grafik und einen Klick-Handler, aber derzeit keine sichtbare Funktion. Er kann frei belegt werden.

Projektregel: **Kein unnötiges Parallelsystem.** Bestehende Systeme sollen möglichst wiederverwendet werden.

### 6. Leitfragen für das Konzept

**Grundsatz**
1. Ist Pay-TV ein **zweiter Sender** des Spielers (eigener Programmplan) oder ein **Zusatzprodukt** zum bestehenden Sender (z. B. ein „Premium-Fenster“ am Abend)? Wichtig für den Bedienaufwand.
2. Was macht der sechste Knopf im Programmplaner konkret? Abo-Übersicht? Pay-TV-Programmplan? VoD-Katalog?

**Pay-TV**
3. Woher kommen Abonnenten? (z. B. aus der Qualität/Exklusivität der Filme, Sport, Reichweite über Kabel/Satellit, Preis)
4. Wie verhalten sie sich? (Kündigung bei schlechtem Programm, Wachstum über Zeit, Konkurrenz zwischen Sendern um dieselben Kunden)
5. Wie wirkt Pay-TV auf das Free-TV? (Filme erst im Pay-TV, dann später günstiger im Free-TV = „Verwertungskette“?)
6. Kosten: Decoder/Technik, Lizenzaufschlag, Raummiete, Marketing?

**VoD (später)**
7. VoD ohne Sendeplan: Katalog aus Lizenzen, Einnahmen pro Abruf oder Abo?
8. Wie bedroht VoD das klassische Fernsehen im Spiel (sinkende Quoten ab ~2010?), und wie kann der Spieler reagieren?

**Raum und Lizenzen**
9. Neuer Raum: Was ist er? (z. B. „Rechtehandel/Pay-TV-Agentur“, „Decoder-Zentrale“, später „Streaming-Rechenzentrum“). Mieten oder kaufen?
10. Rechte **mieten statt kaufen**: Laufzeit-Lizenzen (z. B. 1 Spieljahr)? Wie verhindert man, dass sich Mieten plus Abo-Erlöse gegenseitig zu stark aufschaukeln?
11. Dürfen die KI-Gegner das auch nutzen? (Fairness, aber jede KI-Erweiterung kostet Entwicklungsaufwand)

**Balancing-Leitplanken (Vorschlag Claude)**
- Pay-TV soll **Zusatzeinnahme mit Risiko** sein, kein Selbstläufer: Startkosten hoch, Abonnenten wachsen langsam und kündigen bei schwachem Programm.
- Abo-Erlöse sollten in derselben Größenordnung liegen wie eine **gute zusätzliche Werbezeit**, nicht ein Vielfaches davon.
- Ein Hebel pro Entscheidung: lieber wenige, gut verständliche Regler (Preis, Programmqualität, Reichweite) als viele Detailwerte.

### 7. Zusätzliche Ideen für den sechsten Knopf (Alternativen, falls Pay-TV woanders hin soll)

- **Zuschauerpost/Senderimage:** Briefe und Anrufe der Zuschauer zu den letzten Sendungen; zeigt Stärken und Schwächen nach Zielgruppe; humorvoll im Mad-TV-Stil.
- **Marktforschung/Konkurrenzbeobachtung:** Was senden die Gegner wann, welche Zielgruppen haben sie?
- **Sendeplan-Vorlagen:** Wiederkehrende Tagesabläufe speichern und anwenden (Bedienkomfort).
- **Pay-TV-Programmplan** (wenn Pay-TV ein eigener Kanal wird).

### 8. Was Claude als Ergebnis braucht

1. Kurzbeschreibung des gewählten Konzepts (1 Absatz)
2. Spielablauf aus Spielersicht (nummerierte Schritte)
3. Liste der neuen Regeln/Werte (Muss/Kann), mit Vorschlägen für Größenordnungen
4. Raumkonzept (Funktion, Lage im Hochhaus, Charaktere, Interaktionen); Grafiken bitte **erst**, wenn Claude die technischen Maße geliefert hat
5. Offene Entscheidungen für Fabian

Danach prüft Claude Machbarkeit, Aufwand und Einbindung in den vorhandenen Code und erstellt die technische Spezifikation sowie die Grafikvorgaben (Asset-Spezifikation).

## Anhang B: Briefing für ChatGPT – EXT-005/006: Kultstatus und Anlass-Programme

**Projekt:** TVTower – Personal Edition (Fork von TVTower, Hommage an Mad TV)
**Von:** Claude (technischer Hauptentwickler) für Fabian (Projektleiter) → ChatGPT (Game Design)
**Stand:** 16.12.2026 · **Status:** Ideensammlung, **keine** Umsetzungsfreigabe
**Zusammenhang:** Ergänzt das Briefing EXT-004 (Pay-TV/VoD). Eine mögliche gemeinsame Klammer ist ein Raum „Rechte & Vermarktung“.

---

### 1. Deine Rolle in dieser Runde

Bitte entwickle mit Fabian ein **Spielkonzept** dafür, wie Filme und Serien **Kultstatus** haben, bekommen und nutzen, und wie **Anlass-Programme** funktionieren (Silvester, Weihnachten …). Gesucht sind Regeln, Spielablauf und Balancing-Ideen, **kein Programmcode**.

Bitte unterscheide klar:
- **Muss** (Kern)
- **Kann** (spätere Ausbaustufen)
- **Offene Fragen**, die Fabian entscheiden muss

### 2. Kurz zum Spiel

- Wirtschaftssimulation: 4 Fernsehsender (1 Mensch, 3 KI) in einem Hochhaus, Start 1985. Ein Spieltag entspricht grob einem Monat, ein Spieljahr also etwa 12 Spieltagen.
- Einnahmen fast nur aus **Werbung**. Werbeverträge verlangen eine Mindestquote.
- Filme und Serien sind **Lizenzen**, die man kauft (Filmhändler, Auktion). **Jedes Programm gibt es nur einmal**, es gehört immer genau einem Sender.
- Grundprinzip: Programme **nutzen sich ab**. Wer gute Quoten will, muss regelmäßig neue Ware kaufen oder produzieren.

### 3. Wie Aktualität und Qualität heute funktionieren (von Claude im Code geprüft)

**Zwei Aktualitätswerte** (im Datenblatt ein zweifarbiger Balken):
- **Maximale Aktualität** (heller Teil): sinkt dauerhaft mit dem **Alter** des Films und mit der **Anzahl der Ausstrahlungen**. Sie erholt sich nicht.
- **Aktuelle Aktualität** (dunkler Teil): wird **bei jeder Ausstrahlung gekürzt** und erholt sich dann Tag für Tag, höchstens bis zur maximalen Aktualität.

**Wirkung auf die Zuschauer:** Die Qualität, die beim Publikum ankommt, hängt **quadratisch** von der aktuellen Aktualität ab:

| aktuelle Aktualität | wirksame Qualität |
|---|---|
| 100 % | 100 % |
| 75 % | 61 % |
| 50 % | 33 % |
| 25 % | 16 % |
| 0 % | 10 % (Untergrenze) |

Zusätzlich bekommen **neue Filme** in den ersten 10 Jahren einen Bonus (bis ×1,5 im Erscheinungsjahr, danach ×1,0).

**Kult gibt es bereits** als Eigenschaft in der Datenbank: **905 von 5.527** Programmen sind Kult. Heute bewirkt Kult:
- Alter senkt die maximale Aktualität nur zu 75 %, Ausstrahlungen nur zu 50 %.
- Die Kürzung pro Ausstrahlung ist geringer (×0,85), die Erholung schneller.
- Der Kaufpreis ist um 5 % höher.

Beispielrechnung (Qualität bei voll erholter Aktualität):

| Film | ohne Kult | Kult heute |
|---|---|---|
| 5 Jahre, nie gesendet | 82 % | 86 % |
| 17 Jahre, 3× gesendet | 33 % | 47 % |
| 30 Jahre, 8× gesendet | 12 % | 20 % |
| 50 Jahre, 10× gesendet | 10 % | 13 % |

**Was es nicht gibt:** keinen Zeitpunkt der Ausstrahlungen (nur deren Anzahl), keine Jahreszeiten oder Anlässe, keine Möglichkeit, Kult im Spiel zu bekommen.

### 4. Fabians Leitlinien (bereits entschieden)

1. **Den vorhandenen Kult-Effekt behalten** und gezielt verbessern (ein pauschaler 50-%-Bonus wurde verworfen, weil zu stark).
2. Die **maximale Aktualität eines Kultfilms fällt nie unter 25 %**.
3. **Blütezeit 5 bis 25 Jahre nach Erscheinen:** In diesem Alter soll Kult den größten Vorteil bringen. Nuancen sind erlaubt, z. B. eine längere Blütezeit durch passende Ausstrahlungen.
4. **„Je öfter gesendet, desto kultiger“, aber „oft“ ist relativ:** Beispiel *Dinner for One*, jedes Jahr zu Silvester. Regelmäßigkeit zählt, nicht Dauerbeschallung.
5. **Kult ist grundsätzlich vorgegeben** (Datenbank), soll aber auch **erworben** werden können, **ohne dass es falsch wirkt**:
   - Eine Talkshow wie „Talk um 10 Spezial“ darf **nie** Kult werden.
   - Ein Filmklassiker wie „Zugeinfahrt in den Bahnhof“ (Anfänge des Films) verdient Kult.
   - Es gibt Filme, die nie Kult sein können, und andere, die es verdient hätten.
6. **Idee:** ein **Raum im Hochhaus, in dem man Kultstatus erkaufen** kann, wenn die Voraussetzungen erfüllt sind, eventuell **nur für den Spieler**.

### 5. Vorschläge von Claude als Diskussionsgrundlage

- **Kult-Potenzial in der Datenbank:** Jedes Programm wird gekennzeichnet, ob es Kult werden *kann*. Talkshows, Nachrichten, Dauerwerbesendungen und Live-Sendungen grundsätzlich nicht. Die 905 Kult-Titel sind der Ausgangspunkt.
- **Kult durch gut verteilte Ausstrahlungen:** Eine Ausstrahlung zählt für den Kultaufbau nur, wenn seit der letzten zählenden **genug Zeit** vergangen ist (z. B. 1 Spieljahr) **und** die Quote gut war. Ständiges Senden nutzt weiterhin ab.
- **Anlass-Programme (EXT-006):** Kennzeichnung „Anlass“ (Silvester, Weihnachten, Ostern, Sommer …). Zur passenden Zeit wirken sie deutlich stärker und nutzen sich kaum ab, außerhalb schwächer. Wer sie jedes Jahr zum Anlass sendet, baut eine **Tradition** auf, der natürlichste Weg zu Kult.
  - Weil jedes Programm nur einem Sender gehört, wird ein Silvester-Klassiker zum **begehrten Recht** (Wettbewerb unter den Sendern statt „läuft überall“).
- **Kult-Agentur (Fabians Raumidee):** z. B. Fanclub- oder Werbeagentur mit Retro-Nacht, Fanclub-Gründung, Kino-Wiederaufführung. Kostet Geld und klappt nur bei erfüllten Voraussetzungen. Mehr Geld erhöht höchstens die Chance, macht aber nie einen Film ohne Kult-Potenzial zu Kult.
- **Balancing-Leitplanken:**
  - Kult darf das Grundprinzip „Programme nutzen sich ab, man muss Neues kaufen“ **nicht aushebeln**. Wichtig, weil jedes sechste Programm Kult ist.
  - Mehr Wirkung sollte einen Preis haben (Kaufpreis, Agenturkosten, Wartezeit).
  - Wenige, verständliche Regeln, die der Spieler im Datenblatt nachvollziehen kann.

### 6. Leitfragen

1. Wie sieht die **Kurve** für Kultfilme über das Alter aus (vor 5 Jahren, Blütezeit 5–25 Jahre, danach)? Wie stark ist der Vorteil in der Blütezeit?
2. Wie genau macht **regelmäßiges Senden** einen Film kultiger? Wie viel Abstand ist „regelmäßig“? Gibt es eine Obergrenze?
3. Welche **Voraussetzungen** muss ein Film erfüllen, um Kult zu werden (Alter, Kritik, Quote, Genre, Anzahl gut verteilter Ausstrahlungen)?
4. **Anlass-Programme:** Welche Anlässe? Wie stark der Bonus? Wie entsteht Tradition? Was passiert, wenn man einen Anlass-Klassiker zur falschen Zeit sendet?
5. **Kult-Agentur:** Was genau kauft man (Aktionen, Kampagnen)? Was kostet es? Gibt es ein Risiko (Aktion floppt)? Nur Spieler oder auch KI?
6. Wie zeigt man Kult und Tradition **im Datenblatt**, damit der Spieler die Wirkung versteht?
7. Kann ein Film Kultstatus auch **verlieren** (z. B. Jahrzehnte lang nicht gesendet)?

### 7. Was Claude als Ergebnis braucht

1. Kurzbeschreibung des Konzepts (1 Absatz)
2. Regeln mit Vorschlägen für Größenordnungen (Muss/Kann)
3. Ablauf aus Spielersicht, getrennt nach Kult und Anlass, jeweils als nummerierte Schritte
4. Raumkonzept Kult-Agentur (Funktion, Lage, Charaktere, Interaktionen). Grafiken bitte **erst**, wenn Claude die technischen Maße geliefert hat
5. Offene Entscheidungen für Fabian

Danach prüft Claude Machbarkeit, Aufwand, Auswirkungen auf bestehende Spielstände und KI und erstellt die technische Spezifikation.

## Anhang C: Briefing für ChatGPT – EXT-013: Prime-Tage und stille Tage

**Projekt:** TVTower – Personal Edition (Fork von TVTower, Hommage an Mad TV)
**Von:** Claude (technischer Hauptentwickler) für Fabian (Projektleiter) → ChatGPT (Game Design)
**Stand:** 26.12.2026 · **Status:** Grundsatz von Fabian entschieden, Details offen, **keine** Umsetzungsfreigabe
**Zusammenhang:** Eng verwandt mit EXT-006 (Anlass-Programme, z. B. „Dinner for One“ zu Silvester). Prime-Tage sind die Termine, Anlass-Programme der passende Inhalt.

---

### 1. Deine Rolle in dieser Runde

Bitte arbeite mit Fabian die **Details** für Prime-Tage und stille Tage aus. Der Rahmen (Abschnitt 3) ist schon entschieden. Gesucht sind **konkrete Zahlen, Regeln und Texte**, **kein Programmcode**. Claude baut es danach ein und prüft die Zahlen im Spiel.

Bitte unterscheide klar:
- **Muss** (Kern)
- **Kann** (spätere Ausbaustufen)
- **Offene Fragen**, die Fabian entscheiden muss

#### Arbeitsteilung

**Deine Aufgabe (ChatGPT, mit Fabian):** Spielregeln, Zahlen und Texte, also *was* passieren soll (Aufgaben in Abschnitt 5).

**Claudes Aufgabe (danach, nach Fabians Freigabe), damit du dich darum nicht kümmern musst:**
- **Kalender umstellen:** Spieljahr auf 24 Tage (6 pro Jahreszeit). Die Einstellung gibt es im Spiel schon. Claude prüft, was sich dadurch mit ändert (neue Filme pro Spieltag, Alterung von Programmen und Personen, Jahres-Ereignisse, Spielstände).
- **Prime-Tage im Code festlegen:** welcher Spieltag welcher Prime-Tag bzw. stille Tag ist.
- **Zuschauerberechnung einbauen:** deine Feiertagskurven und Genre-Faktoren in die bestehende Berechnung einfügen und dabei Grenzen einhalten (kein Wert über 100 %).
- **Anzeige:** Primetime-Markierung im Programmplaner ab 8 Uhr, Name des Tages im Datumsfeld, Langtext im Tooltip der Uhr, Hilfetext, ggf. Ankündigung am Vortag.
- **Texte einbauen:** deine deutschen und englischen Texte in die Sprachdateien des Spiels.
- **KI anpassen:** deine KI-Regeln in das Verhalten der 3 Computer-Sender übersetzen.
- **Prüfen:** Testläufe über viele Spieltage (Absturz-Stresstest), Zahlen im Spiel nachmessen, Ergebnis an Fabian berichten. Wo deine Zahlen im Spiel zu stark oder zu schwach wirken, schlägt Claude Fabian Anpassungen vor.

Du musst also **keine technischen Details** klären und nichts zur Umsetzung schreiben. Wenn dir unklar ist, ob etwas technisch geht, schreib es einfach unter „Offene Fragen“. Claude beantwortet das dann.

### 2. Kurz zum Spiel

- Wirtschaftssimulation: 4 Fernsehsender (1 Mensch, 3 KI) in einem Hochhaus, Start 1985.
- Einnahmen fast nur aus **Werbung**. Werbeverträge verlangen eine **Mindestzuschauerzahl**. Mehr Zuschauer = mehr Geld, ohne dass es dafür eine Extra-Regel braucht.
- Die Zuschauerzahl hängt heute nur von **Uhrzeit** und **Wetter** ab (Tabelle in Abschnitt 4). Feiertage oder Wochentage gibt es nicht.
- **Jahreszeiten** wirken nur übers Wetter: Kälte, Regen und Wind bringen ein paar Prozent mehr Zuschauer, Hitze ein paar Prozent weniger.

### 3. Bereits entschieden (Fabian, 26.12.2026)

- Ein Spieljahr hat künftig **24 Tage** (6 pro Jahreszeit), also **genau 2 Spieltage pro Monat**. Das Jahr beginnt im Januar.
- **4 Prime-Tage** pro Jahr (= 1/6 der Tage), an denen man gezielt Geld verdienen kann:

| Spieltag | Monat | Prime-Tag |
|---|---|---|
| 8 | April | Ostermontag |
| 11 | Juni | Pfingsten **oder** 10 (Mai) Christi Himmelfahrt – Fabian entscheidet noch |
| 23 | Dezember | Weihnachten |
| 24 | Dezember | Silvester |

- **Keine** Prime-Tage: Neujahr, Karfreitag, Allerheiligen, Buß- und Bettag, Tag der Einheit.
- **Pfingsten** statt Himmelfahrt (Empfehlung Claude, Fabian bestätigt noch).
- **Anzeige im Programmplaner (Fabian):** Die Markierung „Primetime – hohe Zuschauermenge“ steht heute bei 19–23 Uhr. An Prime-Tagen beginnt sie schon um **8 Uhr**. Oben rechts im Planer steht ein kleines Datumsfeld („1. Tag“ / „Sonntag“). An Prime-Tagen steht dort statt des Wochentags der **Name des Tages**. Platz: nur ca. **11 Zeichen** (z. B. „Weihnachten“, „Ostermontag“). Im Tooltip der Uhr unten ist Platz für einen längeren Text.
- Prime-Tag: tagsüber deutlich mehr Zuschauer, die **Nacht bleibt wie gehabt**. Fabians Grundidee war „8 bis 24 Uhr Primezeit“; Claude empfiehlt eine **abgestufte Feiertagskurve** (siehe Abschnitt 5, Aufgabe 1), damit Werbeverträge nicht geschenkt sind.

### 4. Referenz: heutige Zuschauerkurve (aus dem Spielcode)

Anteil der Zielgruppe in Prozent, der zur jeweiligen Stunde fernsieht. Höchstwert im Spiel: **62 %**. Zuschläge müssen darauf achten, dass 100 % nicht überschritten werden.

| Uhr | Kinder | Jugendliche | Hausfrauen | Arbeitnehmer | Arbeitslose | Manager | Rentner |
|---|---|---|---|---|---|---|---|
| 0 | 2 | 6 | 16 | 11 | 21 | 19 | 23 |
| 1 | 0,5 | 4 | 7 | 7 | 15 | 9 | 13 |
| 2 | 0,2 | 1 | 4 | 4 | 10 | 3 | 8 |
| 3 | 0,1 | 1 | 3 | 3 | 7 | 2 | 5 |
| 4 | 0,1 | 0,5 | 2 | 3 | 4 | 1 | 3 |
| 5 | 0,2 | 1 | 2 | 4 | 3 | 3 | 3 |
| 6 | 1 | 2 | 3 | 6 | 3 | 5 | 4 |
| 7 | 4 | 7 | 6 | 8 | 4 | 8 | 5 |
| 8 | 5 | 2 | 8 | 5 | 7 | 11 | 8 |
| 9 | 6 | 2 | 9 | 3 | 12 | 7 | 10 |
| 10 | 5 | 2 | 9 | 3 | 14 | 3 | 11 |
| 11 | 5 | 3 | 9 | 4 | 15 | 4 | 12 |
| 12 | 7 | 9 | 11 | 8 | 15 | 8 | 13 |
| 13 | 8 | 12 | 14 | 7 | 24 | 6 | 19 |
| 14 | 10 | 13 | 15 | 6 | 31 | 2 | 21 |
| 15 | 11 | 14 | 16 | 6 | 29 | 2 | 22 |
| 16 | 11 | 15 | 21 | 6 | 35 | 2 | 24 |
| 17 | 12 | 16 | 22 | 11 | 36 | 3 | 25 |
| 18 | 16 | 21 | 24 | 18 | 39 | 5 | 34 |
| 19 | 24 | 33 | 28 | 28 | 46 | 12 | 49 |
| 20 | 16 | 36 | 33 | 37 | 56 | 23 | 60 |
| 21 | 11 | 32 | 31 | 36 | 53 | 25 | 62 |
| 22 | 5 | 23 | 30 | 30 | 46 | 35 | 49 |
| 23 | 3 | 14 | 24 | 20 | 34 | 33 | 35 |

### 5. Deine Aufgaben

1. **Feiertagskurve:** Für jeden der 4 Prime-Tage eine Kurve für **8–23 Uhr** vorschlagen, als **Faktor je Stunde** (z. B. „10 Uhr ×2,0“) oder als neue Prozentwerte je Zielgruppe. Hinweise:
   - Arbeitnehmer und Kinder haben frei → tagsüber besonders stark ansteigend.
   - Besonderheiten je Tag sind erwünscht, z. B. Silvester: Vorabend stark (Klassiker wie „Dinner for One“), nach 22 Uhr weniger (Partys); Weihnachten: nachmittags Familienprogramm.
   - Kein Wert über 100 %, und die Abendwerte sollten nur moderat steigen (Claudes Vorschlag: +10–15 %).
2. **Genre-Vorlieben je Prime-Tag:** Welche Genres wirken an welchem Tag stärker oder schwächer (Faktor, z. B. Familie ×1,3 an Weihnachten)? Genres im Spiel: Abenteuer, Action, Trickfilm, Krimi, Komödie, Dokumentation, Drama, Erotik, Familie, Fantasy, Historisch, Horror, Monumental, Mystery, Liebesfilm, SciFi, Thriller, Western, Show (Musikshow, Polittalk, Spielshow, Talkshow), Event (Politik, Sport, Showbiz, Musik und Gesang), Reportage (Boulevard).
3. **Stille Tage (optional, Fabian entscheidet):** Karfreitag (Tag 7), Allerheiligen (Tag 21), Buß- und Bettag (Tag 22) **ohne** Zuschauerbonus, aber mit Genre-Verschiebung (Komödie, Erotik, Show schwächer; Drama, Doku, Musik stärker)? Ja/nein und wenn ja, welche Faktoren.
4. **Ankündigung für den Spieler:** Planer-Markierung und Datumsfeld sind entschieden (Abschnitt 3). Zusätzlich gewünscht? z. B. Hinweis am Vortag oder eine Nachricht. Bitte **fertige Texte auf Deutsch und Englisch** liefern:
   - **Kurzname** je Prime-Tag (höchstens 11 Zeichen, fürs Datumsfeld)
   - **Langtext** je Prime-Tag für den Tooltip der Uhr (1 Satz, z. B. „Weihnachten – Feiertag mit hoher Zuschauermenge ab 8 Uhr“)
   - **Hinweistext** (falls Ankündigung am Vortag) und ein kurzer **Hilfetext** (3–4 Sätze) für die Ingame-Hilfe
5. **Fairness KI:** Die 3 KI-Sender sollen Prime-Tage ebenfalls nutzen (sonst wird es zu leicht). Bitte in einfachen Regeln beschreiben, was die KI an einem Prime-Tag anders machen soll (z. B. beste Filme aufheben, passende Genres bevorzugen).
6. **Kann-Ideen** (kurz, nur auflisten): z. B. höhere Werbepreise an Prime-Tagen, Verbindung zu Anlass-Programmen (EXT-006), Deko im Haus passend zum Spieldatum.

### 6. Grenzen

- Kein Programmcode. Zahlen sind Vorschläge; Claude prüft sie im Spiel, Fabian entscheidet.
- Zurückhaltend bleiben: 4 Prime-Tage sollen Höhepunkte sein, keine Gelddruckmaschine.
- Keine echten Markennamen oder Personen in Texten.

### 7. Antwortformat (bitte genau so, damit Claude es direkt übernehmen kann)

```
# EXT-013 Ergebnis (ChatGPT + Fabian, Datum)
## Entscheidungen Fabian
- Pfingsten oder Himmelfahrt: …
- Stille Tage: ja/nein
## 1. Feiertagskurven
### Ostermontag
| Uhr | Faktor (oder Werte je Zielgruppe) |
…
## 2. Genre-Faktoren
| Tag | Genre | Faktor |
…
## 3. Stille Tage
…
## 4. Texte
| Schlüssel | Deutsch | Englisch |
…
## 5. KI-Regeln
- …
## 6. Kann-Ideen
- …
## Offene Fragen
- …
```

## Anhang D: Konzept EXT-014 bis EXT-016: Charakter, Sender und Forschung

**Stand:** 26.12.2026  
**Version:** 0.1 – ausführliche Ideensammlung  
**Von:** Fabian (Projektleiter) und ChatGPT (Game Design) → Claude (technischer Hauptentwickler)  
**Status:** Zur Aufnahme in die Projektakte; **keine Implementierungs- oder Balancingfreigabe.**

### 0. Auftrag an Claude

Bitte ergänze die bestehende Erweiterungsübersicht, das FEATURE_BACKLOG und das fortlaufende PROTOKOLL um die folgenden drei Konzepte. Die bisherigen EXT-001 bis EXT-013 behalten unverändert ihre Nummern und Inhalte. Die Nummern EXT-014 bis EXT-016 sind vorgeschlagen; falls sie inzwischen belegt sind, bitte die nächste freie Nummer verwenden und Fabian informieren.

Es geht zunächst ausschließlich um die Dokumentation der Ideen. Keine Änderungen am Spielquellcode, keine Grafikerstellung und keine neuen Spielwerte aktivieren. Vorhandene Fehlerkorrekturen und die Stabilisierung haben Vorrang. Die endgültige Ausarbeitung erfolgt pro Thema zwischen Fabian und ChatGPT; Claude prüft anschließend die technische Machbarkeit und setzt freigegebene Spezifikationen um.

#### Übersicht

| ID | Thema | Ziel | Status |
|---|---|---|---|
| EXT-014 | Charakterentwicklung | Persönliche Erfahrung und erlernbare Fähigkeiten | Konzeptidee |
| EXT-015 | Senderentwicklung | Erfahrung des Senders, wirtschaftliche und programmliche Spezialisierung | Konzeptidee |
| EXT-016 | Forschung & Innovation | Langfristige Entwicklung durch finanzierte Forschung | Konzeptidee |

#### Gemeinsames Grundprinzip

- **Charakter:** erhält Erfahrung durch persönliche Tätigkeiten und erfolgreich ausgeführte Arbeit.
- **Sender:** erhält eigene Erfahrung durch vollständige Ausstrahlungen, Programmleistung, Werbung und Auszeichnungen.
- **Forschung:** erhält Innovationspunkte (IP) durch tägliche finanzielle Investitionen; keine Umwandlung von EXP in IP vorgesehen.
- Für Charakter und Sender ist jeweils **Level 30 als Höchstlevel** vorgesehen (Fabians aktueller Vorschlag).
- Die Systeme sollen separat geführt werden, dürfen sich aber sinnvoll ergänzen.
- Vorgeschlagen wird ein System aus erlernbaren Fähigkeiten und Fertigkeitspunkten, nicht automatisch ein pauschaler Leistungsbonus bei jedem Levelaufstieg.
- Minimalistischer Bedienaufwand, strategische Tiefe und nachvollziehbare Regeln.
- Alle Beispielwerte von ChatGPT sind ausdrücklich Diskussionsgrundlagen und keine freigegebenen Spielwerte.
- Anknüpfung an EXT-011 (Berufserfahrung der Darsteller): Die hier beschriebene Charakter-EXP betrifft den vom Spieler gesteuerten Senderchef, nicht Schauspieler, Moderatoren, Regisseure oder andere Personen in der Produktionsbesetzung.

---

## EXT-014 – Charakterlevel und Charakterfähigkeiten

### 1. Grundidee (Fabian)

Der vom Spieler gesteuerte Charakter sammelt persönliche Berufserfahrung durch seine Tätigkeiten im Fernsehturm. Die Erfahrung steht für die erfolgreiche Ausführung seiner Arbeit und nicht primär für den kommerziellen Erfolg des Senders. Auch ein wenig erfolgreicher Film kann persönliche EXP bringen, sofern er ordnungsgemäß eingeplant und ausgestrahlt wurde.

Die Fähigkeiten sollen Vorteile beim Bewegen durch das Gebäude, Einkaufen, Verhandeln, Organisieren von Produktionen, im Umgang mit Betty sowie bei Werbung und Senderimage ermöglichen.

### 2. EXP-Quellen

Die Tätigkeiten stammen aus Fabians Ideensammlung. Die Zahlen in den beiden rechten Spalten sind vorläufige Vorschläge von ChatGPT.

| Tätigkeit | Zeitpunkt der Vergabe | Basis-EXP (Testwert) | Zusätzlicher Bonus (Testwert) |
|---|---|---:|---|
| Film/Serie beim Händler kaufen | Erfolgreicher Kauf | 5 | – |
| Auktion gewinnen | Erfolgreicher Zuschlag/Kauf | 5 | – |
| Programm einplanen | Erst nach vollständiger Ausstrahlung | 10 | – |
| Werbeauftrag erfolgreich erfüllen | Vollständiger Vertragsabschluss | 20 | – |
| Eigenes Drehbuch schreiben | Fertigstellung eines Drehbuchs (EXT-001) | 25 | – |
| Drehbuch besetzen | Erstmalig vollständig abgeschlossene Besetzung | 10 | – |
| Drehauftrag im Studio starten | Tatsächlicher Produktionsbeginn | 10 | – |
| Studioaufnahme fertigstellen | Erfolgreicher Produktionsabschluss | 30 | Kein Qualitätsbonus; Standard-EXP |
| Nachrichten zusammenstellen | Nach erfolgreicher Ausstrahlung | 10 | +0 bis 15 für gute redaktionelle Arbeit |
| Betty ein Geschenk überreichen | Geschenk wird positiv angenommen | 20 | – |
| Sammy gewinnen | Pro tatsächlich gewonnener Auszeichnung | 150 | – |

#### Abgrenzung bei der Nachrichten-EXP

Der Charakter erhält einen Bonus für die Qualität der Nachrichtenredaktion, insbesondere Aktualität, Zusammensetzung und Anordnung der Meldungen sowie ihre Eignung für das Publikum. Nicht die reine absolute Zuschauerzahl ist der Bewertungsmaßstab; diese gehört zur Sender-EXP.

Vorhandene Gewichtung der Nachrichtenplätze laut Claude: Platz 1 = 45 %, Platz 2 = 35 %, Platz 3 = 20 %. Claude soll später prüfen, welche bereits berechneten Qualitäts-, Aktualitäts- und Anziehungswerte wiederverwendbar sind. Keine neue Nachrichtenformel ohne Freigabe. Ob die Eignung für das Publikum aus einer vorhandenen redaktionellen Bewertung abgeleitet oder gesondert berechnet werden soll, ist offen.

#### Sammy

Jeder einzelne gewonnene Sammy löst eine einmalige EXP-Gutschrift beim Charakter und beim Sender aus. Das bedeutet NICHT, dass nur der erste Sammy im gesamten Spiel Erfahrung bringt. Jeder weitere legitime Gewinn wird erneut belohnt. Keine doppelte Gutschrift durch erneutes Öffnen des Preisfensters, Laden eines Spielstands oder wiederholtes Auslösen desselben Ereignisses.

#### Vermeidung von künstlichem EXP-Farming (ChatGPT-Vorschlag)

- Nicht für bloßes Klicken, Verschieben oder erneutes Platzieren eines Programms belohnen.
- Ein mehrteiliger Film soll beim vollständigen Abschluss der Ausstrahlung einmal zählen, nicht für jeden Sendeblock.
- Serienepisoden können jeweils als eigenständige vollständige Ausstrahlung zählen; die genaue Gewichtung einer Serie bleibt offen.
- Änderungen an der Besetzung sollen nicht mehrfach EXP für dieselbe fertiggestellte Aufgabe auslösen.
- Erfolgreiche legitime Wiederholungen bleiben belohnbar. Die Regel soll nicht gewöhnliches Spielen erschweren.
- Die Vergabe soll auch bei Speichern/Laden, Programmänderung, Produktionsabbruch und Übernahme alter Spielstände konsistent sein.

### 3. Vorgeschlagene persönliche Fähigkeiten (Fabians Ideen)

Die Werte 5 % und 10 % sind der gewünschte Größenordnungsbereich. Eine mögliche Aufteilung in Rang I und II ist ein eigener Vorschlag, noch nicht beschlossen.

| Fähigkeit (Arbeitsname) | Rang I (Vorschlag) | Rang II (Vorschlag) | Wirkung |
|---|---:|---:|---|
| Laufgeschwindigkeit / Flinker Fuß | +5 % | +10 % | Charakter läuft schneller |
| Feilschen | −5 % | −10 % | Günstigere Filme beim Händler, Auktionen, Maklergeschäfte und Geschenke für Betty |
| Studiovertreter | −5 % | −10 % | Niedrigere Drehkosten |
| Studioveteran | −5 % | −10 % | Kürzere Drehzeit |
| Charmeur | +5 % | +10 % | Mehr positive Wertung bei Betty |
| PR-Liebling | +5 % | +10 % | Höhere Werbeeinnahmen |
| Gesicht des Senders | +5 % | +10 % | Zusätzlicher positiver Imagegewinn |
| Fahrstuhl-Priorisierung / Fahrstuhl-VIP | – | – | Sonderfähigkeit, siehe unten |

#### Details

- **Feilschen:** genaue Reichweite des Maklerrabatts (z. B. Miete oder Kauf) und Berechnung bei Auktionen noch klären. Der Rabatt darf nicht das Bietverfahren oder die Eigentumsübertragung fehlerhaft verändern. Ob alle Preisarten gleichermaßen reduziert werden, bleibt offen.
- **Studiovertreter:** soll Kosten der tatsächlichen Dreharbeiten reduzieren; genaue betroffene Kostenpositionen offen.
- **Studioveteran:** soll die reale Produktionsdauer verkürzen; Mindestdauer und Rundung sind technisch zu prüfen.
- **Charmeur:** verstärkt positive Reaktionen auf Geschenke, nicht automatisch negative.
- **Gesicht des Senders:** Bonus auf ImageGEWINN, nicht auf den gesamten vorhandenen Imagestand.
- Außer bei ausdrücklich anders definierten Werten sind die 5–10 % zunächst als relative Änderung zu diskutieren.

#### Fahrstuhl-Priorisierung (Fabians ausdrückliche Idee)

Als letzte beziehungsweise besonders späte Charakterfähigkeit soll der Spieler eine VIP-Priorität für den Fahrstuhl erhalten.

1. Spieler fordert den Fahrstuhl an.
2. Bestehende Fahrstuhlaufträge werden nach hinten priorisiert, unabhängig davon, welche anderen Charaktere sich bereits an Bord befinden.
3. Der Fahrstuhl fährt den Spieler auf direktem Weg an und nimmt ihn auf.
4. Der Spieler wird direkt zu seinem gewünschten Zielstockwerk gebracht.
5. Anschließend bearbeitet der Fahrstuhl seine zuvor zurückgestellten Aufträge weiter.

Der Spieler erhält damit tatsächlich Vorrang, nicht nur einen kleinen Geschwindigkeitsbonus. Technisch sind Sonderfälle zu prüfen: bereits laufender Transport, mehrere Anforderungen, gespeicherte Ziele, Abbruch, Duell mit KI-Fähigkeiten und Vermeidung dauerhaft blockierter Fahrgäste. Die genaue Wirkung auf Wartezeiten anderer Figuren ist noch nicht freigegeben.

### 4. Fähigkeitenbaum

Fabian erwägt eine Verzweigung, vor allem bei Studiovertreter und Studioveteran. Es ist nicht entschieden, ob eine echte Entweder-oder-Entscheidung vorliegt oder ob beide Fähigkeiten erlernt werden dürfen.

ChatGPT-Vorschlag:
- Beide Wege grundsätzlich ermöglichen, aber durch begrenzte Fertigkeitspunkte eine Spezialisierung fördern.
- Reihenfolge als Diskussionsmodell: Laufgeschwindigkeit → Feilschen → verzweigte Studiofähigkeiten → Charmeur/PR-Liebling → Gesicht des Senders → Fahrstuhl-VIP.
- Dieser Baum ist ausdrücklich kein verbindlicher Freischaltplan; insbesondere Voraussetzungen für die Zusammenführung der Zweige bleiben offen.

### 5. Offene Entscheidungen EXT-014

- Erfahrungsmengen, Levelkurve, Fertigkeitspunkte und Rangkosten
- Freischaltlevel einzelner Fähigkeiten
- Entweder-oder-Zweige oder freie Kombination
- Lernreihenfolge und ggf. Zurücksetzen der Punkte
- Übertragung persönlicher Fähigkeiten auf KI-Senderchefs
- Darstellung von Charakterlevel, EXP-Balken und Fähigkeiten
- Genaue Berechnung des Nachrichtenbonus
- Regeln gegen mehrfach ausgelöste EXP-Ereignisse und für alte Spielstände

---

## EXT-015 – Senderlevel und Senderfähigkeiten

### 1. Grundidee (Fabian)

Der Fernsehsender sammelt eigene Erfahrung durch seinen tatsächlichen Sendebetrieb, erfolgreich erfüllte Werbeverträge, Nachrichten und wiederkehrende Auszeichnungen. Er entwickelt sich zu einem bekannteren, leistungsfähigeren und/oder stärker spezialisierten Medienunternehmen.

Die Sender-EXP sind von der Charakter-EXP unabhängig. Ein Ereignis kann jedoch beide Systeme rechtmäßig belohnen.

### 2. Definition einer erfolgreichen Ausstrahlung

Fabian stellte die Frage, ob ein Programm bereits erfolgreich ist, solange der Sender nicht ausfällt.

ChatGPT-Vorschlag:
1. **Fehlgeschlagen:** Ausstrahlung abgebrochen, ausgefallen oder nicht vollständig erfolgt → keine Abschluss-EXP.
2. **Erfolgreich durchgeführt:** reguläres Programm vollständig ausgestrahlt → Basis-EXP, auch bei schlechter Quote.
3. **Publikumserfolg:** vollständige Ausstrahlung mit hoher Zuschauerquote → Basis-EXP plus Quotenbonus.

Normale Werbe- und Nachrichtenunterbrechungen gelten nicht als Fehler, sofern das Programm danach ordnungsgemäß weiterläuft. Was bei kurzen technischen Ausfällen oder teilweise ausgestrahlten Programmen passiert, ist offen. Automatisch erzeugtes Notfallprogramm sollte keinen gleichwertigen EXP-Erfolg darstellen (Vorschlag, um absichtliche Leerlauf-Farms zu vermeiden).

### 3. EXP-Quellen

| Ereignis | Basis-EXP (Testwert) | Möglicher Bonus (Testwert) |
|---|---:|---:|
| Film vollständig ausgestrahlt | 15 | +0 bis 30 |
| Serienfolge vollständig ausgestrahlt | 15 | +0 bis 30 |
| Livesendung vollständig ausgestrahlt | 15 | +0 bis 30 |
| Nachrichtensendung ausgestrahlt | 5 | +0 bis 15 |
| Werbeauftrag vollständig erfüllt | 30 | – |
| Sammy gewonnen | 250 | – |

Die Zahlen sind Vorschläge von ChatGPT. Keine endgültigen Schwellen oder Werte.

#### Quotenbonus

Fabian möchte den Sender für hohe Quoten belohnen. ChatGPT schlägt vor, den Bonus zur erreichbaren tatsächlichen Zuschauerzahl in Beziehung zu setzen, damit kleine Sender nicht allein wegen ihrer geringeren technischen Reichweite kaum leveln können.

Vereinfachtes Beispiel: Basis-EXP eines Films = 15, Bonusmaximum = 30; bei einer noch zu definierenden relativen Erfolgsquote von 60 % ergeben sich 15 + 18 = 33 EXP.

Welche Quote bzw. Bezugsgröße der Code tatsächlich liefert (Marktanteil, Reichweite, Zuschauerpotenzial, Konkurrenz oder relative Auslastung), muss Claude prüfen. Der Umgang mit fiktiven Zusatzquoten aus späteren Fähigkeiten ist ausdrücklich offen. Keine Verwechslung zwischen Marktanteil und Zuschaueranteil an der Bevölkerung.

Auch bei Nachrichten erhält der Sender den Zuschauer-/Beliebtheitsbonus, während der Charakter für die redaktionelle Arbeit belohnt wird.

### 4. Vorgeschlagene Senderfähigkeiten (Fabians Ideen)

Die Prozentwerte sind gewünschte Größenordnungen; Rangsystem und Freischaltbedingungen sind offen.

#### 4.1 Beliebter Sender
- 5–10 % geringerer Imageverlust.
- 5–10 % höhere Werbeeinnahmen.
- Wirkt auf die jeweiligen Änderungen/Einnahmen, nicht pauschal auf den vorhandenen Imagestand.

#### 4.2 Trendy
- 5–10 % zusätzliche fiktive Einschaltquote.
- Die effektive Quotenwertung darf nach Fabians Idee auch über 100 % steigen.
- Keine Zuschauer werden deswegen den konkurrierenden Sendern abgezogen.
- Der Zusatz wird als über das normale System hinausgehende Reichweite erklärt (z. B. internationale Aufmerksamkeit).
- Die echte lokale Verteilung und die effektive Bonuswertung müssen getrennt betrachtet werden.
- Ob der Bonus relativ oder in Prozentpunkten wirkt, sowie welche Systeme ihn nutzen, ist noch offen.

#### 4.3 International bekannt
- 5–10 % zusätzliche fiktive Zuschauer außerhalb des eigentlichen Sendegebiets.
- Hier geht es ausdrücklich um zusätzliche absolute Zuschauer, nicht lediglich eine höhere angezeigte Prozentquote.
- Keine Umverteilung von Zuschauern der Konkurrenz.
- Berechnungsbasis, Geltung für Werbeziele und Statistiken sind noch festzulegen.

**Abgrenzung:** Trendy verändert nach dem vorgeschlagenen Modell die effektive Quotenwertung; International bekannt erhöht die absolute Zuschauerzahl. Ob beide Effekte gekoppelt werden oder auf unterschiedliche Auswertungen wirken, muss noch besprochen werden. Die reale Verteilung darf dabei nicht versehentlich über 100 % geraten; eine Bonuskennzahl über 100 % ist von einem echten Marktanteil zu unterscheiden.

#### 4.4 Nachrichtensender
- 5–10 % höherer Bonus, den Nachrichten für das Folgeprogramm erzeugen.
- Bei Ausfall bzw. Zerstörung des Nachrichtenstudios durch Duban oder vollständig veralteten/abgelaufenen Nachrichten sollen trotzdem fiktive Ersatznachrichten mit 10 % Wertung gezeigt werden.
- Genaue Anwendung des 10-%-Ersatzwertes, ausgelöste Bedingungen und Behandlung einzelner leerer Plätze sind noch zu definieren.
- Die bestehende Brückenfunktion der Nachrichten soll erhalten bleiben.

#### 4.5 Live-Spezialist
- Für Live-Formate jeweils **+5 bis +10 Prozentpunkte** auf Tempo, Kritik und Zuschauerwertung.
- Es sollen absolute Punkte addiert werden, keine Multiplikation des bereits vorhandenen Werts.
- Beispiel bei 30 % Kritik: +10 Prozentpunkte = 40 %, nicht 33 %.
- ChatGPT schlägt vor, die wirksamen Werte zu modifizieren, ohne die permanenten Datenbankwerte bei jeder Ausstrahlung erneut zu erhöhen. Ob eine Obergrenze von 100 % gilt und ob die Boni bei Produktion oder Ausstrahlung angewendet werden, bleibt offen.

#### 4.6 Werbegenie
- 5–10 % geringere erforderliche Zuschauerzahl pro Werbeausstrahlung.
- Erhöhter Bonus, wenn ein Film im Programmplan mittels Eigenwerbung vorab angekündigt wird; genaue Stärke noch offen.
- 5–10 % höhere Einnahmen durch Dauerwerbesendungen und Sendungen, die selbst Geld einbringen (beispielsweise TED am Morgen).
- Die tatsächliche Vertragsanforderung, Anzeige und Prüfung müssen konsistent bleiben; bereits laufende Verträge sind ein Sonderfall.

#### 4.7 Notfallplan
Späte bzw. letzte Senderfähigkeit.

Wenn im laufenden Programm kein regulärer Film bzw. kein reguläres Programm läuft, wird automatisch ein fiktives Ersatzprogramm dargestellt und berechnet, mit jeweils:
- Aktualität: 10 %
- Zuschauerwertung: 10 %
- Tempo: 10 %
- Kritik: 10 %

Der Zweck ist die Vermeidung eines vollständig leeren Sendebetriebs, nicht die Erzeugung eines gleichwertigen Ersatzes für gekaufte Lizenzen. Die vier Werte sind Fabians konkrete Idee (10 % auf den jeweiligen Wertungen, nicht 10 % reale Quote).

Offen: Auslösung bei technischer Störung, bei bewussten Lücken, bei abgebrochenen Programmen oder nur ausgewählten Fällen; Werbung, Zuschauerfluss, Image, Kosten, Erfahrung, Besitz einer Lizenz und grafische Darstellung. Keine Überschreibung gültiger regulärer Programme.

### 5. Wechselwirkungen und Balancing

| Kombination | Erwartete Wirkung |
|---|---|
| PR-Liebling + Beliebter Sender | Verstärkte Werbeeinnahmen |
| Gesicht des Senders + Beliebter Sender | Mehr Imagegewinn und geringerer Imageverlust |
| Studiovertreter + Live-Spezialist | Günstigere und hochwertigere Live-Produktionen |
| Studioveteran + Live-Spezialist | Schnellere Produktionen und höhere Live-Wertungen |
| PR-Liebling + Werbegenie | Geringere Werbeziele bei höheren Erlösen |
| Trendy + International bekannt | Kombination aus zusätzlicher Quotenwertung und Zusatzpublikum |

Synergien sind erwünscht, aber Addition oder Multiplikation, Obergrenzen und Rückkopplungen sind vor der Freigabe zu prüfen. Wichtig: Fähigkeiten, die Einkommen erhöhen und zusätzliche EXP beschleunigen, können zu einer starken selbstverstärkenden Entwicklung führen. Dasselbe gilt in Verbindung mit Prime-Tagen, Pay-TV/VoD und Kultmechaniken.

### 6. Offene Entscheidungen EXT-015

- Bezugsgröße des Zuschauerbonus, Rangsystem und Fertigkeitspunkte
- Vergabe für Serien, Wiederholungen und Notfallprogramme
- Freischaltlevel und Verzweigungen des Sender-Fähigkeitenbaums
- Reale vs. fiktive Quote, Anrechnung bei Werbung, EXP und Statistiken
- Wirkungsgrenzen für Live-Spezialist, Nachrichten- und Werbegenie
- Anwendbarkeit für KI-Sender: gleiche Regeln, vereinfachte KI-Fähigkeitenauswahl oder andere Lösung
- Darstellung und Speicherung von Senderlevel und Fähigkeiten

---

## Gemeinsame EXP- und Levelkurve (EXT-014/015)

**Fabians aktuelle Zielgröße:** Charakter und Sender jeweils maximal Level 30.

ChatGPT hat eine exponentiell ansteigende Kurve als Testmodell vorgeschlagen, damit frühe Aufstiege rasch gelingen und die späteren Level einen langfristigen Mehrwert bieten:

- Startlevel 1 (Vorschlag).
- Erster Aufstieg: 200 EXP (Vorschlag).
- Jeder folgende Aufstieg benötigt 12 % mehr EXP als der vorherige (Vorschlag).
- Rundung auf 5 EXP als mögliche Darstellungsvereinfachung.
- Die Kurve ist getrennt für Charakter und Sender zu kalibrieren. Identische Höchstlevel bedeuten nicht identische EXP-Bedingungen.
- Bei 29 Aufstiegen und bislang nur 15 möglichen Charakterrängen (7 Fähigkeiten mit je zwei Rängen plus Fahrstuhl-VIP) würde ein Punkt pro Level bei Kosten von einem Punkt je Rang alle Fähigkeiten zu früh erreichbar machen. Punktvergabe, Rangkosten und Spezialisierung müssen gemeinsam geplant werden.
- Keine endgültigen Schwellen, bevor EXP pro durchschnittlichem Spieltag gemessen wurden.
- Level-30-Zielzeit noch offen: in welchem Abschnitt des Spiels soll die höchste Stufe ungefähr erreicht werden?
- Kein Zurücksetzen der Charakter- oder Senderentwicklung bei gewöhnlichem Laden/Speichern.

### Einfluss des neuen Kalenders (EXT-013)

Im neuen Kalender sind 24 statt 12 Spieltage pro Spieljahr vorgesehen. Bei unveränderten EXP-Ereignissen und täglichen IP-Erträgen könnte damit in einem Spieljahr ungefähr doppelt so viel Entwicklung stattfinden wie zuvor, wenn Anzahl und Ablauf der täglichen Ereignisse vergleichbar bleiben.

Die Progression ist deshalb anhand normaler Spieltage, Prime-Tage und langfristiger Spieljahre zu kalibrieren. Alte Spielstände können ggf. weiterhin einen anderen Kalender verwenden. Keine pauschale Halbierung/Verdopplung von EXP oder IP ohne Messung und Freigabe.

---

## EXT-016 – Forschung und Innovation

### 1. Grundidee (Fabian)

Neben Charakter- und Senderentwicklung soll ein eigenes Forschungssystem implementiert werden. Als Standort bietet sich das vorhandene Archiv an, das eine zusätzliche strategische Funktion erhalten würde. Kein neuer Raum ist zwingend vorgesehen.

Der Spieler wählt einen Forschungsstrang bzw. ein Forschungsgebiet und eine konkrete Forschung aus. Für diese legt er den finanziellen Investitionsgrad pro Spieltag fest. Aus der Investition entstehen Innovationspunkte (IP), die zum Abschluss eines Forschungsprojekts benötigt werden.

Zufällige Ereignisse können den Fortschritt erhöhen (Durchbruch) oder vermindern (Unfall, Rückschlag). Die prozentuale Änderung bezieht sich ausdrücklich auf die **gesamten für das ausgewählte Projekt erforderlichen IP**, nicht auf den bisher erreichten Fortschritt.

Die konkreten Forschungsinhalte sind noch nicht festgelegt. Fabian möchte diese später weiter ausarbeiten.

### 2. Möglicher Spielablauf

1. Archiv aufsuchen und Forschungsbereich öffnen.
2. Forschungsgebiet bzw. Forschungsstrang auswählen.
3. Konkretes Forschungsprojekt mit Zielwert in IP auswählen.
4. Investitionsgrad pro Spieltag bestimmen.
5. Tägliche Kosten werden berechnet und Innovationspunkte erzeugt.
6. Gegebenenfalls tritt ein zufälliges Forschungsereignis ein.
7. Bei Erreichen der benötigten IP wird das Projekt abgeschlossen.
8. Das Forschungsergebnis bzw. die damit verbundene Technik, Funktion oder Verbesserung wird freigeschaltet.
9. Ein neues Projekt kann gewählt werden.

ChatGPT-Vorschlag: Fortschritt bei einer Pause oder Investitionsänderung erhalten. Ob mehrere Projekte gleichzeitig möglich sind, IP projektbezogen gespeichert werden, Projekte abgebrochen oder überschüssige IP übertragen werden können, ist offen.

### 3. Investitionsgrade (reines Testmodell von ChatGPT)

| Investitionsgrad | Kosten/Spieltag (Spielgeld) | IP/Spieltag | Kosten je IP |
|---|---:|---:|---:|
| Pausiert | 0 | 0 | – |
| Minimal | 5.000 | 5 | 1.000 |
| Niedrig | 12.000 | 10 | 1.200 |
| Mittel | 30.000 | 20 | 1.500 |
| Hoch | 70.000 | 40 | 1.750 |
| Maximum | 160.000 | 80 | 2.000 |

Die vorgeschlagene Kurve hat abnehmenden Grenznutzen: Eine hohe Investition spart Forschungszeit, ist aber pro IP teurer. Kleine Sender könnten Forschung langsam und wirtschaftlicher betreiben. Sämtliche Werte sind frei gewählte Beispielwerte, nicht aus TVTower gemessen und nicht freigegeben.

Beispiel für ein Forschungsziel von 1.000 IP (ohne Zufallsereignisse): Minimal 200 Spieltage; Mittel 50; Maximum 13 volle Spieltage bei täglicher Abrechnung. Behandlung der letzten Teilmenge bzw. Überschuss-IP ist noch offen.

### 4. Forschungsereignisse (Fabians Grundregel, ChatGPT-Beispiele)

Bei 1.000 benötigten IP bedeutet ein Durchbruch von +15 % genau +150 IP, auch wenn erst 200 IP gesammelt wurden. Ein Unfall von −10 % bedeutet −100 IP.

| Ereignis (Arbeitsname) | Beispielwirkung bezogen auf Gesamtziel |
|---|---:|
| Kleiner Erkenntnisgewinn | +2 bis +5 % |
| Erfolgreiche Versuchsreihe | +5 bis +10 % |
| Wissenschaftlicher Durchbruch | +10 bis +20 % |
| Geniale Eingebung | +20 bis +30 % |
| Fehlerhafte Berechnung | −2 bis −5 % |
| Forschungsrückschlag | −5 bis −10 % |
| Technischer Unfall | −10 bis −20 % |
| Schwerer Datenverlust | −20 bis −30 % |

ChatGPT-Vorschlag: Fortschritt auf mindestens 0 und höchstens den Zielwert begrenzen. Ein abgeschlossenes Projekt wird durch spätere Ereignisse nicht wieder verloren.

Offen bleiben insbesondere die Auslöseschwelle, der Prüfzeitpunkt und die Wahrscheinlichkeit, ob der Investitionsgrad Risiken bzw. Chancen verändert, ob Ereignisse nur bei aktiver Forschung eintreten und ob negative Ereignisse zusätzliche Kosten verursachen. Die Beispielbereiche sind keine endgültigen Regeln.

### 5. Mögliche Forschungsgebiete (unverbindlicher Ideenpool von ChatGPT)

| Gebiet | Mögliche spätere Themen |
|---|---|
| Sendetechnologie | Antennen, Kabel, Satelliten und Übertragung |
| Produktionstechnologie | Studio, Aufnahmeverfahren, Spezialeffekte |
| Marktforschung | Zielgruppen, Trends und Zuschauerverhalten |
| Werbeforschung | Werbewirkung und Vermarktung |
| Nachrichtentechnologie | Recherche und Informationsverarbeitung |
| Digitale Medien | Pay-TV, Verschlüsselung, VoD |
| Archivwissenschaft | Filmerhaltung und Klassiker |
| Betriebssicherheit | Schutz vor Ausfällen und Sabotage |

#### Mögliche Verbindungen zu bestehenden Erweiterungen

- EXT-001 Drehbuchautorenbüro: kreative Produktionstechniken.
- EXT-004 Pay-TV/VoD: Verschlüsselung und digitale Medienverarbeitung; historische Freischaltung bleibt zu berücksichtigen.
- EXT-005 Kultstatus: Filmrestaurierung.
- EXT-006 Anlassprogramme und EXT-013 Prime-Tage: saisonale Marktforschung.
- EXT-011 Darstellerentwicklung: mögliche ergänzende Produktionsforschung, aber kein Ersatz für die individuelle Berufserfahrung.

Die Beispiele sind keine beauftragten Forschungsprojekte. Forschung soll langfristig nicht bloß dieselben Prozentboni wie Charakter- und Senderfähigkeiten wiederholen, sondern nach Möglichkeit auch neue Technologien oder Funktionen erschließen.

### 6. Raum und Bedienung

**Bevorzugte Raumidee:** Forschung im vorhandenen Archiv. Ob dies über ein neues interaktives Objekt, einen zusätzlichen Bereich oder eine vorhandene Bedienstruktur geschieht, ist offen.

Möglicher minimaler Forschungsbildschirm:
- Auswahl des Forschungsgebiets und der konkreten Forschung
- Kurzbeschreibung der erwarteten Wirkung
- Benötigte und bisher erreichte IP mit Fortschrittsbalken
- Täglicher Investitionsgrad, Kosten und IP-Zuwachs
- Geschätzte verbleibende Zeit (ohne Zufallsereignisse)
- Letztes Forschungsereignis
- Abgeschlossene Forschungen / Freischaltungen

Grafiken und genaue Oberfläche erst nach technischer Spezifikation durch Claude und anschließender visueller Abstimmung mit Fabian und ChatGPT.

### 7. Offene Entscheidungen EXT-016

- Konkrete Forschungsstränge, Forschungsprojekte und Abhängigkeiten
- Ein oder mehrere gleichzeitig laufende Projekte
- Projektbezogene oder allgemein verfügbare IP
- Permanente Ergebnisse oder teilweise laufende Folgekosten
- Investitionsstufen, Forschungskosten und Dauer
- Zahlungsunfähigkeit, Pause, Abbruch, Wechsel und Fertigstellung
- Zufallsereignisse und ihre Wahrscheinlichkeiten
- Wechselwirkung mit dem historischen Spielkalender
- Forschung durch KI-Gegner und wirtschaftliche Fairness
- Auswirkungen auf vorhandene Spielstände
- Genaue Umsetzung im Archiv und grafische Anforderungen

---

## Gemeinsame spätere technische Prüfung durch Claude

Nach separater Konzeptfreigabe bitte insbesondere prüfen:
- Welche vorhandenen Ereignisse liefern zuverlässig einmalige Abschlussinformationen für Ausstrahlung, Werbevertrag, Kauf, Gewinn, Geschenk und Produktion?
- Wie lässt sich persönliche Spielplanung von Sendererfolg unterscheiden?
- Welche bestehenden Werte können für Nachrichten- und Quotenboni benutzt werden?
- Welche Kosten-, Zeit-, Image- und Werberegeln können unverändert wiederverwendet werden?
- Welche Daten müssen neu gespeichert werden (EXP, Level, Fertigkeiten, Forschungsfortschritt, Investitionen, Ereignisstatus)?
- Kompatibilität mit alten Spielständen und 12-/24-Tage-Kalender; keine unkontrollierten nachträglichen EXP-Gutschriften.
- Testbarkeit, einschließlich wiederholtem Speichern/Laden, langfristiger Simulation, Wirkung auf KI, Abbruchfällen und ausbleibender Mehrfachbelohnung.
- Stabilitäts- und Performanceauswirkungen. Keine Beeinträchtigung der bereits erreichten Absturzkorrekturen.

### Abschlussvermerk für die Projektakte

**EXT-014, EXT-015 und EXT-016 sind als neue, noch nicht freigegebene Konzepte in die Entwicklungsagenda aufzunehmen.** Die hier dokumentierten Wünsche von Fabian sind die aktuelle Ideenbasis; zusätzliche Zahlen, Kurven, Namen und technische Gestaltungsoptionen von ChatGPT sind als Vorschläge gekennzeichnet. Die Umsetzung erfolgt erst, wenn die jeweils konkrete Spielmechanik gemeinsam ausgearbeitet und von Fabian freigegeben wurde. Der aktuelle Arbeitsschritt für Claude ist ausschließlich die Ergänzung der Projektunterlagen.
