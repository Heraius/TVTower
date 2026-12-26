# TVTower – Personal Edition
## EXT-001 · Konzeptprotokoll 02 – Zielgruppen, Franchise, Publikumserfolg und Wirtschaftlichkeit

**Datum:** 26.12.2026  
**Beteiligte:** Fabian (Projektleitung), ChatGPT (Konzeption), Claude (Quellcode/technische Umsetzung)  
**Status:** Konzeptfortschreibung; keine Implementierungsfreigabe.  
**Begleitdokument:** EXT-001_Handout-02_Folgefragen_und_Konzeptentscheidungen.md, aktualisierte Fassung 2.  
**Grundlage:** Claude Handout 01, Fabian/ChatGPT-Designbesprechung, EXT-001 sowie Querbezüge EXT-005, EXT-011, EXT-015, EXT-017.  
**Arbeitsregel:** Die Produktionskette TScript → Studioplanung → Produktion → Programmlizenz bleibt erhalten. Keine zweite Produktionsengine. Fabian entscheidet über Balancing und Freigabe; Claude stellt Codebefunde, Konflikte, Berechnungsbeispiele und Tests bereit. Neue Zahlen unten sind als Vorgabe (V) oder Diskussions-/Testvorschlag (T) gekennzeichnet. Keine Änderung des Spiels allein aufgrund dieses Protokolls.

## 1. Zielgruppenausrichtung und Senderfähigkeiten [V]

Die zuvor diskutierten 25/18/12 % sind die maximalen Boni nach zwei Skillstufen, NICHT die Startwerte. Aus Fabians Absenkung um 10/8/6 Prozentpunkte folgt rechnerisch:

| Rang | Basis | Skill 1 | Skill 2 | Erhöhung je Skillstufe |
|---|---:|---:|---:|---:|
| Primär | 15 % | 20 % | 25 % | +5 Prozentpunkte |
| Sekundär | 10 % | 14 % | 18 % | +4 Prozentpunkte |
| Tertiär | 6 % | 9 % | 12 % | +3 Prozentpunkte |

EXT-015: Arbeitsname „Zielgruppenexperte“, zwei Stufen. Maximal drei priorisierte Zielgruppen; keine doppelte Auswahl; farbliche Unterscheidung zusätzlich zur Textkennzeichnung; höhere Ausrichtung kostet Geld bei der Drehbucherstellung. Andere Zielgruppen erhalten keinen neuen Malus. Der Bonus bezeichnet relative Attraktivität, keine garantierte zusätzliche Zuschauerquote und keine Prozentpunkte Marktanteil.

Technische Sicherung: Die bestehende Bitmaskenregel target_groups (+25 % laut Handout 01) darf nicht zusätzlich auf dieselbe Ausrichtung wirken; die vorhandenen Feinmodifikatoren, überlappende Geschlechts-/Sozialgruppen, Attraktivitätsgrenze 2,0 und OBS-004 müssen beachtet werden. Altbestand unverändert. Vorschlag: für neue eigene Drehbücher den Skillstand beim verbindlichen Abschluss speichern, kein rückwirkender Bonus auf den Bestand; Fabian entscheidet nach Claude-Antwort. Falls Skill zur Sendezeit statt bei der Erstellung wirksam sein soll, Ausrichtung und Senderbonus getrennt speichern und an genau einer Stelle berechnen. Keine doppelte Wirkung bei Produktion, Ausstrahlung, PR oder Reichweitenbonus.

## 2. Kultur: drei unterschiedliche Begriffe [V / offene Codefrage]

Kultur als Programmeigenschaft ist wichtig, auch wegen des Kultur-Sammy. Die kur­sive Bezeichnung „Kultur“ in Datenblättern darf nicht vorschnell als Nebengenre interpretiert werden. Handout 01 fand CULTURE (4), CULT (8), und ein separates Nachrichtenthema Kultur. Claude soll anhand konkreter lokaler Daten und Renderfunktion klären:
- Was erzeugt kursives „Kultur“? Genre, Flag, Tag oder andere Zuordnung?
- Welche Prüfung entscheidet über Teilnahme/Kriterien des Kultur-Sammy? Welche Formate erfüllen sie?
- Ist ein rein kulturell ausgerichtetes Programm mit den vorhandenen Feldern realisierbar, etwa ein Kulturmagazin? Falls kein Hauptgenre Kultur existiert, geeignete bestehende Format-/Genre-/Flag-Kombination vorschlagen, keine künstliche neue Genre-ID ohne Freigabe.
- CULTURE/„kulturell“, CULT/„Kultstatus“ (EXT-005; Aktualität und weitere tatsächlich vorhandene Wirkungen prüfen) und Nachrichtenkategorie strikt auseinanderhalten. Keine automatische Vergabe von Kultstatus aus Kulturflag oder umgekehrt.

