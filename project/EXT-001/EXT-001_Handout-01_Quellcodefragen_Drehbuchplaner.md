# TVTower – Personal Edition
## EXT-001 · Technisches Fragen-Handout 01 – Drehbuchplaner

**Von:** Fabian (Projektleitung) und ChatGPT (Game Design) → Claude (technischer Hauptentwickler)  
**Stand:** 26.12.2026 · **Status:** Konzeptarbeit / Quellcodeanalyse, keine Implementierungsfreigabe

## 1. Neue gemeinsame Arbeitsweise

Fabian möchte künftig, dass ChatGPT und Claude gezielt in mehreren Abstimmungsrunden zusammenarbeiten. ChatGPT entwickelt die Spielmechanik und Gestaltung mit Fabian. Sobald Fragen zu bestehenden Formeln, Datenstrukturen, Grenzwerten, technischen Voraussetzungen oder Wechselwirkungen entstehen, erstellt ChatGPT ein technisches Fragen-Handout. Fabian übergibt es Claude. Claude beantwortet die Fragen anhand des tatsächlichen Quellcodes und gibt seine Ergebnisse in einem Rückgabe-Handout an ChatGPT zurück. Auf dieser Grundlage wird das Konzept weiterentwickelt. Erst nach Fabians ausdrücklicher Freigabe wird programmiert.

Ziel ist, nicht über bereits vorhandene Funktionen zu spekulieren, bestehende Systeme unnötig nachzubauen oder Spielregeln zu entwerfen, die der vorhandenen Mathematik widersprechen. Wir möchten eine simple Bedienung mit inhaltlicher Tiefe, möglichst wenige Sonderfälle und eine datengetriebene Implementierung statt Spaghetticode.

**Auftrag für diese Runde:** Ausschließlich EXT-001 untersuchen. Bitte die folgenden Fragen beantworten, vorhandene Möglichkeiten identifizieren und technische Risiken benennen. Keine Änderungen an Spielquellcode, Datenbank, Grafik oder Balancing. Falls eine Frage ohne Ausführung eines Tests nicht beantwortet werden kann, kennzeichne sie und erläutere, welcher nichtdestruktive Test nötig wäre. Keine umfassende Neuplanung anstelle der Antworten.

Bitte die neue Arbeitsweise in der Projektakte vermerken und diese Anfrage samt Antwort für künftige Runden unter EXT-001 ablegen.

## 2. Aktueller gemeinsamer Konzeptstand

### Von Fabian festgelegt
- Der vorhandene Raum der Drehbuchagentur bleibt bestehen. Kein zusätzlicher Raum, kein zusätzlicher Schreibtisch, keine neuen Animationen.
- Der vorhandene schreibende Drehbuchautor bleibt erhalten. Ein Klick auf ihn soll den neuen Drehbuchplaner öffnen.
- Die fünf Ordner auf dem Schrank und der einzelne Ordner daneben behalten ihre bisherigen Funktionen; die dekorativen Schriftrollen bleiben unverändert.
- Benutzeroberfläche optisch homogen zum bestehenden Spiel; vorhandene, zulässige native GUI-Bausteine, Schriftarten und Datenblätter des Forks verwenden.
- Eigene Drehbücher für Film, Serie und Live-Show sollen in die bestehende Produktionskette gelangen, nicht in ein paralleles Produktionssystem.
- Genregerechte Sendelängen sollen berücksichtigt werden. Monumentalfilme z. B. 3–6 Sendeblöcke ohne Einbußen, darunter mögliche Abzüge; Fantasy kann lang sein; Komödie z. B. 1–3 Blöcke. Das sind erste Beispielbereiche, keine abschließend freigegebene Tabelle.
- Nebengenres sollen nach Möglichkeit die passende Sendelänge mitbeeinflussen, ohne aufwendige Einzelfallprogrammierung.

