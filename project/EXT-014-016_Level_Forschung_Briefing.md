# TVTower – Personal Edition
## Erweiterungsbriefing EXT-014 bis EXT-016: Charakter, Sender und Forschung

**Stand:** 26.12.2026  
**Version:** 0.1 – ausführliche Ideensammlung  
**Von:** Fabian (Projektleiter) und ChatGPT (Game Design) → Claude (technischer Hauptentwickler)  
**Status:** Zur Aufnahme in die Projektakte; **keine Implementierungs- oder Balancingfreigabe.**

## 0. Auftrag an Claude

Bitte ergänze die bestehende Erweiterungsübersicht, das FEATURE_BACKLOG und das fortlaufende PROTOKOLL um die folgenden drei Konzepte. Die bisherigen EXT-001 bis EXT-013 behalten unverändert ihre Nummern und Inhalte. Die Nummern EXT-014 bis EXT-016 sind vorgeschlagen; falls sie inzwischen belegt sind, bitte die nächste freie Nummer verwenden und Fabian informieren.

Es geht zunächst ausschließlich um die Dokumentation der Ideen. Keine Änderungen am Spielquellcode, keine Grafikerstellung und keine neuen Spielwerte aktivieren. Vorhandene Fehlerkorrekturen und die Stabilisierung haben Vorrang. Die endgültige Ausarbeitung erfolgt pro Thema zwischen Fabian und ChatGPT; Claude prüft anschließend die technische Machbarkeit und setzt freigegebene Spezifikationen um.

### Übersicht

| ID | Thema | Ziel | Status |
|---|---|---|---|
| EXT-014 | Charakterentwicklung | Persönliche Erfahrung und erlernbare Fähigkeiten | Konzeptidee |
| EXT-015 | Senderentwicklung | Erfahrung des Senders, wirtschaftliche und programmliche Spezialisierung | Konzeptidee |
| EXT-016 | Forschung & Innovation | Langfristige Entwicklung durch finanzierte Forschung | Konzeptidee |

### Gemeinsames Grundprinzip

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

# EXT-014 – Charakterlevel und Charakterfähigkeiten

## 1. Grundidee (Fabian)

Der vom Spieler gesteuerte Charakter sammelt persönliche Berufserfahrung durch seine Tätigkeiten im Fernsehturm. Die Erfahrung steht für die erfolgreiche Ausführung seiner Arbeit und nicht primär für den kommerziellen Erfolg des Senders. Auch ein wenig erfolgreicher Film kann persönliche EXP bringen, sofern er ordnungsgemäß eingeplant und ausgestrahlt wurde.

Die Fähigkeiten sollen Vorteile beim Bewegen durch das Gebäude, Einkaufen, Verhandeln, Organisieren von Produktionen, im Umgang mit Betty sowie bei Werbung und Senderimage ermöglichen.

## 2. EXP-Quellen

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

### Abgrenzung bei der Nachrichten-EXP

Der Charakter erhält einen Bonus für die Qualität der Nachrichtenredaktion, insbesondere Aktualität, Zusammensetzung und Anordnung der Meldungen sowie ihre Eignung für das Publikum. Nicht die reine absolute Zuschauerzahl ist der Bewertungsmaßstab; diese gehört zur Sender-EXP.

Vorhandene Gewichtung der Nachrichtenplätze laut Claude: Platz 1 = 45 %, Platz 2 = 35 %, Platz 3 = 20 %. Claude soll später prüfen, welche bereits berechneten Qualitäts-, Aktualitäts- und Anziehungswerte wiederverwendbar sind. Keine neue Nachrichtenformel ohne Freigabe. Ob die Eignung für das Publikum aus einer vorhandenen redaktionellen Bewertung abgeleitet oder gesondert berechnet werden soll, ist offen.

### Sammy

Jeder einzelne gewonnene Sammy löst eine einmalige EXP-Gutschrift beim Charakter und beim Sender aus. Das bedeutet NICHT, dass nur der erste Sammy im gesamten Spiel Erfahrung bringt. Jeder weitere legitime Gewinn wird erneut belohnt. Keine doppelte Gutschrift durch erneutes Öffnen des Preisfensters, Laden eines Spielstands oder wiederholtes Auslösen desselben Ereignisses.

