# Briefing für ChatGPT – EXT-005/006: Kultstatus und Anlass-Programme

**Projekt:** TVTower – Personal Edition (Fork von TVTower, Hommage an Mad TV)
**Von:** Claude (technischer Hauptentwickler) für Fabian (Projektleiter) → ChatGPT (Game Design)
**Stand:** 16.12.2026 · **Status:** Ideensammlung, **keine** Umsetzungsfreigabe
**Zusammenhang:** Ergänzt das Briefing EXT-004 (Pay-TV/VoD). Eine mögliche gemeinsame Klammer ist ein Raum „Rechte & Vermarktung“.

---

## 1. Deine Rolle in dieser Runde

Bitte entwickle mit Fabian ein **Spielkonzept** dafür, wie Filme und Serien **Kultstatus** haben, bekommen und nutzen, und wie **Anlass-Programme** funktionieren (Silvester, Weihnachten …). Gesucht sind Regeln, Spielablauf und Balancing-Ideen, **kein Programmcode**.

Bitte unterscheide klar:
- **Muss** (Kern)
- **Kann** (spätere Ausbaustufen)
- **Offene Fragen**, die Fabian entscheiden muss

## 2. Kurz zum Spiel

- Wirtschaftssimulation: 4 Fernsehsender (1 Mensch, 3 KI) in einem Hochhaus, Start 1985. Ein Spieltag entspricht grob einem Monat, ein Spieljahr also etwa 12 Spieltagen.
- Einnahmen fast nur aus **Werbung**. Werbeverträge verlangen eine Mindestquote.
- Filme und Serien sind **Lizenzen**, die man kauft (Filmhändler, Auktion). **Jedes Programm gibt es nur einmal**, es gehört immer genau einem Sender.
- Grundprinzip: Programme **nutzen sich ab**. Wer gute Quoten will, muss regelmäßig neue Ware kaufen oder produzieren.

## 3. Wie Aktualität und Qualität heute funktionieren (von Claude im Code geprüft)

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

## 4. Fabians Leitlinien (bereits entschieden)

1. **Den vorhandenen Kult-Effekt behalten** und gezielt verbessern (ein pauschaler 50-%-Bonus wurde verworfen, weil zu stark).
2. Die **maximale Aktualität eines Kultfilms fällt nie unter 25 %**.
3. **Blütezeit 5 bis 25 Jahre nach Erscheinen:** In diesem Alter soll Kult den größten Vorteil bringen. Nuancen sind erlaubt, z. B. eine längere Blütezeit durch passende Ausstrahlungen.
4. **„Je öfter gesendet, desto kultiger“, aber „oft“ ist relativ:** Beispiel *Dinner for One*, jedes Jahr zu Silvester. Regelmäßigkeit zählt, nicht Dauerbeschallung.
5. **Kult ist grundsätzlich vorgegeben** (Datenbank), soll aber auch **erworben** werden können, **ohne dass es falsch wirkt**:
   - Eine Talkshow wie „Talk um 10 Spezial“ darf **nie** Kult werden.
   - Ein Filmklassiker wie „Zugeinfahrt in den Bahnhof“ (Anfänge des Films) verdient Kult.
   - Es gibt Filme, die nie Kult sein können, und andere, die es verdient hätten.
6. **Idee:** ein **Raum im Hochhaus, in dem man Kultstatus erkaufen** kann, wenn die Voraussetzungen erfüllt sind, eventuell **nur für den Spieler**.

## 5. Vorschläge von Claude als Diskussionsgrundlage

- **Kult-Potenzial in der Datenbank:** Jedes Programm wird gekennzeichnet, ob es Kult werden *kann*. Talkshows, Nachrichten, Dauerwerbesendungen und Live-Sendungen grundsätzlich nicht. Die 905 Kult-Titel sind der Ausgangspunkt.
- **Kult durch gut verteilte Ausstrahlungen:** Eine Ausstrahlung zählt für den Kultaufbau nur, wenn seit der letzten zählenden **genug Zeit** vergangen ist (z. B. 1 Spieljahr) **und** die Quote gut war. Ständiges Senden nutzt weiterhin ab.
- **Anlass-Programme (EXT-006):** Kennzeichnung „Anlass“ (Silvester, Weihnachten, Ostern, Sommer …). Zur passenden Zeit wirken sie deutlich stärker und nutzen sich kaum ab, außerhalb schwächer. Wer sie jedes Jahr zum Anlass sendet, baut eine **Tradition** auf, der natürlichste Weg zu Kult.
  - Weil jedes Programm nur einem Sender gehört, wird ein Silvester-Klassiker zum **begehrten Recht** (Wettbewerb unter den Sendern statt „läuft überall“).
- **Kult-Agentur (Fabians Raumidee):** z. B. Fanclub- oder Werbeagentur mit Retro-Nacht, Fanclub-Gründung, Kino-Wiederaufführung. Kostet Geld und klappt nur bei erfüllten Voraussetzungen. Mehr Geld erhöht höchstens die Chance, macht aber nie einen Film ohne Kult-Potenzial zu Kult.
- **Balancing-Leitplanken:**
  - Kult darf das Grundprinzip „Programme nutzen sich ab, man muss Neues kaufen“ **nicht aushebeln**. Wichtig, weil jedes sechste Programm Kult ist.
  - Mehr Wirkung sollte einen Preis haben (Kaufpreis, Agenturkosten, Wartezeit).
  - Wenige, verständliche Regeln, die der Spieler im Datenblatt nachvollziehen kann.

## 6. Leitfragen

1. Wie sieht die **Kurve** für Kultfilme über das Alter aus (vor 5 Jahren, Blütezeit 5–25 Jahre, danach)? Wie stark ist der Vorteil in der Blütezeit?
2. Wie genau macht **regelmäßiges Senden** einen Film kultiger? Wie viel Abstand ist „regelmäßig“? Gibt es eine Obergrenze?
3. Welche **Voraussetzungen** muss ein Film erfüllen, um Kult zu werden (Alter, Kritik, Quote, Genre, Anzahl gut verteilter Ausstrahlungen)?
4. **Anlass-Programme:** Welche Anlässe? Wie stark der Bonus? Wie entsteht Tradition? Was passiert, wenn man einen Anlass-Klassiker zur falschen Zeit sendet?
5. **Kult-Agentur:** Was genau kauft man (Aktionen, Kampagnen)? Was kostet es? Gibt es ein Risiko (Aktion floppt)? Nur Spieler oder auch KI?
6. Wie zeigt man Kult und Tradition **im Datenblatt**, damit der Spieler die Wirkung versteht?
7. Kann ein Film Kultstatus auch **verlieren** (z. B. Jahrzehnte lang nicht gesendet)?

## 7. Was Claude als Ergebnis braucht

1. Kurzbeschreibung des Konzepts (1 Absatz)
2. Regeln mit Vorschlägen für Größenordnungen (Muss/Kann)
3. Ablauf aus Spielersicht, getrennt nach Kult und Anlass, jeweils als nummerierte Schritte
4. Raumkonzept Kult-Agentur (Funktion, Lage, Charaktere, Interaktionen). Grafiken bitte **erst**, wenn Claude die technischen Maße geliefert hat
5. Offene Entscheidungen für Fabian

Danach prüft Claude Machbarkeit, Aufwand, Auswirkungen auf bestehende Spielstände und KI und erstellt die technische Spezifikation.