### Noch in Diskussion
- Manuelles Einstellen von Wunschwerten, automatische Generierung oder Hybridmodell.
- Fabian erwägt Abweichungen von bis zu ±15 Prozentpunkten der Wertungsleiste. ChatGPT schlug als Diskussionsmodell ±10 nachvollziehbare Konzeptpunkte plus ±5 Zufallspunkte vor. Dies sind keine freigegebenen Werte.
- Hohe Wunschwerte könnten mehr kosten bzw. länger dauern; der Spieler soll bewusst einen Blockbuster planen können, ohne dass ein großer Zufallseffekt den Sinn der Planung zerstört.
- Passende Besetzung, Zielgruppen, Schreibdauer und Komplexität sind offen.
- Überarbeitung eines fertigen Drehbuchs ist eine mögliche spätere Option.

### Bereits aus den bereitgestellten Dateien bekannt
ChatGPT hat Default.rar, gfx.rar, fonts.rar und die Screenshots untersucht. In database_scripts.xml gibt es scripttemplates, product, licence_type, title, description, variables, jobs, data, genres, blocks, price, potential, outcome, review, speed, studio_size sowie Serien-/Episodenstrukturen. Die Beispieldatei enthält auch target_groups und targetgroupattractivity. Programmdateien enthalten Haupt- und Nebengenres, Zielgruppen, Personal und Wertungen. Das belegt die vorhandenen Datenfelder, **nicht** ihre genaue Laufzeitwirkung.

Bei der Vorlage „Was ist Sache – aktuelles Spieljahr“ gibt es u. a. einen Regisseur, einen Moderator, einen Block, eine Begrenzung auf zwei Ausstrahlungen und mehrere zufällige Wertungsbereiche von 20–50. Die XML-Dokumentation bezeichnet potential als ungenutzt, im Screenshot gibt es jedoch einen Balken „Potenzial“. Bitte klären, welches Feld tatsächlich angezeigt und verarbeitet wird.

## 3. Priorität A – Spielmechanik und Mathematik

### A1 – Genre-System und Genrekombinationen

- **A1.1:** Welche Haupt- und Nebengenres existieren tatsächlich im Code? Bitte eine vollständige Tabelle mit interner ID, deutschem Namen, Programmarten und ggf. hierarchischer Zuordnung liefern. Unterscheide Film-/Seriengenres, Show-/Event-/Reportagegenres und Nachrichtenthemen.
- **A1.2:** Gibt es feste Vorgaben, welche Genres Haupt- oder Nebengenres sein dürfen, wie viele Nebengenres erlaubt sind sowie ob Kombinationen technisch beschränkt sind? Wie behandelt das Spiel Mehrfachnennungen und ungültige Kombinationen?
- **A1.3:** Wie wirken Haupt- und Nebengenres rechnerisch auf Publikum, Zielgruppen, Qualität, Trend, Preis, Aktualität und andere programmrelevante Werte? Bitte, wo vorhanden, Formeln und Gewichtungen nennen.
- **A1.4:** Existiert bereits eine Genre-Kompatibilitätsmatrix oder eine Berechnung, die bewertet, wie gut zwei Genres in **einem Programm** zusammenpassen? Bitte ausdrücklich von der vorhandenen Genre-Kompatibilität zwischen aufeinanderfolgenden Sendungen (Audience Flow) abgrenzen. Ist eine bestehende Matrix dafür fachlich überhaupt geeignet oder würde sie die falsche Sache bewerten?
- **A1.5:** Welche Auswirkungen hätte z. B. Fantasy + Science-Fiction im Vergleich zu ausschließlich Fantasy? Sind ungewohnte Mischungen erlaubt und neutral, automatisch benachteiligt oder anders bewertet? Welche Rolle spielt dabei die Reihenfolge der Genres?
- **A1.6:** Falls es keine entsprechende Konzeptbewertung gibt: Welche bestehenden Daten würden sich für eine einfache, datengetriebene Ergänzung eignen? Wäre eine pauschale Harmonie-Matrix unnötig oder würde sich eine kleine Zahl nachvollziehbarer Kriterien anbieten? Bitte noch keine neue Matrix entwerfen.

