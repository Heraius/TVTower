# Briefing für ChatGPT – EXT-004: Pay-TV und Video-on-Demand

**Projekt:** TVTower – Personal Edition (Fork von TVTower, Hommage an Mad TV)
**Von:** Claude (technischer Hauptentwickler) für Fabian (Projektleiter) → ChatGPT (Game Design / Grafik)
**Stand:** 15.12.2026 · **Status:** Ideensammlung, **keine** Umsetzungsfreigabe

---

## 1. Deine Rolle in dieser Runde

Bitte entwickle mit Fabian ein **Spielkonzept** für Pay-TV und später Video-on-Demand (VoD) in TVTower. Gesucht sind Spielmechanik, Spielablauf, Balancing-Ideen und Raumgestaltung, **kein Programmcode**. Das Ergebnis geht über Fabian zurück an Claude zur technischen Prüfung.

Bitte unterscheide in deinem Konzept klar:
- **Muss** (Kern, damit es überhaupt Spaß macht)
- **Kann** (spätere Ausbaustufen)
- **Offene Fragen**, die Fabian entscheiden muss

## 2. Kurz zum Spiel (für den Kontext)

- Wirtschaftssimulation: Bis zu 4 Fernsehsender (1 Mensch, 3 KI) konkurrieren in einem Hochhaus. Spielbeginn standardmäßig 1985, ein Spieltag entspricht grob einem Monat der Spielzeit.
- Einnahmen bisher **nur aus Werbung** (Werbeverträge mit Mindestquote) plus Nebeneinnahmen. Ausgaben: Lizenzen, Sendemasten, Personal, Produktionen, Miete.
- Programm: Filme/Serien als **Lizenzen** (Kauf beim Filmhändler oder per Auktion, teils mit Ausstrahlungslimit), **Eigenproduktionen** im Studio, Nachrichten, Live-Sport.
- Zuschauer sind in **Zielgruppen** aufgeteilt: Kinder, Teenager, Hausfrauen, Angestellte, Arbeitslose, Manager, Rentner, jeweils nach Geschlecht. Genres und Uhrzeiten wirken unterschiedlich auf diese Gruppen.
- Reichweite über **Antennen, Kabelnetze und Satelliten**. Satelliten starten im Spielverlauf nach und nach (zeitliche Entwicklung ist also schon ein Spielprinzip).
- Räume im Hochhaus können **gemietet** werden (Raumvermittlung ist vorhanden, Räume haben Miete).
- Stil: Pixelgrafik und Humor wie bei Mad TV. Neue Räume müssen optisch zum vorhandenen Stil passen.

## 3. Fabians Idee (sinngemäß)

> Im Programmplaner gibt es rechts einen sechsten Knopf „Kommt noch ;-)“, der nichts tut. Er sollte eine Funktion bekommen, die zum Fernsehsender passt, entweder direkt im Programmbildschirm oder als Funktion im Büro.
>
> Idee: **Pay-TV** und später **VoD**, und zwar **zeitlich passend zur Geschichte**. Zuerst darf man Pay-TV bekommen (wie damals Premiere), viel später VoD.
>
> Dafür ein **eigener neuer Raum im Hochhaus**, in dem man **extra Lizenzen** für Pay-TV/VoD erwirbt, eventuell **gegen Miete** statt Kauf.
>
> Sorge: Das **Balancing** wird schwer, wenn man Lizenzen mietet und zusätzlich Abo-Kunden bekommt. Es soll **minimalistisch in der Bedienung, aber inhaltlich umfangreich** sein.

## 4. Historischer Rahmen (recherchiert, Deutschland)