## 3. Programmformate und Blockbuster-Ziel [V]

| Format | Blockbuster-Ziel im Drehbuch | Kann außergewöhnliche Blockbuster-artige Bewertung erreichen? |
|---|---|---|
| Spielfilm | Ja | Ja |
| Serie | Offen (ggf. je Episode/Serie, Claude klärt Datenmodell) | Offen |
| Live-Show | Nein | Ja, etwa durch PR/Hype und tatsächliche Resonanz |
| Live-Event | Nein | Ja, etwa durch PR/Hype und tatsächliche Resonanz |
| Reportage | Nein | Nein, keine Blockbuster-Klassifizierung |
| Aufgezeichnete Show | Nein | Nein, keine Blockbuster-Klassifizierung |
| Live-Reportage / hybride Formate | Nein bei Reportage | Nach eindeutiger Klassifikation; Reportage-Regel hat Vorrang |
| Direkte Einnahme-/Call-in-/Gewinnformate | Nein | Nein als Blockbuster-Quotenzugpferd; max. 1 Block |

Für nicht berechtigte Formate ausgegrauter Button mit kurzer Erklärung, sofern in vorhandener GUI sinnvoll; nicht heimlich den gleichen Bonus gewähren. Reportagen und aufgezeichnete Shows dürfen dennoch gute normale Qualität und ihren angemessenen Publikumserfolg erzielen; kein willkürliches Herabsetzen vorhandener Bewertungen. „Blockbuster-Bewertung“ ist zu präzisieren: mögliche Leistungsstufe, nicht automatisch Kultstatus, keine Garantie auf Werbeeinnahmen und nicht einfach gleich outcome. Claude soll alle technisch vorhandenen Formate (auch Dokumentarfilm, LIVEONTAPE, PAID und weitere) und ihre tatsächliche Klassifikation prüfen. Einnahmeformate nur dann begrenzen, wenn sie direkt Geld generieren, nicht jede gewöhnliche Spielshow.

Live-Termine: grundsätzlich feste/flexible Live-Varianten befürwortet. Bestehende Regeln nutzen, Machbarkeit von Vorlauf, verpasster Sendung, Aufzeichnung, Wiederholung klären.

## 4. Fortsetzungen und Franchise-System [V: Wunsch / T: Architektur und Zahlen]

### 4.1 Grundidee

Der Spieler investiert in eine Marke statt nur in einen einzelnen Film. Ein beliebter Vorgänger erzeugt Aufmerksamkeit und hohe Erwartungen. Das Publikum kann enttäuscht werden, auch wenn viel Geld, gute Darsteller und technische Qualität in die Produktion geflossen sind. Eine spätere Fortsetzung kann eine Reihe rehabilitieren. Ein schwacher Vorgänger darf daher weder Dauermalus noch unumkehrbare Sperre erzeugen.

Drei getrennte Dinge:
1. **Handwerkliche Qualität:** vorhandene Tempo-, Kritik-, outcome- und Potenzial-Mechanik, Besetzung, Produktionsschwerpunkte, Firma. Keine zweite Produktionsengine.
2. **Kreative Resonanz:** einmalig festgelegte Wirkung der Geschichte/Idee, die nicht völlig durch Technik, Budget oder Schauspieler kontrollierbar ist. Kein erneutes Würfeln pro Ausstrahlung.
3. **Erwartung und Hype:** vor der Premiere durch Vorgänger, ggf. PR und Bekanntheit. Hype ist Aufmerksamkeit, keine garantierte Zufriedenheit. Guter Vorgänger erhöht Besucherinteresse und Fallhöhe; schlechter Vorgänger führt zu wenig Hype, aber einer Chance auf positive Überraschung.