### A2 – Laufzeit und Anzahl der Sendeblöcke

- **A2.1:** Welche minimalen und maximalen Blockzahlen sind für Filme, einzelne Serienepisoden, Live-Shows, Dokumentationen und andere Produktionsarten technisch zulässig? Unterscheide Datenbankwerte, UI-Grenzen, Produktionsgrenzen, Programmplaner und tatsächliche Spielmechanik. Gibt es Sonderfälle für sehr lange Sendungen?
- **A2.2:** Wie hängen ein Sendeblock, Programmlaufzeit, Werbe-/Nachrichtenunterbrechungen und Drehzeit zusammen? Bedeutet ein Block immer dieselbe Länge? Was ist in diesen Kontexten die richtige Einheit?
- **A2.3:** Existiert bereits eine genreabhängige Bewertung oder Generierung der Laufzeit? Wo wird blocks bzw. dessen min/max/slope ausgewertet? Wirkt die Länge auf Rohqualität, Tempo, Zuschauerwert, Marktpreis, Studioanforderungen, Drehkosten, Drehzeit oder andere Werte? Bitte die tatsächlichen Formeln nennen.
- **A2.4:** Können die vorhandenen Drehbuchvorlagen und Filmdaten als Referenz für typische Blockbereiche dienen? Bitte, sofern mit vertretbarem Aufwand möglich, pro Hauptgenre die Häufigkeiten bzw. Verteilung der Blockzahlen, Median und einen typischen Bereich liefern. Filme, Serienepisoden und Live-Formate getrennt betrachten; Stichprobengröße angeben. Datenbankverteilung ist Beobachtung, keine automatisch verbindliche Designregel.
- **A2.5:** Wäre ein bevorzugter Bereich [Minimum, Maximum] je Hauptgenre als separate Konfiguration ausreichend, mit einer einfachen Gewichtung für Nebengenres? Welche vorhandenen Daten-/Konfigurationsstrukturen wären dafür geeignet? Gibt es Gründe, dies nicht zu tun?
- **A2.6:** Wie könnte aus Sicht des vorhandenen Systems eine Abweichung vom bevorzugten Bereich sinnvoll auf einzelne Drehbuchwerte wirken, ohne bereits an anderer Stelle enthaltene Laufzeitfolgen zu verdoppeln? Welche Werte wären für Abzüge geeignet, welche eher nicht? Bitte die Auswirkungen einer 1-Block-Komödie, einer 6-Block-Komödie sowie eines Monumentalfilms mit 2 und 6 Blöcken anhand des IST-Systems gegenüberstellen.

### A3 – Besetzung und Rollen