| Jahr | Ereignis | Mögliche Bedeutung im Spiel |
|---|---|---|
| 1986 | Teleclub startet in Deutschland als kleines Kabel-Pilotprojekt in Hannover (Abo 29 DM/Monat) | frühestmöglicher Pay-TV-Versuch, nur über Kabel, wenige Kunden |
| 28.02.1991 | **Premiere** startet als erster deutscher Pay-TV-Sender, übernimmt die Teleclub-Abonnenten (ca. 100.000); ab 02.03.1991 Bundesliga live | „Pay-TV-Lizenz“ wird verfügbar; Sport als Zugpferd |
| 1996–1999 | Digitales Pay-TV (DF1), 1999 Fusion zu „Premiere World“ | Ausbaustufe: digitale Pakete, mehr Kanäle |
| 2003 / 2006 | Erste Online-Videotheken (Videoload der Telekom 2003, maxdome 2006) | **VoD** wird freigeschaltet |
| 2014 | Netflix startet in Deutschland | VoD-Boom, Konkurrenzdruck auf lineares Fernsehen |

Quellen: bpb-Chronik Premiere/Sky; TECHBOOK (Teleclub); DIGITALFERNSEHEN.de; ProSiebenSat.1-Pressemitteilungen (maxdome); HORIZONT (Videoload); Filmuniversität Babelsberg (Netflix-Start). Die Jahreszahlen dürfen im Spiel natürlich vereinfacht oder leicht verschoben werden.

## 5. Was technisch schon vorhanden ist (von Claude geprüft)

Darauf kann ein Konzept aufbauen, ohne Neues erfinden zu müssen:
- **Raumvermietung** mit Miete pro Raum → ein Pay-TV/VoD-Raum ist technisch gut machbar.
- **Lizenzsystem** mit Ausstrahlungslimits und Preisen → „Pay-TV-Rechte“ könnten eine Erweiterung bestehender Lizenzen sein statt eines komplett neuen Systems.
- **Zeitgesteuerte Freischaltung** (Satelliten starten nach und nach) → Pay-TV ab ~1991, VoD ab ~2006 ist abbildbar.
- **Zielgruppen und Genre-Vorlieben** → Abo-Kunden können aus bestehenden Zuschauerdaten abgeleitet werden.
- **Kabelnetze/Satelliten** → Pay-TV könnte z. B. nur über Kabel/Satellit empfangbar sein (historisch korrekt).
- **Finanzbildschirm/Statistiken** → neue Einnahmenart „Abo-Erlöse“ ist darstellbar.
- Der sechste Knopf im Programmplaner hat einen Platz, eine Grafik und einen Klick-Handler, aber derzeit keine sichtbare Funktion. Er kann frei belegt werden.

Projektregel: **Kein unnötiges Parallelsystem.** Bestehende Systeme sollen möglichst wiederverwendet werden.

## 6. Leitfragen für das Konzept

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

## 7. Zusätzliche Ideen für den sechsten Knopf (Alternativen, falls Pay-TV woanders hin soll)

- **Zuschauerpost/Senderimage:** Briefe und Anrufe der Zuschauer zu den letzten Sendungen; zeigt Stärken und Schwächen nach Zielgruppe; humorvoll im Mad-TV-Stil.
- **Marktforschung/Konkurrenzbeobachtung:** Was senden die Gegner wann, welche Zielgruppen haben sie?
- **Sendeplan-Vorlagen:** Wiederkehrende Tagesabläufe speichern und anwenden (Bedienkomfort).
- **Pay-TV-Programmplan** (wenn Pay-TV ein eigener Kanal wird).

## 8. Was Claude als Ergebnis braucht

1. Kurzbeschreibung des gewählten Konzepts (1 Absatz)
2. Spielablauf aus Spielersicht (nummerierte Schritte)
3. Liste der neuen Regeln/Werte (Muss/Kann), mit Vorschlägen für Größenordnungen
4. Raumkonzept (Funktion, Lage im Hochhaus, Charaktere, Interaktionen); Grafiken bitte **erst**, wenn Claude die technischen Maße geliefert hat
5. Offene Entscheidungen für Fabian

Danach prüft Claude Machbarkeit, Aufwand und Einbindung in den vorhandenen Code und erstellt die technische Spezifikation sowie die Grafikvorgaben (Asset-Spezifikation).
