# FEATURE_BACKLOG.md

Ideen und Erweiterungen. Umsetzung erst nach Freigabe durch Fabian und nach Abschluss der Stabilisierung.

## EXT-001 – Drehbuchautorenbüro
Siehe `PROJECT_MASTER.md`, Kapitel 11. Status: Konzeptidee, keine Programmierfreigabe.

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
**Befund [V]:** Der 6. Knopf (`ProgrammePlannerButtons[5]`, `source/game.screen.programmeplanner.bmx`) wird mit der Beschriftung „Mitteilungen“ (`PLANNER_MESSAGES`) erzeugt und öffnet beim Klick das **bereits fertige Mitteilungsarchiv** (`screen_office_archivedmessages`, 646 Zeilen; im Büro auch über einen eigenen Bereich erreichbar). `SetLanguage()` überschreibt die Beschriftung aber mit „Kommt noch“ (`PLANNER_UNKNOWN`), das Symbol heißt `gfx_programmeplanner_btn_unknown`.
- Im offiziellen Issue-Tracker ist kein weiterer Plan für diesen Platz zu finden.
- Optionen: (a) Beschriftung/Symbol auf „Mitteilungen“ korrigieren (sehr kleine Änderung); (b) den Platz für eine eigene neue Funktion nutzen (z. B. Zugang zum Drehbuchautorenbüro oder eine Senderübersicht).