### Vermeidung von künstlichem EXP-Farming (ChatGPT-Vorschlag)

- Nicht für bloßes Klicken, Verschieben oder erneutes Platzieren eines Programms belohnen.
- Ein mehrteiliger Film soll beim vollständigen Abschluss der Ausstrahlung einmal zählen, nicht für jeden Sendeblock.
- Serienepisoden können jeweils als eigenständige vollständige Ausstrahlung zählen; die genaue Gewichtung einer Serie bleibt offen.
- Änderungen an der Besetzung sollen nicht mehrfach EXP für dieselbe fertiggestellte Aufgabe auslösen.
- Erfolgreiche legitime Wiederholungen bleiben belohnbar. Die Regel soll nicht gewöhnliches Spielen erschweren.
- Die Vergabe soll auch bei Speichern/Laden, Programmänderung, Produktionsabbruch und Übernahme alter Spielstände konsistent sein.

## 3. Vorgeschlagene persönliche Fähigkeiten (Fabians Ideen)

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

### Details

- **Feilschen:** genaue Reichweite des Maklerrabatts (z. B. Miete oder Kauf) und Berechnung bei Auktionen noch klären. Der Rabatt darf nicht das Bietverfahren oder die Eigentumsübertragung fehlerhaft verändern. Ob alle Preisarten gleichermaßen reduziert werden, bleibt offen.
- **Studiovertreter:** soll Kosten der tatsächlichen Dreharbeiten reduzieren; genaue betroffene Kostenpositionen offen.
- **Studioveteran:** soll die reale Produktionsdauer verkürzen; Mindestdauer und Rundung sind technisch zu prüfen.
- **Charmeur:** verstärkt positive Reaktionen auf Geschenke, nicht automatisch negative.
- **Gesicht des Senders:** Bonus auf ImageGEWINN, nicht auf den gesamten vorhandenen Imagestand.
- Außer bei ausdrücklich anders definierten Werten sind die 5–10 % zunächst als relative Änderung zu diskutieren.

### Fahrstuhl-Priorisierung (Fabians ausdrückliche Idee)

Als letzte beziehungsweise besonders späte Charakterfähigkeit soll der Spieler eine VIP-Priorität für den Fahrstuhl erhalten.

1. Spieler fordert den Fahrstuhl an.
2. Bestehende Fahrstuhlaufträge werden nach hinten priorisiert, unabhängig davon, welche anderen Charaktere sich bereits an Bord befinden.
3. Der Fahrstuhl fährt den Spieler auf direktem Weg an und nimmt ihn auf.
4. Der Spieler wird direkt zu seinem gewünschten Zielstockwerk gebracht.
5. Anschließend bearbeitet der Fahrstuhl seine zuvor zurückgestellten Aufträge weiter.

Der Spieler erhält damit tatsächlich Vorrang, nicht nur einen kleinen Geschwindigkeitsbonus. Technisch sind Sonderfälle zu prüfen: bereits laufender Transport, mehrere Anforderungen, gespeicherte Ziele, Abbruch, Duell mit KI-Fähigkeiten und Vermeidung dauerhaft blockierter Fahrgäste. Die genaue Wirkung auf Wartezeiten anderer Figuren ist noch nicht freigegeben.

## 4. Fähigkeitenbaum

Fabian erwägt eine Verzweigung, vor allem bei Studiovertreter und Studioveteran. Es ist nicht entschieden, ob eine echte Entweder-oder-Entscheidung vorliegt oder ob beide Fähigkeiten erlernt werden dürfen.

ChatGPT-Vorschlag:
- Beide Wege grundsätzlich ermöglichen, aber durch begrenzte Fertigkeitspunkte eine Spezialisierung fördern.
- Reihenfolge als Diskussionsmodell: Laufgeschwindigkeit → Feilschen → verzweigte Studiofähigkeiten → Charmeur/PR-Liebling → Gesicht des Senders → Fahrstuhl-VIP.
- Dieser Baum ist ausdrücklich kein verbindlicher Freischaltplan; insbesondere Voraussetzungen für die Zusammenführung der Zweige bleiben offen.