Diese Trennung vermeidet, dass maximale SFX automatisch ein filmisches Meisterwerk ergeben oder ein misslungener Film bloß durch wiederholtes Ausstrahlen zum erfolgreichen Franchise-Vorgänger umgewürfelt wird.

### 4.2 Minimaler Zustandsautomat (T)

Franchise-ID verknüpft bestehende oder eigene Filme (keine Serienepisoden künstlich missbrauchen). Pro Programm ggf. relation_type (original, sequel, remake, spinoff), parent_programme_id, franchise_id, Reihenposition nur für Hauptreihe. Pro Franchise/Produktion nur notwendige Daten: Rechtebesitz, letzter relevanter Vorgänger, Premiere ausgewertet ja/nein, gespeicherte Resonanz, ggf. begrenzter Markenwert. Für Spin-offs ggf. Abzweig auf Ursprung. Keine komplexe Welt-/Figuren-/Storydatenbank; keine Ableitung allein aus Nummern im Titel.

Berechnungsvorschlag: ein einmal gezogener kreativer Faktor beim verbindlichen Abschluss der Produktion (oder früher beim verbindlichen Drehbuchabschluss, Claude soll passenden Lebenszyklus vorschlagen). Persistieren, kein Neubewürfeln durch Laden, Kopieren, Sendeplanänderung, Ausfall oder weitere Ausstrahlung. Plausible Eingaben: Genre-/Längenpassung, sinnvolle Rollen, Verhältnis Wunschwerte zu Planung, optional Franchise-Genre-Kontinuität; reine ungewöhnliche Genre-Kombination ist kein pauschaler Malus. Begrenztes Restrisiko bleibt unabhängig von maximaler Produktionsqualität. Keine reale semantische Bewertung frei geschriebener Geschichten versprechen. Testergebnis bestimmt eine begrenzte Abweichung im Zuschauererlebnis, nicht automatisch eine Verschlechterung sämtlicher technischer Werte. Der Einfluss darf nicht bereits im outcome enthalten sein und erneut über Qualitäts-/Quotenmultiplikatoren angewandt werden.

Zunächst testen, nicht als festes Balancing implementieren: neutrale kreative Abweichung meist nahe 0; seltene Abweichung z. B. ±15 Punkte, außergewöhnliche Flops bis −25 bzw. positive Überraschungen bis +20 Punkte auf einer separaten normierten Resonanzskala 0–100. Eine 90er Produktion kann daher eine deutlich schlechtere Geschichte und Publikumsresonanz haben; besonders hohe Erwartungen verschlechtern den Abstand zwischen Versprechen und Ergebnis, nicht künstlich durch höhere Flopwahrscheinlichkeit plus abermaligen Malus. Claude soll untersuchen, ob vorhandene outcome-Mechanismen ausreichen, um den Effekt einmalig abzubilden, oder ob eine getrennte, kompakte Resonanzgröße sauberer ist.

### 4.3 Premierenauswertung, Hype und Folgefilm (T)

