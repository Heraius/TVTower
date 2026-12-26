# FEATURE_BACKLOG.md

Ideen und Erweiterungen. Umsetzung erst nach Freigabe durch Fabian und nach Abschluss der Stabilisierung.

## EXT-001 – Drehbuchautorenbüro
Siehe `PROJECT_MASTER.md`, Kapitel 11. Status: Konzeptidee, keine Programmierfreigabe.
- **26.12.2026:** Konzeptarbeit Fabian/ChatGPT läuft (Drehbuchplaner über den vorhandenen Autor in der Drehbuchagentur). Handout-Runde 1: `EXT-001/EXT-001_Handout-01_Quellcodefragen_Drehbuchplaner.md` → Antwort `EXT-001/EXT-001_Handout-01_Antwort_Claude.md`.
- **26.12.2026 (Wunsch Fabian): Drehbuch-Import.** Beim Schreiben eines Drehbuchs soll man auch eine vorbereitete Drehbuch-Datei importieren können, auch in einer neuen Partie. Preis im Spiel **10.000** („kleiner Scherz für Faule“), aber ein echter Import. Claude-Vorschlag (keine Freigabe):
  - Eigener Ordner **außerhalb** von `res/database` (z. B. `drehbuecher/` im Spielordner), sonst lädt das Spiel die Datei automatisch für alle Sender und die KI [V-CODE, Handout 02].
  - Dateiformat = vorhandenes Drehbuch-Vorlagen-Format (`scripttemplate`-XML), damit der vorhandene Lader wiederverwendet wird; Werte fest (min = max).
  - Ablauf: Autor im Drehbuchbüro → „Drehbuch importieren“ → Liste der Dateien → Vorschau (ohne Geld, ohne Zufall) → „Für 10.000 übernehmen“.
  - Importierte Vorlage nur für den Spieler: als „nicht verfügbar“ markieren, damit Agentur und KI sie nie zufällig bekommen [H, prüfen].
  - Kein Geldtrick: Drehbücher werden heute zum **vollen Preis** zurückgekauft (`TScript.GetSellPrice = GetPrice`) [V-CODE]. Der Preis des importierten Drehbuchs muss deshalb die bezahlten 10.000 sein (oder es ist unverkäuflich).
  - Prüfung beim Import (Absturzschutz): nur definierte Genres (vgl. OBS-007), gültige Rollen, Blöcke im erlaubten Bereich; sonst klare Meldung statt Import.
  - Spielstände: importiertes Drehbuch und seine Vorlage werden wie normale Drehbücher gespeichert; die Datei wird danach nicht mehr gebraucht [H, prüfen].
  - Optional später: eigenes Drehbuch als Datei **exportieren** (Weitergabe zwischen Partien).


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