- **A3.1:** Welche Job-/Rollenarten werden technisch unterstützt? Wie unterscheiden sich erforderliche und optionale Rollen (required), Geschlecht, Rollen-GUID, Index, Personenauswahl und Genre-/Berufserfahrung? Bitte sämtliche relevanten IDs und Bedeutungen auflisten.
- **A3.2:** Gibt es bereits Mindestanzahlen, Höchstanzahlen oder Voraussetzungen pro Produktionsart oder Genre (Regisseur, Darsteller, Moderator, Reporter, Musiker, Gäste usw.)? Gibt es Grenzwerte pro Studio, Folge, Produktionsauftrag oder Oberfläche?
- **A3.3:** Wie wirken Zahl und Art der besetzten Rollen, unbesetzte optionale Rollen, Gagen, Berufserfahrung, Genreerfahrung, Affinität, Bekanntheit und Persönlichkeitswerte auf Qualität, Kosten und Dauer? Bitte konkrete Formeln und Verrechnungsreihenfolge nennen, soweit relevant. Werden Werte gemittelt, gewichtet oder addiert? Wie verhält sich die Berechnung bei sehr kleinem oder sehr großem Cast?
- **A3.4:** Sind beispielsweise eine Dokumentation mit Moderator/Reporter ohne Schauspieler, eine Dokumentation mit 2–5 Darstellern für nachgestellte Szenen oder ein Film mit nur einem Hauptdarsteller technisch möglich? Welche Mindestrollen würden diese Formate tatsächlich benötigen? Kann ein Format ohne Regisseur auskommen?
- **A3.5:** Hat eine größere Besetzung bereits wirtschaftliche oder qualitative Nachteile, die ein zusätzliches Genre-Penalty-System überflüssig machen? Entsteht ein Vorteil durch sehr wenige Rollen, der ausgenutzt werden könnte? Ist die bloße Zahl der Darsteller als Qualitätskriterium überhaupt sinnvoll?
- **A3.6:** Könnten wir vorhandene Job-Vorlagen nach Format wiederverwenden, mit frei ergänzbaren optionalen Rollen, statt für jedes Genre neue Besetzungsregeln zu erfinden? Welche Einschränkungen müsste der Drehbuchplaner prüfen? Bitte ggf. Datenbankbeispiele für typische Besetzung verschiedener Formate nennen.

### A4 – Zielgruppen, Trends und Attraktivität

- **A4.1:** Was bedeuten target_groups und targetgroupattractivity genau? Bitte sämtliche Zielgruppen und Bitmasken, Geschlechter, Wertebereiche, Standardwerte und Sonderwerte erklären.
- **A4.2:** Wie werden Zielgruppen heute aus Genre, Programmdefinition und individuellen Faktoren ermittelt? Überschreibt eine explizite Zielgruppe die Genre-Vorliebe, ergänzt sie diese oder dient die Kennzeichnung nur bestimmten Funktionen? Wie unterscheidet sich Zielgruppenkennzeichnung von tatsächlicher Attraktivität?
- **A4.3:** Gibt es bereits eine Benutzeroberfläche, in der der Spieler eine Zielgruppe auswählt oder verändern kann? Kann ein neu erzeugtes Drehbuch eine Zielgruppe tatsächlich verändern und an das produzierte Programm weitergeben?
- **A4.4:** Wie wirken Genretrends und Marktbeliebtheit heute? Gibt es hierfür pro Genre, Zielgruppe oder Sender messbare Werte? Wo werden sie aktualisiert und angewendet? Können wir dem Drehbuchautor eine unverbindliche Trendvorschau anzeigen, statt einen Trendbonus doppelt zu vergeben?
- **A4.5:** Welche Folgen hätte es, eine zeitgenössische Science-Fiction-Serie gezielt für Jugendliche auszulegen, verglichen mit dem gleichen Format ohne explizite Zielgruppe? Bitte beispielhaft erklären, welche Werte sich ändern und zu welchem Zeitpunkt.
- **A4.6:** Lässt sich eine optionale Zielgruppenausrichtung mit dem vorhandenen System realisieren, ohne neue Publikumskategorien zu schaffen oder die bestehenden Quotenformeln umzubauen?

### A5 – Drehbuchwerte, Potenzial und Qualitätskette