- Vor der ersten vollständigen, regulären Ausstrahlung: Hype als befristete Aufmerksamkeit. Zwei getrennte Komponenten (Franchise und verfügbare PR) nur einmal in vorhandene Attraktivitätsberechnung einfließen lassen; Gesamtobergrenze testen. Bei sehr starkem Vorgänger beispielsweise +15–25 % relative Aufmerksamkeit, durchschnittlich +0–5 %, enttäuschender Vorgänger +0 %. Diese Zahlen sind ausschließlich Testannahmen. Neubewürfeln/Neuaktivieren durch wiederholte Ausstrahlung oder Verschieben verhindert; bei verpasster/abgebrochener Premiere nicht als Flop werten. Hype darf echten Marktanteil nicht über 100 % erzeugen.
- Erwartung hängt am zuletzt relevanten Vorgänger; optional kleiner gedeckelter Anteil der historischen Markenstärke, kein Aufsummieren aller alten Blockbuster. Bei Flop dämpft der jüngste Film die Wirkung stark; keine dauerhafte Strafe und kein automatischer Hype für Teil 3. Eigenständiges PR bleibt möglich.
- Bei der ersten erfolgreichen vollständigen Ausstrahlung eine einfache dauerhafte Premiereneinstufung (z. B. enttäuscht / solide / begeistert) speichern. „Erfolgreich“ hier bedeutet technisch vollständig ausgestrahlt, nicht automatisch gute Resonanz. Die Bewertung basiert auf kreativer/inhaltlicher Resonanz und tatsächlich beobachteter Zuschauerleistung relativ zu vergleichbaren Rahmenbedingungen (Reichweite, Genre, Slot, Konkurrenz, Aktualität; Claude soll geeignete vorhandene Referenzdaten finden). Keine rohe absolute Quote als alleiniger Bewertungsmaßstab; ein kleiner Sender oder Nachttermin sind nicht automatisch Flops. Wenn keine sinnvolle Referenz vorhanden, lieber eine robuste, transparente Resonanzlogik als erfundene präzise Prognose.
- Hohe Erwartung: gleiche Qualität kann einen enttäuschenden Folgefilm ergeben, ohne dass seine handwerklichen Werte nachträglich manipuliert werden. Hype ist für eine Premiere nützlich, schlechte Mundpropaganda dämpft spätere Attraktivität/Franchise-Hype begrenzt; keine permanenten mehrschichtigen Mali. Erstbewertung bleibt historisch erhalten, spätere wirtschaftliche Erholung oder Kultstatus separat erfassen. Schlechte Premiere trotz hoher Erstquote möglich. Die ersten Zuschauer können durch Hype gewonnen worden sein; nächste Ausstrahlung verliert den einzigartigen Premierebonus.
- Spätere Ausstrahlungen dürfen Gewinn, Bekanntheit und Kult (EXT-005) verändern. Kein Wiederholen, um die ursprüngliche Bewertung oder Premiere-Hype zu resetten. Neue Fortsetzung bewertet sich unabhängig; ein guter Film kann die Marke wiederbeleben.
- Möglichst kurze Auswertungsanzeige: „Vorgänger sehr erfolgreich“, „Hohe Erwartungen“, nach Ausstrahlung „Publikum enttäuscht / Erwartungen übertroffen“ mit begrenzter verständlicher Erklärung; keine versteckte Zukunftsgarantie.

Illustrative, NICHT aus Quellcode berechnete Testwerte auf einer Resonanzskala 0–100:
| Film | Erwartung | Handwerk | Kreative Abweichung | Beispielresonanz | Reaktion | Hype beim nächsten Film |
|---|---:|---:|---:|---:|---|---|
| Teil 1 | 60 | 82 | +6 | 88 | Überraschungserfolg | stark |
| Teil 2 | 90 | 92 | −25 | 67 | trotz hoher Produktionsqualität deutlich unter Erwartung; schlechte Mundpropaganda | keiner aus letztem Vorgänger |
| Teil 3 | 55 | 76 | +7 | 83 | Erwartungen übertroffen, Marke erholt sich | wieder möglich |

Das Beispiel zeigt eine denkbare einfache Relation Resonanz = normierte Qualitätsbasis + kreativer Faktor; ist **keine freigegebene Formel** und keine Behauptung, dass 67 zwingend Flop bedeutet. Ob die Ausstrahlung wirtschaftlich floppt, wird separat ermittelt. Erwartung beeinflusst die Reaktion, nicht zusätzlich alle Produktionswerte. Ein Film mit geringer Kritik kann dennoch Kult oder Publikumserfolg erreichen; diese Eigenschaften nicht gleichsetzen.

### 4.4 Filmrechte, Fortsetzungen bestehender Filme und Crew [V / T]

Vorgabe: bereits existierende Titel nicht als unverbundenes neues Drehbuch duplizieren. Bestehende Filmreihen fortsetzen dürfen, wenn die vorherigen vorhandenen Folgen vollständig ausgestrahlt wurden und die relevante Vorlage Kultstatus und/oder Blockbusterstatus besitzt. Filmrechte für Fortsetzung/Remake/Spin-off müssen im Spiel erworben werden; reguläre Sendelizenz ist nicht automatisch Fortsetzungsrecht. Die Rechte müssen nicht realweltliche Rechte darstellen; rein spielinterne Mechanik auf lokalen autorisierten Daten. Eigene Produktionen sollen sinnvoll ihre eigenen Fortsetzungsrechte behalten (T; Claude prüft Lizenzmodell). Keine kostenlosen Kontakte, kein garantierter Hype, keine kostenlose Spitzencast-Besetzung.