## 5. Offene Entscheidungen EXT-014

- Erfahrungsmengen, Levelkurve, Fertigkeitspunkte und Rangkosten
- Freischaltlevel einzelner Fähigkeiten
- Entweder-oder-Zweige oder freie Kombination
- Lernreihenfolge und ggf. Zurücksetzen der Punkte
- Übertragung persönlicher Fähigkeiten auf KI-Senderchefs
- Darstellung von Charakterlevel, EXP-Balken und Fähigkeiten
- Genaue Berechnung des Nachrichtenbonus
- Regeln gegen mehrfach ausgelöste EXP-Ereignisse und für alte Spielstände

---

# EXT-015 – Senderlevel und Senderfähigkeiten

## 1. Grundidee (Fabian)

Der Fernsehsender sammelt eigene Erfahrung durch seinen tatsächlichen Sendebetrieb, erfolgreich erfüllte Werbeverträge, Nachrichten und wiederkehrende Auszeichnungen. Er entwickelt sich zu einem bekannteren, leistungsfähigeren und/oder stärker spezialisierten Medienunternehmen.

Die Sender-EXP sind von der Charakter-EXP unabhängig. Ein Ereignis kann jedoch beide Systeme rechtmäßig belohnen.

## 2. Definition einer erfolgreichen Ausstrahlung

Fabian stellte die Frage, ob ein Programm bereits erfolgreich ist, solange der Sender nicht ausfällt.

ChatGPT-Vorschlag:
1. **Fehlgeschlagen:** Ausstrahlung abgebrochen, ausgefallen oder nicht vollständig erfolgt → keine Abschluss-EXP.
2. **Erfolgreich durchgeführt:** reguläres Programm vollständig ausgestrahlt → Basis-EXP, auch bei schlechter Quote.
3. **Publikumserfolg:** vollständige Ausstrahlung mit hoher Zuschauerquote → Basis-EXP plus Quotenbonus.

Normale Werbe- und Nachrichtenunterbrechungen gelten nicht als Fehler, sofern das Programm danach ordnungsgemäß weiterläuft. Was bei kurzen technischen Ausfällen oder teilweise ausgestrahlten Programmen passiert, ist offen. Automatisch erzeugtes Notfallprogramm sollte keinen gleichwertigen EXP-Erfolg darstellen (Vorschlag, um absichtliche Leerlauf-Farms zu vermeiden).

## 3. EXP-Quellen

| Ereignis | Basis-EXP (Testwert) | Möglicher Bonus (Testwert) |
|---|---:|---:|
| Film vollständig ausgestrahlt | 15 | +0 bis 30 |
| Serienfolge vollständig ausgestrahlt | 15 | +0 bis 30 |
| Livesendung vollständig ausgestrahlt | 15 | +0 bis 30 |
| Nachrichtensendung ausgestrahlt | 5 | +0 bis 15 |
| Werbeauftrag vollständig erfüllt | 30 | – |
| Sammy gewonnen | 250 | – |

Die Zahlen sind Vorschläge von ChatGPT. Keine endgültigen Schwellen oder Werte.

### Quotenbonus

Fabian möchte den Sender für hohe Quoten belohnen. ChatGPT schlägt vor, den Bonus zur erreichbaren tatsächlichen Zuschauerzahl in Beziehung zu setzen, damit kleine Sender nicht allein wegen ihrer geringeren technischen Reichweite kaum leveln können.

Vereinfachtes Beispiel: Basis-EXP eines Films = 15, Bonusmaximum = 30; bei einer noch zu definierenden relativen Erfolgsquote von 60 % ergeben sich 15 + 18 = 33 EXP.

Welche Quote bzw. Bezugsgröße der Code tatsächlich liefert (Marktanteil, Reichweite, Zuschauerpotenzial, Konkurrenz oder relative Auslastung), muss Claude prüfen. Der Umgang mit fiktiven Zusatzquoten aus späteren Fähigkeiten ist ausdrücklich offen. Keine Verwechslung zwischen Marktanteil und Zuschaueranteil an der Bevölkerung.