- **A5.1:** Welche Werte existieren tatsächlich bei Drehbuchvorlage, generiertem Drehbuch, Produktionsauftrag und fertigem Programm? Bitte Feldzuordnung als Tabelle: UI-Bezeichnung (Deutsch), interner Name, XML-Name, Einheit/Wertebereich, wann erzeugt/verändert, wo verwendet und ob gespeichert.
- **A5.2:** Welches Feld speist im Datenblatt die Balken Tempo, Kritik und Potenzial? Ist potential tatsächlich ungenutzt? Was ist der Unterschied zwischen potential, outcome, review, critics, speed, Rohqualität, Zuschauerwertung, Aktualität und tatsächlicher Quote?
- **A5.3:** Wie wird eine Drehbuchvorlage zu einem konkreten Drehbuch? Was bedeuten min, max, value und slope exakt? Bitte die Zufallsverteilung mit Zahlenbeispielen (z. B. 20–50 mit slope 0, 50, 100) und den Umgang mit Rundung, Grenzen, festen Werten und wiederholtem Generieren erklären.
- **A5.4:** Wie gehen die Drehbuchwerte in die fertige Produktion über? Bitte die Rechenkette von Drehbuch → Besetzung → Produktionsfirma → Produktionsschwerpunkte → fertige Programmwerte → Aktualität/Qualität → Zuschauerberechnung darstellen. Wo liegen feste Grenzen (0–100 %, andere Einheiten)? Welche Werte können sich während der Produktion noch verbessern oder verschlechtern?
- **A5.5:** Sind die Werte im Drehbuchdatenblatt garantierte Mindestwerte, Ausgangswerte, Maximalwerte oder nur Potenzialwerte? Welche Einflussfaktoren werden bereits später verrechnet?
- **A5.6:** Kann der Spieler sinnvoll Wunschwerte zwischen 0 und 100 % für Tempo, Kritik und Potenzial einstellen? Sind dies die richtigen drei Stellgrößen für ein Drehbuch? Welche interne Zuordnung wäre dafür notwendig? Welche Werte sollten nicht direkt einstellbar sein?
- **A5.7:** Wo könnte eine begrenzte Abweichung (Diskussion: ±15 Prozentpunkte insgesamt) technisch am sinnvollsten einmalig angewandt werden, ohne spätere Qualitätsberechnungen doppelt zu belasten? Wäre eine Nutzung der vorhandenen Zufallsmechanik möglich? Wie werden Ober-/Untergrenzen und Speicherung behandelt?
- **A5.8:** Ist eine Unterscheidung zwischen Wunschwert, nachvollziehbarem Konzeptmodifikator und tatsächlichem Ergebnis mit vorhandenem System möglich? Welche Werte sollten im Planer angezeigt werden, damit der Spieler versteht, dass ein hoch bewertetes Drehbuch keinen garantierten Quotenerfolg bedeutet?
- **A5.9:** Bitte anhand eines einfachen, reproduzierbaren Beispiels zeigen, wie ein Drehbuch mit Tempo 80, Kritik 75 und Potenzial 90 (sofern diese Felder anwendbar sind) bei einer schwachen und einer guten Besetzung/Produktionsfirma tatsächlich weiterverarbeitet würde. Nur bestätigte Formeln verwenden; fehlende Eingaben nennen. Keine erfundenen Endwerte.

### A6 – Preise, Aufwand, Entwicklungs- und Produktionszeit