Kritischer Designpunkt: Die Zugangsvoraussetzung darf nach einem misslungenen Teil 2 nicht Teil 3 dauerhaft verbieten. Vorschlag: Qualifikation bei erstmaliger Lizenzierung anhand eines berechtigten Franchise-Ursprungs bzw. eines bereits erfolgreichen Kult-/Blockbuster-Films; späterer Flop nimmt nicht die erworbenen Rechte. Relevante Vorgänger müssen ausgestrahlt sein, nicht erneut Kult werden. Claude klärt, wie man alle zum Spielzeitpunkt veröffentlichten Teile identifiziert, ob der eigene Sender sie vollständig ausgestrahlt haben muss (empfohlen, aber offen), welche Reihenfolge gilt und wie zukünftige/unverfügbare Datenbankfilme behandelt werden. Keine automatische weltweite Sperre durch zukünftige Titel. Rechterwerb ggf. gebührenpflichtig je Projekt oder Franchise; Kostenmodell und Besitzdauer offen.

Crew-Wiederverwendung: Anzeige von bisherigen Regisseuren, Darstellern und jeweiligen Rollen aus dem Vorgänger, optionale Übernahme in die vorhandene Besetzungsplanung. Verfügbarkeit, Lebensalter, Berufe, Kosten, Erfahrung und alle bestehenden Eignungsregeln bleiben. Alternative Besetzung möglich; kein Erfahrungsboost nur durch Wiederverwendung. Ob Kontinuität eine kleine Resonanzwirkung hat, offen; keine doppelte Wirkung auf bestehenden Bekanntheitsfaktor.

### 4.5 Spin-off und Remake (T)

Ja, Spin-offs sind sinnvoll, solange sie dieselbe Datenstruktur benutzen. Fortsetzung = neue Hauptreihenposition; Spin-off = eigenständiger Ableger mit Referenz zum Ursprung, optional eigene Linie; Remake = neue Interpretation eines bestehenden Werkes, kein automatisches nächstes Kapitel. Alle benötigen dieselben Namens-/Rechte-/Eignungsprüfungen, jedoch unterschiedliche Erwartungen. Ein Ableger profitiert höchstens begrenzt von der Muttermarke; Testvorschlag 50 % des vergleichbaren Franchise-Hypes, kein automatischer voller Bonus. Remake-Erwartung orientiert sich am Original, kein automatisch neuer Kultstatus. Ob alle vorherigen Hauptteile auch für Remakes/Spin-offs Voraussetzung sind, Fabian entscheidet nach Claude-Antwort; keine Umgehung über Typwechsel. V1 nur Franchise-/Rechte-Datenmodell und eigene Fortsetzungen, V2 bestehende Filmreihen samt Rechteerwerb, V3 Remake/Spin-off falls Aufwand vertretbar. IDs statt Titelparsing, keine zusätzlichen Storybäume. Reihenfolge ist Umsetzungsvorschlag, nicht Freigabe.

## 5. Titel, Beschreibung und persönliche Note [V / T]

Persönliche Kreativität ist Kern des Büros. Standard: Titel selbst eingeben; optionaler Button „Titel vorschlagen“ als Komfort, nur falls Fabian nach technischer Prüfung zustimmt. Kein automatischer Titelzwang, keine fertigen erfolgreichen Gratisdrehbücher. Leere Beschreibung darf einmalig durch vorhandene Vorlagen und Genre-/Format-/Titelvariablen sinnvoll ergänzt und anschließend bearbeitet werden. Kein externes KI-System vorausgesetzt, keine unzutreffende Behauptung echter semantischer Titelinterpretation.

Titelprüfung: vorhandene lokalisierte Titel, Originaltitel (EXT-017), eigene Drehbücher und Produktionen berücksichtigen. Gleiche Zeichenfolge nach vorsichtiger Normalisierung (Groß-/Kleinschreibung, Rand-Leerzeichen, ggf. Unicode) blockieren, keine unsicheren unscharfen Ähnlichkeiten automatisch verbieten. Berechtigte Remakes/Fortsetzungen/Ableger über explizite Beziehung und Rechte, nicht über bloßes Anhängen einer Zahl oder „Remake“. Schon vorhandene Originaltitel dürfen bei lizenzierter Neuinterpretation nur nach klarer Eindeutigkeitsregel verwendet werden. Keine fremden Titel/Personen ins Projekt importieren; vorhandene Daten nutzen und Rechte rein spielintern modellieren.