Auch bei Nachrichten erhält der Sender den Zuschauer-/Beliebtheitsbonus, während der Charakter für die redaktionelle Arbeit belohnt wird.

## 4. Vorgeschlagene Senderfähigkeiten (Fabians Ideen)

Die Prozentwerte sind gewünschte Größenordnungen; Rangsystem und Freischaltbedingungen sind offen.

### 4.1 Beliebter Sender
- 5–10 % geringerer Imageverlust.
- 5–10 % höhere Werbeeinnahmen.
- Wirkt auf die jeweiligen Änderungen/Einnahmen, nicht pauschal auf den vorhandenen Imagestand.

### 4.2 Trendy
- 5–10 % zusätzliche fiktive Einschaltquote.
- Die effektive Quotenwertung darf nach Fabians Idee auch über 100 % steigen.
- Keine Zuschauer werden deswegen den konkurrierenden Sendern abgezogen.
- Der Zusatz wird als über das normale System hinausgehende Reichweite erklärt (z. B. internationale Aufmerksamkeit).
- Die echte lokale Verteilung und die effektive Bonuswertung müssen getrennt betrachtet werden.
- Ob der Bonus relativ oder in Prozentpunkten wirkt, sowie welche Systeme ihn nutzen, ist noch offen.

### 4.3 International bekannt
- 5–10 % zusätzliche fiktive Zuschauer außerhalb des eigentlichen Sendegebiets.
- Hier geht es ausdrücklich um zusätzliche absolute Zuschauer, nicht lediglich eine höhere angezeigte Prozentquote.
- Keine Umverteilung von Zuschauern der Konkurrenz.
- Berechnungsbasis, Geltung für Werbeziele und Statistiken sind noch festzulegen.

**Abgrenzung:** Trendy verändert nach dem vorgeschlagenen Modell die effektive Quotenwertung; International bekannt erhöht die absolute Zuschauerzahl. Ob beide Effekte gekoppelt werden oder auf unterschiedliche Auswertungen wirken, muss noch besprochen werden. Die reale Verteilung darf dabei nicht versehentlich über 100 % geraten; eine Bonuskennzahl über 100 % ist von einem echten Marktanteil zu unterscheiden.

### 4.4 Nachrichtensender
- 5–10 % höherer Bonus, den Nachrichten für das Folgeprogramm erzeugen.
- Bei Ausfall bzw. Zerstörung des Nachrichtenstudios durch Duban oder vollständig veralteten/abgelaufenen Nachrichten sollen trotzdem fiktive Ersatznachrichten mit 10 % Wertung gezeigt werden.
- Genaue Anwendung des 10-%-Ersatzwertes, ausgelöste Bedingungen und Behandlung einzelner leerer Plätze sind noch zu definieren.
- Die bestehende Brückenfunktion der Nachrichten soll erhalten bleiben.

### 4.5 Live-Spezialist
- Für Live-Formate jeweils **+5 bis +10 Prozentpunkte** auf Tempo, Kritik und Zuschauerwertung.
- Es sollen absolute Punkte addiert werden, keine Multiplikation des bereits vorhandenen Werts.
- Beispiel bei 30 % Kritik: +10 Prozentpunkte = 40 %, nicht 33 %.
- ChatGPT schlägt vor, die wirksamen Werte zu modifizieren, ohne die permanenten Datenbankwerte bei jeder Ausstrahlung erneut zu erhöhen. Ob eine Obergrenze von 100 % gilt und ob die Boni bei Produktion oder Ausstrahlung angewendet werden, bleibt offen.

### 4.6 Werbegenie
- 5–10 % geringere erforderliche Zuschauerzahl pro Werbeausstrahlung.
- Erhöhter Bonus, wenn ein Film im Programmplan mittels Eigenwerbung vorab angekündigt wird; genaue Stärke noch offen.
- 5–10 % höhere Einnahmen durch Dauerwerbesendungen und Sendungen, die selbst Geld einbringen (beispielsweise TED am Morgen).
- Die tatsächliche Vertragsanforderung, Anzeige und Prüfung müssen konsistent bleiben; bereits laufende Verträge sind ein Sonderfall.