- **A6.1:** Wie wird der Kaufpreis eines Drehbuchs heute berechnet? Ist price ein absoluter Zufallspreis, hängt er von Qualität, Länge, Format, Rollen oder anderen Eigenschaften ab? Gibt es zusätzliche Preisfaktoren, Rabatte oder Multiplikatoren? Was kostet eine Serie im Vergleich zu einem Einzeldrehbuch?
- **A6.2:** Wie werden separat die Gagen, Produktionsfirma, Produktionsschwerpunkte, Studiogröße, Produktionskosten und Drehzeit berechnet? Welche Zahl steht im Drehbuchdatenblatt (z. B. 7,5 h bei „Was ist Sache 1985“) und welche in der Supermarkt-/Studio-Planung?
- **A6.3:** Gibt es heute überhaupt eine eigenständige Dauer für das Schreiben/Entwickeln eines Drehbuchs, oder werden Drehbücher unmittelbar generiert/gekauft? Welche vorhandenen Zeit- oder Auftragsmechaniken könnten gegebenenfalls wiederverwendet werden?
- **A6.4:** Welche Auswirkung hat die in EXT-013 geplante Kalenderänderung (24 statt 12 Spieltage pro Spieljahr) auf einzelne Zeitangaben und die wirtschaftliche Verfügbarkeit von Drehbüchern? Unterscheide Ingame-Stunden, Spieltage und Kalenderjahre. Keine automatische Anpassung ohne Messung.
- **A6.5:** Welche typischen Preisspannen und Kostenrelationen lassen sich aus den vorhandenen Daten bzw. Spielregeln ermitteln (Film, Serie, Live-Show; niedrige/hohe Qualitätswerte)? Bitte aussagekräftige Beispiele, möglichst getrennt nach Kaufpreis und eigentlicher Produktion.
- **A6.6:** Wenn alle Wunschwerte auf 100 % einstellbar sind: Welche vorhandenen Kosten- oder Qualitätsmechanismen verhindern bereits, dass perfekte Produktionen einfach zu erzeugen sind? Wo könnte man eine nachvollziehbare zusätzliche Kostenkurve integrieren, falls nötig, ohne den bestehenden Produktionspreis doppelt zu erhöhen?
- **A6.7:** Ist ein eigenständiger Komplexitätswert überhaupt erforderlich oder genügen Anzahl der Blöcke, Folgen, Rollen und Wunschqualität als Berechnungsgrundlage? Bitte auf vorhandene Daten und Rechenwege beziehen.
- **A6.8:** Wenn wir später Überarbeitungen erlauben: Kann ein konkretes Drehbuch nach seiner Erzeugung verändert werden, ohne bereits vergebene IDs, Lizenzdaten, Besetzungen oder laufende Produktionsaufträge zu beschädigen? Welche Phase wäre dafür sicher?

## 4. Priorität B – Technische Integration, Bedienung und Sicherheit

### B1 – Datenmodell und Produktionsintegration
- **B1.1:** Welche Klassen/Dateien verwalten Drehbuchvorlagen, generierte Drehbücher, Eigentümer, Kauf/Verkauf, Einkaufsliste, Produktionsaufträge und fertige Formate? Bitte eine kurze Ablaufkette mit Quellcodeverweisen liefern.
- **B1.2:** Kann ein vom Spieler erstelltes konkretes Drehbuch direkt als normales Drehbuch in seinen Bestand gelangen? Welche Pflichtdaten, eindeutigen IDs, Besitzer-/Lizenzinformationen und Zustandsübergänge sind notwendig?
- **B1.3:** Ist eine temporäre Vorlage oder direkte Erzeugung eines konkreten Objekts sinnvoller? Können vorhandene Generatoren wiederverwendet werden, ohne globale Datenbankvorlagen zu verändern oder anderen Sendern ungewollt Zugriff auf das Drehbuch zu geben?
- **B1.4:** Wie werden Serien mit Episoden aufgebaut? Welche Daten werden geerbt, welche pro Folge generiert? Wie lassen sich Episodenzahl, Titel, Beschreibung, Blockzahl, Rollen und Qualität sicher definieren? Welche Grenzen sind nach BUG-002b relevant?
- **B1.5:** Wie unterscheiden sich Live-Show, aufgezeichnete Show, Film, Serie und Reportage intern (product, licence_type, flags, Ausstrahlungslimits, Studioanforderungen)? Welche Kombinationen sind erlaubt? Bitte eine verständliche Übersicht liefern, damit der Planer nur zulässige Werte anbietet.
- **B1.6:** Welche Programmeigenschaften werden automatisch berechnet bzw. gesetzt, z. B. Jahr, Erscheinungsdatum, Aktualität, Ausstrahlungsrechte, Wiederholbarkeit, Genre-Metadaten und Programmanpassungen? Was muss der Planer zwingend liefern, was sollte er bewusst dem bestehenden System überlassen?
- **B1.7:** Welche Textfelder unterstützt TVTower (Titel, Beschreibung, Variablen, Sprachen, Umbrüche, Zeichenlänge)? Könnten Spieler freie deutsche Titel und Beschreibungen eingeben? Wie verhält sich ein selbst erstelltes Drehbuch beim Wechsel der Spielsprache? Welche vorhandenen Validierungsregeln gelten?