## 6. Wirtschaftlichkeit und unternehmerisches Risiko [V]

Eigenproduktionen sind Investitionen, keine sichere Geldquelle. Kosten: Drehbuch, Zielgruppen, Blockbuster-Auftrag, Rechte, Besetzung/Produktion, PR, ggf. Rechteerneuerung; Einnahmen: nachweislich zurechenbarer Anteil abgeschlossener Werbeverträge, direkte programmbedingte Einnahmen, ggf. Lizenzverkauf/weitere vorhandene Erlöse. Keine doppelte Zählung desselben Vertrags oder derselben Zahlung. Reguläre Werbeeinnahmen nicht einfach jedem ausgestrahlten Film voll zuordnen, wenn mehrere Sendungen den Auftrag erfüllen; Claude klärt Kosten- und Erlösereignisse. Falls Zurechnung nur Näherung möglich, eindeutig als Schätzung markieren. Opportunitätskosten des Slots optional separat statt fiktiver Geldabbuchung. Break-even und Premiere-/Publikumserfolg getrennt.

Beispiel mit fiktiven Spielgeldbeträgen (keine Balancevorgabe):
| Posten | Betrag |
|---|---:|
| Drehbuch, inkl. Ausrichtung | 70.000 |
| Filmrechte | 50.000 |
| Produktion | 400.000 |
| PR | 80.000 |
| Gesamtkosten | 600.000 |

| Ausstrahlung | Zurechenbarer Nettoerlös dieses Durchlaufs | Kumuliert | Saldo nach Investition |
|---|---:|---:|---:|
| 1 | 230.000 | 230.000 | −370.000 |
| 2 | 145.000 | 375.000 | −225.000 |
| 3 | 100.000 | 475.000 | −125.000 |
| 4 | 75.000 | 550.000 | −50.000 |
| 5 | 60.000 | 610.000 | +10.000 |

Eine andere Produktion kann auf der ersten Ausstrahlung Gewinn erzielen, eine weitere niemals amortisieren. Absolut kein künstlich garantierter Gewinn nach fünf Ausstrahlungen. Hohe Ausgaben erhöhen Risiko; Werbeziele, Wiederholungsrechte und sinkende Aktualität begrenzen Erlöse. Die Rechenanzeige ist optional (T), zunächst ausreichende Debug-/Testauswertung. Keine Änderung des bestehenden Geldflusses nur zur Einführung einer Statistik.

## 7. Fortgeltende Regeln und nächste Schritte

- Tempo, Kritik, Potenzial einstellbar; outcome automatisch/indirekt. Blockbuster-Auftrag teuer, einmalige Verbesserung der Chancen, kein kaufbarer Maximalwert. EXT-011 Schulungen bleiben separat.
- Serienepisoden 1–3 Blöcke; Filme genreabhängig (Monumental 3–6, Dokumentation 1–4). Mischgenregewichtung beibehalten; Indexfehler und sonstige OBS nur nach Freigabe.
- Custom-Script-Archiv plus normale Spielstandpersistenz; keine Gratislizenzen durch Import. Titel, Referenzen, Rechte und einmalige Zufallswerte dauerhaft und eindeutig speichern. Kein Umbau vorhandener Raumgrafik/Animation. Bestehende GUI-Komponenten nutzen, klare Erklärungen und Hilfe.
- Claude beantwortet das aktualisierte Handout 02 zuerst anhand Quellcode und lokaler Daten. Keine Implementierung. Ergänzungsvorschläge, Risiken und Testfälle ausdrücklich von Codefakten trennen.
- Technische Tests: Altspielstand ohne neue Daten; neue Drehbücher und Serien; Zielgruppen 0/1/2 Stufen plus überlappende Gruppen; gültige/ungültige Filmrechte; erster Erfolg → Folgeflop → Wiederaufstieg; gleiches Drehbuch bei schwacher/starker Besetzung; Hype vor und nach Premiere; unterbrochene Ausstrahlung; Laden/Speichern/Mehrfachauslösung; Crew nicht verfügbar; identische Titel/Originaltitel; nicht berechtigte Formate; Profit auf erster, fünfter oder keiner Ausstrahlung. Keine ungeprüfte globale Balancingänderung.