### 4.7 Notfallplan
Späte bzw. letzte Senderfähigkeit.

Wenn im laufenden Programm kein regulärer Film bzw. kein reguläres Programm läuft, wird automatisch ein fiktives Ersatzprogramm dargestellt und berechnet, mit jeweils:
- Aktualität: 10 %
- Zuschauerwertung: 10 %
- Tempo: 10 %
- Kritik: 10 %

Der Zweck ist die Vermeidung eines vollständig leeren Sendebetriebs, nicht die Erzeugung eines gleichwertigen Ersatzes für gekaufte Lizenzen. Die vier Werte sind Fabians konkrete Idee (10 % auf den jeweiligen Wertungen, nicht 10 % reale Quote).

Offen: Auslösung bei technischer Störung, bei bewussten Lücken, bei abgebrochenen Programmen oder nur ausgewählten Fällen; Werbung, Zuschauerfluss, Image, Kosten, Erfahrung, Besitz einer Lizenz und grafische Darstellung. Keine Überschreibung gültiger regulärer Programme.

## 5. Wechselwirkungen und Balancing

| Kombination | Erwartete Wirkung |
|---|---|
| PR-Liebling + Beliebter Sender | Verstärkte Werbeeinnahmen |
| Gesicht des Senders + Beliebter Sender | Mehr Imagegewinn und geringerer Imageverlust |
| Studiovertreter + Live-Spezialist | Günstigere und hochwertigere Live-Produktionen |
| Studioveteran + Live-Spezialist | Schnellere Produktionen und höhere Live-Wertungen |
| PR-Liebling + Werbegenie | Geringere Werbeziele bei höheren Erlösen |
| Trendy + International bekannt | Kombination aus zusätzlicher Quotenwertung und Zusatzpublikum |

Synergien sind erwünscht, aber Addition oder Multiplikation, Obergrenzen und Rückkopplungen sind vor der Freigabe zu prüfen. Wichtig: Fähigkeiten, die Einkommen erhöhen und zusätzliche EXP beschleunigen, können zu einer starken selbstverstärkenden Entwicklung führen. Dasselbe gilt in Verbindung mit Prime-Tagen, Pay-TV/VoD und Kultmechaniken.

## 6. Offene Entscheidungen EXT-015

- Bezugsgröße des Zuschauerbonus, Rangsystem und Fertigkeitspunkte
- Vergabe für Serien, Wiederholungen und Notfallprogramme
- Freischaltlevel und Verzweigungen des Sender-Fähigkeitenbaums
- Reale vs. fiktive Quote, Anrechnung bei Werbung, EXP und Statistiken
- Wirkungsgrenzen für Live-Spezialist, Nachrichten- und Werbegenie
- Anwendbarkeit für KI-Sender: gleiche Regeln, vereinfachte KI-Fähigkeitenauswahl oder andere Lösung
- Darstellung und Speicherung von Senderlevel und Fähigkeiten

---

# Gemeinsame EXP- und Levelkurve (EXT-014/015)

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

## Einfluss des neuen Kalenders (EXT-013)

Im neuen Kalender sind 24 statt 12 Spieltage pro Spieljahr vorgesehen. Bei unveränderten EXP-Ereignissen und täglichen IP-Erträgen könnte damit in einem Spieljahr ungefähr doppelt so viel Entwicklung stattfinden wie zuvor, wenn Anzahl und Ablauf der täglichen Ereignisse vergleichbar bleiben.

Die Progression ist deshalb anhand normaler Spieltage, Prime-Tage und langfristiger Spieljahre zu kalibrieren. Alte Spielstände können ggf. weiterhin einen anderen Kalender verwenden. Keine pauschale Halbierung/Verdopplung von EXP oder IP ohne Messung und Freigabe.

---

# EXT-016 – Forschung und Innovation

## 1. Grundidee (Fabian)

Neben Charakter- und Senderentwicklung soll ein eigenes Forschungssystem implementiert werden. Als Standort bietet sich das vorhandene Archiv an, das eine zusätzliche strategische Funktion erhalten würde. Kein neuer Raum ist zwingend vorgesehen.