### B2 – Raum, Interaktion und GUI

- **B2.1:** Wie heißt die vorhandene Raum- und Screen-Implementierung der Drehbuchagentur? Welche klickbaren Bereiche sind bereits registriert? Ist der Drehbuchautor selbst schon ein Objekt mit Hotspot oder Teil der Darstellung? Kann man ihn anklickbar machen und die vorhandene Schreibanimation unverändert weiterlaufen lassen?
- **B2.2:** Können wir ein vorhandenes Fenster-/Dialogsystem für den Drehbuchplaner nutzen? Welche Screens bieten sich als technische Referenz für Dropdowns, Eingabefelder, Wertungsbalken, Listeneinträge, Tooltip und Schaltflächen an?
- **B2.3:** Welche native Bildschirmfläche ist für ein Fenster tatsächlich verfügbar? Bereits festgestellt: Raumhintergrund 800 × 385; GUI-Bildbogen gui.png 512 × 512; Datenblatt-Bildbogen datasheet_general.png 512 × 256; Drehbuchagentur-Sprites 512 × 256. Bitte tatsächliche Koordinaten, Skalierung, Rahmen-/Innenabstände, Fenster- und Scrollverhalten aus dem Spielcode bestätigen.
- **B2.4:** Welche Schriftarten (Source Sans Pro, Noto Sans und Symbole), Größen, Schriftschnitte, Schriftfarben und UI-Zustände verwendet das Spiel für Überschriften, Datenblatt, Menüs, Buttons, Werte, Tooltips und Eingaben? Bitte exakte Quellen und Maße in logischen Pixeln nennen.
- **B2.5:** Welche vorhandenen GUI-Komponenten sind für eine manuelle Wertvorgabe verfügbar (Slider, Plus/Minus, segmentierte Produktionsschwerpunkt-Felder, Zahlenfeld)? Kann ein Wertungselement gleichzeitig den Wunschwert, einen erwarteten Bereich und das Ergebnis anzeigen? Welche Lösung passt zum vorhandenen UI, ohne neue Grafik zwingend zu benötigen?
- **B2.6:** Wie werden große Listen und mehrseitige Fenster im vorhandenen Spiel behandelt? Welche praktikable Fensterstruktur ist innerhalb der Spielauflösung möglich, ohne Inhalte zu klein zu machen? Bitte technische Möglichkeiten, noch kein abschließendes Layout.
- **B2.7:** Welche zusätzlichen Grafikassets wären nach aktuellem Wissen tatsächlich nötig, falls überhaupt? Bitte nur technisch begründete Anforderungen nennen. Für notwendige Assets später Maße, Dateiformate, Transparenz, Ankerpunkte und Zielpfade liefern. Kein neuer Raumhintergrund und keine neue Animation vorgesehen.

### B3 – Spielstände, KI, Mehrfachgenerierung, Stabilität

