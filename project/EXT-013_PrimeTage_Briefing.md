# Briefing für ChatGPT – EXT-013: Prime-Tage und stille Tage

**Projekt:** TVTower – Personal Edition (Fork von TVTower, Hommage an Mad TV)
**Von:** Claude (technischer Hauptentwickler) für Fabian (Projektleiter) → ChatGPT (Game Design)
**Stand:** 26.12.2026 · **Status:** Grundsatz von Fabian entschieden, Details offen, **keine** Umsetzungsfreigabe
**Zusammenhang:** Eng verwandt mit EXT-006 (Anlass-Programme, z. B. „Dinner for One“ zu Silvester). Prime-Tage sind die Termine, Anlass-Programme der passende Inhalt.

---

## 1. Deine Rolle in dieser Runde

Bitte arbeite mit Fabian die **Details** für Prime-Tage und stille Tage aus. Der Rahmen (Abschnitt 3) ist schon entschieden. Gesucht sind **konkrete Zahlen, Regeln und Texte**, **kein Programmcode**. Claude baut es danach ein und prüft die Zahlen im Spiel.

Bitte unterscheide klar:
- **Muss** (Kern)
- **Kann** (spätere Ausbaustufen)
- **Offene Fragen**, die Fabian entscheiden muss

### Arbeitsteilung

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

## 2. Kurz zum Spiel

- Wirtschaftssimulation: 4 Fernsehsender (1 Mensch, 3 KI) in einem Hochhaus, Start 1985.
- Einnahmen fast nur aus **Werbung**. Werbeverträge verlangen eine **Mindestzuschauerzahl**. Mehr Zuschauer = mehr Geld, ohne dass es dafür eine Extra-Regel braucht.
- Die Zuschauerzahl hängt heute nur von **Uhrzeit** und **Wetter** ab (Tabelle in Abschnitt 4). Feiertage oder Wochentage gibt es nicht.
- **Jahreszeiten** wirken nur übers Wetter: Kälte, Regen und Wind bringen ein paar Prozent mehr Zuschauer, Hitze ein paar Prozent weniger.

## 3. Bereits entschieden (Fabian, 26.12.2026)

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

## 4. Referenz: heutige Zuschauerkurve (aus dem Spielcode)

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

## 5. Deine Aufgaben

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

## 6. Grenzen

- Kein Programmcode. Zahlen sind Vorschläge; Claude prüft sie im Spiel, Fabian entscheidet.
- Zurückhaltend bleiben: 4 Prime-Tage sollen Höhepunkte sein, keine Gelddruckmaschine.
- Keine echten Markennamen oder Personen in Texten.

## 7. Antwortformat (bitte genau so, damit Claude es direkt übernehmen kann)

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