Der Spieler wählt einen Forschungsstrang bzw. ein Forschungsgebiet und eine konkrete Forschung aus. Für diese legt er den finanziellen Investitionsgrad pro Spieltag fest. Aus der Investition entstehen Innovationspunkte (IP), die zum Abschluss eines Forschungsprojekts benötigt werden.

Zufällige Ereignisse können den Fortschritt erhöhen (Durchbruch) oder vermindern (Unfall, Rückschlag). Die prozentuale Änderung bezieht sich ausdrücklich auf die **gesamten für das ausgewählte Projekt erforderlichen IP**, nicht auf den bisher erreichten Fortschritt.

Die konkreten Forschungsinhalte sind noch nicht festgelegt. Fabian möchte diese später weiter ausarbeiten.

## 2. Möglicher Spielablauf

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

## 3. Investitionsgrade (reines Testmodell von ChatGPT)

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

## 4. Forschungsereignisse (Fabians Grundregel, ChatGPT-Beispiele)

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

## 5. Mögliche Forschungsgebiete (unverbindlicher Ideenpool von ChatGPT)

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

### Mögliche Verbindungen zu bestehenden Erweiterungen

- EXT-001 Drehbuchautorenbüro: kreative Produktionstechniken.
- EXT-004 Pay-TV/VoD: Verschlüsselung und digitale Medienverarbeitung; historische Freischaltung bleibt zu berücksichtigen.
- EXT-005 Kultstatus: Filmrestaurierung.
- EXT-006 Anlassprogramme und EXT-013 Prime-Tage: saisonale Marktforschung.
- EXT-011 Darstellerentwicklung: mögliche ergänzende Produktionsforschung, aber kein Ersatz für die individuelle Berufserfahrung.

Die Beispiele sind keine beauftragten Forschungsprojekte. Forschung soll langfristig nicht bloß dieselben Prozentboni wie Charakter- und Senderfähigkeiten wiederholen, sondern nach Möglichkeit auch neue Technologien oder Funktionen erschließen.

## 6. Raum und Bedienung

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

## 7. Offene Entscheidungen EXT-016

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

# Gemeinsame spätere technische Prüfung durch Claude

Nach separater Konzeptfreigabe bitte insbesondere prüfen:
- Welche vorhandenen Ereignisse liefern zuverlässig einmalige Abschlussinformationen für Ausstrahlung, Werbevertrag, Kauf, Gewinn, Geschenk und Produktion?
- Wie lässt sich persönliche Spielplanung von Sendererfolg unterscheiden?
- Welche bestehenden Werte können für Nachrichten- und Quotenboni benutzt werden?
- Welche Kosten-, Zeit-, Image- und Werberegeln können unverändert wiederverwendet werden?
- Welche Daten müssen neu gespeichert werden (EXP, Level, Fertigkeiten, Forschungsfortschritt, Investitionen, Ereignisstatus)?
- Kompatibilität mit alten Spielständen und 12-/24-Tage-Kalender; keine unkontrollierten nachträglichen EXP-Gutschriften.
- Testbarkeit, einschließlich wiederholtem Speichern/Laden, langfristiger Simulation, Wirkung auf KI, Abbruchfällen und ausbleibender Mehrfachbelohnung.
- Stabilitäts- und Performanceauswirkungen. Keine Beeinträchtigung der bereits erreichten Absturzkorrekturen.

## Abschlussvermerk für die Projektakte

**EXT-014, EXT-015 und EXT-016 sind als neue, noch nicht freigegebene Konzepte in die Entwicklungsagenda aufzunehmen.** Die hier dokumentierten Wünsche von Fabian sind die aktuelle Ideenbasis; zusätzliche Zahlen, Kurven, Namen und technische Gestaltungsoptionen von ChatGPT sind als Vorschläge gekennzeichnet. Die Umsetzung erfolgt erst, wenn die jeweils konkrete Spielmechanik gemeinsam ausgearbeitet und von Fabian freigegeben wurde. Der aktuelle Arbeitsschritt für Claude ist ausschließlich die Ergänzung der Projektunterlagen.