- **B3.1:** Wie werden Drehbücher, Vorlagen und Besitz aktuell gespeichert und geladen? Können selbst erstellte Drehbücher über vorhandene Serialisierung gespeichert werden oder braucht es eine Erweiterung? Wie bleiben alte Spielstände kompatibel?
- **B3.2:** Was passiert beim Speichern während der Entwicklung, Kostenbuchung, Fertigstellung oder Übernahme eines neuen Drehbuchs? Wie lassen sich doppelte Kosten, doppelte Objekte und erneutes Zufallswürfeln beim Laden/Öffnen vermeiden?
- **B3.3:** Wie interagieren KI-Sender aktuell mit der Drehbuchagentur und Produktion? Könnte die neue Funktion zunächst nur für den Spieler gelten und die KI weiterhin vorhandene Drehbücher nutzen? Welche Fairness- und Balancingfolgen sind zu erwarten? Welche kleine spätere KI-Erweiterung würde genügen, falls erforderlich?
- **B3.4:** Welche Obergrenzen und Validierungen sind wichtig, damit frei erzeugte Drehbücher nicht bekannte Studioabstürze, fehlende Rollen, ungültige Besitzer, leere Listen, fehlende Programme, „No free slot“ oder ähnliche Probleme erneut auslösen?
- **B3.5:** Welche vorhandenen automatisierten Tests bzw. Testmethoden könnten diese Erweiterung abdecken? Bitte minimal nötige Regressionstests und typische Randfälle nennen, einschließlich langer Serien, minimaler/maximaler Rollenanzahl, 0/100-Werten, Austausch von Besetzungen und Speichern/Laden.
- **B3.6:** Gibt es technische Gründe gegen die derzeit bevorzugte Hybridlösung (wählbare Rahmenwerte plus vorhandene/projektbezogene Generierung)? Welche der vorgeschlagenen Funktionen sind mit heute vorhandenem Code einfach, mittel oder aufwendig? Wo sind unbekannte Risiken?

## 5. Gewünschtes Rückgabeformat

Bitte erstelle **EXT-001_Handout-01_Antwort_Claude.md**, damit Fabian es vollständig an ChatGPT weitergeben kann.

1. Untersuchten Branch, Commit und Datenbankstand angeben.
2. Kurzfassung: Was ist bereits vorhanden, was fehlt, was ist überraschend, welche Annahmen von ChatGPT sind zu korrigieren?
3. Jede Frage mit ihrer ID beantworten. Kennzeichne den Befund als:
   - **[V-CODE]** im tatsächlich verwendeten Quellcode verifiziert (Datei, Funktion, relevante Zeile).
   - **[V-DATA]** in den geladenen bzw. untersuchten Daten belegt (Datei, Feld, Beispiel).
   - **[V-TEST]** durch ausgeführten Test/Messung bestätigt (Testbedingungen und Ergebnis).
   - **[H]** Hypothese/Interpretation, noch nicht verifiziert.
   - **[N]** nicht vorhanden, mit Begründung und geprüften Stellen.
   - **[O]** offen/nicht prüfbar, mit benötigter Information.
4. Relevante Formeln mit verständlicher Wirkung, Einheiten, Wertebereichen, Kappung, Rechenreihenfolge und Zahlenbeispiel. Bei kombinierbaren Effekten angeben, welche additiv, multiplikativ oder bereits an anderer Stelle berücksichtigt sind.
5. Tabellen (insb. Genres, Laufzeitdaten, Jobs, Zielgruppen, Wertungsfelder) so knapp wie möglich, aber vollständig genug für die Konzeptarbeit. Wenn eine statistische Auswertung zu aufwendig oder nicht möglich ist, bitte die fehlende Auswertung benennen statt Daten zu erfinden.
6. Empfohlene Wiederverwendung vorhandener Systeme, notwendige neue Systeme sowie Aufwand/Risiken getrennt auflisten.
7. Am Ende: offene Entscheidungen für Fabian und ChatGPT, die sich aus den technischen Befunden ergeben. Keine eigenständige Freigabe oder Festlegung neuer Spielwerte.

**Arbeitsreihenfolge:** Priorität A zuerst (sie entscheidet über unser Game Design); Priorität B anschließend, soweit sinnvoll beantwortbar. Bei umfangreicher Analyse gern abschnittsweise Zwischenstände; die endgültige Antwort soll alle Fragen als beantwortet, offen oder zurückgestellt kennzeichnen.

**Keine Programmierung, keine Grafikänderungen, keine Balancingänderungen.** Wir verwenden das Ergebnis in der nächsten gemeinsamen Konzeptionsrunde.
