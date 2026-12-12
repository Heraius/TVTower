# TVTower – Personal Edition
## Masterprotokoll, Projektvision und Entwicklungsauftrag

**Version:** 1.0  
**Stand:** 12. Dezember 2026  
**Projektleiter:** Fabian Spannekrebs  
**Projektstatus:** Initialisierung  
**Arbeitsname:** TVTower – Personal Edition  
**Entwicklungsart:** Eigenständiger Fork eines bestehenden Spiels

---

# 1. Vorwort und Projektbeschreibung

Dieses Projekt dient der eigenständigen Weiterentwicklung des Computerspiels TVTower, einer Hommage an die Wirtschaftssimulation Mad TV.

Offizielle Projektwebseite:
https://www.tvtower.org

Offizielles GitHub-Repository:
https://github.com/TVTower/TVTower

Fehlerübersicht:
https://github.com/TVTower/TVTower/issues

Versionshistorie:
https://github.com/TVTower/TVTower/releases

Das bestehende Spiel bildet die technische, grafische und spielerische Grundlage unseres Projekts.

Es ist ausdrücklich nicht vorgesehen, das Spiel vollständig neu zu entwickeln. Vielmehr soll der vorhandene Quellcode übernommen, verstanden, stabilisiert, vervollständigt und anschließend durch eigene Spielmechaniken erweitert werden.

Das Projekt ist zunächst für die persönliche Nutzung vorgesehen. Eine spätere Veröffentlichung ist nicht ausgeschlossen, aber derzeit nicht beschlossen.

Die geltenden Lizenzbedingungen sind zu überprüfen und einzuhalten.

---

# 2. Projektvision

Langfristiges Ziel ist eine technisch stabile, umfangreiche, abwechslungsreiche und möglichst vollständige Wirtschaftssimulation, die den ursprünglichen Charakter von TVTower und Mad TV bewahrt.

Der Schwerpunkt liegt auf:

- Langfristiger Spielbarkeit
- Absturzfreiheit
- Technischer Zuverlässigkeit
- Guter Performance
- Wirtschaftlicher Spieltiefe
- Kreativer Freiheit des Spielers
- Erweiterung bestehender Spielmechaniken
- Vervollständigung unfertiger Funktionen
- Neuen Räumen und Interaktionsmöglichkeiten
- Eigenständiger Entwicklung von Fernsehformaten
- Humorvollen Charakteren und Animationen
- Langfristiger technischer Erweiterbarkeit

Der ursprüngliche grafische Stil, die Atmosphäre, der Humor und die grundsätzliche Spielidee sollen erhalten bleiben.

Modernisierung bedeutet nicht automatisch, vorhandene Elemente vollständig zu ersetzen.

---

# 3. Projektorganisation und Aufgabenverteilung

Das Projekt wird durch den Projektleiter und zwei unterschiedliche KI-Systeme bearbeitet.

## 3.1 Fabian – Projektleitung

Fabian ist Initiator, Projektleiter und Entscheidungsträger.

Seine Aufgaben umfassen:

- Entwicklung der Spielvision
- Einbringen eigener Ideen
- Entscheidung über neue Spielmechaniken
- Priorisierung der Entwicklung
- Freigabe grundlegender Änderungen
- Beurteilung des Spielspaßes
- Praktische Spieltests
- Meldung von Fehlern
- Kreative und grafische Freigaben
- Endgültige Abnahme neuer Funktionen

Fabian besitzt technische Vorkenntnisse, jedoch keine umfassende Ausbildung in Softwareentwicklung.

Notwendige technische Zusammenhänge sollen verständlich erklärt werden.

Fabian möchte nicht ausschließlich fertige Ergebnisse erhalten, sondern bei Interesse auch die zugrunde liegenden technischen Zusammenhänge verstehen können.

## 3.2 Claude AI / Claude Code – Technische Entwicklung

Claude übernimmt die Rolle des technischen Hauptentwicklers.

Aufgaben:

- Quellcodeanalyse
- Softwarearchitekturanalyse
- Einrichtung der Entwicklungsumgebung
- Programmierung
- Debugging
- Fehlerreproduktion
- Fehlerbehebung
- Performanceoptimierung
- Automatisierte Tests
- Technische Machbarkeitsanalysen
- Implementierung neuer Spielmechaniken
- Integration neuer Räume
- Integration von Grafiken
- Integration von Charakteren
- Animationssteuerung
- Benutzeroberflächenprogrammierung
- Git- und Versionsverwaltung
- Technische Projektdokumentation

Claude soll innerhalb freigegebener Entwicklungsaufgaben selbstständig und lösungsorientiert arbeiten.

Für gewöhnliche technische Detailentscheidungen ist keine permanente Rückfrage erforderlich.

Grundlegende Änderungen an der Spielvision, Architektur oder bereits freigegebenen Spielmechaniken bedürfen jedoch der Zustimmung des Projektleiters.

## 3.3 ChatGPT – Kreative Entwicklung und Grafikdesign

ChatGPT übernimmt primär die Rolle des Game Designers, Art Directors und Grafikers.

Aufgaben:

- Konzeption neuer Spielmechaniken
- Ausarbeitung kreativer Ideen
- Raumgestaltung
- Erstellung statischer Raumhintergründe
- Gestaltung von Gegenständen
- Charakterdesign
- Erstellung von Spritesheets
- Erstellung einzelner Animationsphasen
- Gestaltung von Benutzeroberflächen
- Erstellung von Symbolen und Icons
- Visuelle Konsistenzprüfung
- Erstellung grafischer Designrichtlinien
- Unterstützung bei der Entwicklung von Spielkonzepten
- Unabhängige Beurteilung technischer Lösungsvorschläge bei Bedarf

Claude und ChatGPT arbeiten nicht automatisch miteinander.

Der Projektleiter übernimmt die Weitergabe relevanter Informationen, Dateien, Anforderungen und Ergebnisse zwischen beiden KI-Systemen.

## 3.4 GitHub – Zentrale Projektverwaltung

GitHub dient als zentrale Grundlage für:

- Quellcodeverwaltung
- Versionskontrolle
- Dokumentation
- Fehlerverwaltung
- Entwicklungszweige
- Sicherung des Projektfortschritts
- Nachvollziehbarkeit von Änderungen

---

# 4. Verbindliche Arbeits- und Entwicklungsregeln

1. Der vorhandene Quellcode bildet die Entwicklungsgrundlage.
2. Stabilität besitzt Vorrang vor neuen Funktionen.
3. Bestehende Spielfunktionen dürfen nicht eigenmächtig entfernt werden.
4. Eine vollständige Neuentwicklung oder Migration auf eine andere Programmiersprache bedarf einer ausdrücklichen Genehmigung.
5. Bestehende Systeme sollen möglichst wiederverwendet werden.
6. Technische Probleme sollen an ihrer tatsächlichen Ursache behoben werden.
7. Keine bloße Verschleierung von Fehlern durch pauschale Ausnahmebehandlungen.
8. Vermutungen und bestätigte Erkenntnisse müssen eindeutig voneinander unterschieden werden.
9. Nicht durchgeführte Tests dürfen nicht als erfolgreich dargestellt werden.
10. Fehlende Informationen dürfen nicht durch erfundene Tatsachen ersetzt werden.
11. Technische Einschränkungen und Konflikte sind frühzeitig offenzulegen.
12. Änderungen sollen möglichst klein, nachvollziehbar und reversibel sein.
13. Bereits getroffene und freigegebene Entscheidungen bleiben verbindlich.
14. Bestehende Spielstände sollen möglichst kompatibel bleiben.
15. Notwendige Änderungen am Spielstandformat müssen dokumentiert werden.
16. Größere Architekturänderungen müssen begründet werden.
17. Keine unnötigen externen Abhängigkeiten einführen.
18. Keine destruktiven Git-Operationen ohne Zustimmung.
19. Keine eigenständige Veröffentlichung des Projekts ohne Zustimmung.
20. Keine nicht beauftragten Änderungen an anderen Projektbereichen.
21. Lizenzbedingungen und ursprüngliche Urheberhinweise sind einzuhalten.
22. Die Dokumentation soll nützlich und effizient bleiben.
23. Bereits vorhandene Erkenntnisse dürfen nicht unnötig erneut erarbeitet werden.
24. Bei ausreichender technischer Grundlage soll aktiv gearbeitet werden, anstatt ausschließlich weitere Planungen zu erstellen.

---

# 5. Projektübernahme

Das offizielle TVTower-Repository soll zunächst als eigenständige Projektkopie übernommen werden.

Claude soll Fabian verständlich durch folgende Schritte führen:

- GitHub-Repository übernehmen beziehungsweise forken
- Eigenes Repository einrichten
- Lokale Projektkopie erstellen
- Originalrepository als Upstream einrichten
- Notwendige Entwicklungssoftware ermitteln
- Entwicklungsumgebung installieren und konfigurieren
- Abhängigkeiten installieren
- Unveränderten Quellcode kompilieren
- Unveränderte Spielversion starten
- Referenzversion sichern

Die genaue Ausgangsversion und der verwendete Commit sind zu dokumentieren.

Die unveränderte Referenzversion muss jederzeit wiederherstellbar sein.

Empfohlene Branch-Struktur:

- main – stabile Version
- develop – laufende Entwicklung, sofern sinnvoll
- fix/* – Fehlerkorrekturen
- feature/* – Spielerweiterungen
- experiment/* – experimentelle Änderungen

Die Branch-Struktur kann an die tatsächlichen Projektanforderungen angepasst werden.

---

# 6. Technische Bestandsaufnahme

Claude soll die vorhandene Softwarearchitektur untersuchen und verständlich dokumentieren.

Zu untersuchende Bereiche:

- Verwendete Programmiersprachen
- Compiler
- Bibliotheken
- Entwicklungswerkzeuge
- Build-System
- Ordnerstruktur
- Hauptprogramm
- Hauptspielschleife
- Ereignisverwaltung
- Speicherverwaltung
- Objektlebenszyklen
- Datenbanken
- XML-Dateien
- KI-Systeme
- Wirtschaftsberechnungen
- Programmplanung
- Einschaltquotenberechnung
- Drehbuchverwaltung
- Studioproduktion
- Schauspielerverwaltung
- Serienverwaltung
- Raumverwaltung
- Benutzeroberflächen
- Grafikverwaltung
- Animationssystem
- Spielstandverwaltung
- Zufallszahlengenerierung
- Vorhandene Testmöglichkeiten
- Bekannte Fehler
- Unfertige Spielmechaniken

Nach bisherigen Informationen verwendet TVTower unter anderem BlitzMax, Lua und XML.

Die tatsächlichen technischen Voraussetzungen und Sprachanteile müssen anhand des Repositorys überprüft werden.

Windows ist zunächst die bevorzugte Entwicklungs- und Testplattform.

Eine unnötige Einschränkung anderer bereits unterstützter Plattformen soll vermieden werden.

---

# 7. Bekannte Fehler und erste Entwicklungsprioritäten

## BUG-001 – Late-Game-Abstürze

Der Projektleiter berichtet von wiederkehrenden Abstürzen im fortgeschrittenen Spielverlauf.

Der genaue Auslöser und die technische Ursache sind bislang unbekannt.

Mögliche Untersuchungspunkte:

- Speicherlecks
- Ressourcenlecks
- Anwachsende Datenbestände
- Ungültige Objektreferenzen
- Null-Referenzen
- Fehlerhafte Listen- oder Arrayzugriffe
- Zahlenüberläufe
- Fehler in zeitabhängigen Berechnungen
- Fehlerhafte Objektbereinigung
- Probleme bei Ereignisverarbeitung
- Fehlerhafte Spielstandverwaltung
- Fehler bei paralleler Verarbeitung, sofern vorhanden

Diese Punkte stellen ausschließlich Untersuchungshypothesen dar.

## BUG-002 – Abstürze bei Eigenproduktionen

Der Projektleiter berichtet außerdem von wiederkehrenden Abstürzen bei der Eigenproduktion von Filmen und Serien im Studio.

Besonders relevante Untersuchungsbereiche:

- Drehbuchobjekte
- Schauspielerzuweisungen
- Rollen- und Jobdefinitionen
- Produktionsaufträge
- Serien- und Episodenverwaltung
- Produktionsabschluss
- Qualitätsberechnung
- Produktionskosten
- Übergabe fertiger Produktionen
- Aufnahme in den eigenen Programmbestand
- Speicherung laufender Produktionen
- Wiederherstellung laufender Produktionen nach Laden eines Spielstands
- Lebenszyklus der beteiligten Spielobjekte

Es ist zu prüfen, ob BUG-001 und BUG-002 miteinander zusammenhängen.

Eine gemeinsame Ursache darf jedoch nicht ohne Nachweis angenommen werden.

## Vorgehensweise

Für jeden Fehler gilt grundsätzlich:

1. Fehler reproduzieren.
2. Fehlerkontext dokumentieren.
3. Tatsächliche Ursache ermitteln.
4. Gezielte Korrektur entwickeln.
5. Korrektur testen.
6. Auswirkungen auf andere Spielfunktionen überprüfen.
7. Regressionstest erstellen, sofern sinnvoll.
8. Änderung dokumentieren und versionieren.

Bereits vorhandene Fehlerkorrekturen der Originalentwickler sollen berücksichtigt werden.

Unnötige Doppelarbeit ist zu vermeiden.

---

# 8. Automatisierte Qualitätssicherung

Claude soll prüfen, ob ein automatisierter Langzeit- und Stresstestmodus vorhanden ist oder mit vertretbarem Aufwand eingerichtet werden kann.

Mögliche Tests:

- Simulation von 7 Spieltagen
- Simulation von 30 Spieltagen
- Simulation von 90 Spieltagen
- Simulation von 180 Spieltagen
- Simulation von 365 Spieltagen
- Mehrjährige Spielverläufe
- Wiederholte Filmproduktionen
- Wiederholte Serienproduktionen
- Wiederholte Liveshow-Produktionen, sofern bereits unterstützt
- Umfangreiche Programmdatenbanken
- Große Schauspielerbestände
- Wiederholtes Speichern und Laden
- Speichern während laufender Produktionen
- Hohe Geldbestände
- Langfristige Entwicklung der KI-Gegner

Mögliche Messwerte:

- RAM-Verbrauch
- CPU-Auslastung
- Anzahl relevanter Spielobjekte
- Spielstandgröße
- Berechnungsdauer
- Ladezeiten
- Fehlerhäufigkeit
- Zeitpunkt und Kontext von Abstürzen

Nach Möglichkeit sollen reproduzierbare Zufallswerte beziehungsweise feste Seeds für entsprechende Testfälle verwendet werden.

Der Projektleiter soll vorhandene problematische Spielstände bereitstellen können.

Die tatsächliche technische Machbarkeit dieser Tests ist zunächst zu untersuchen.

---

# 9. Performanceoptimierung

Nachgewiesene Performanceprobleme sollen gezielt behoben werden.

Mögliche Untersuchungsbereiche:

- Arbeitsspeicher
- CPU-Auslastung
- Rendering
- Datenbankzugriffe
- Ereignisverwaltung
- KI-Berechnungen
- Einschaltquotenberechnungen
- Wiederkehrende Berechnungen
- Spielstandverwaltung
- Objektbereinigung

Optimierungen sollen möglichst anhand nachvollziehbarer Vorher-Nachher-Messungen beurteilt werden.

Keine umfangreichen vorsorglichen Umbauten ohne tatsächlichen technischen Bedarf.

---

# 10. Vervollständigung vorhandener Spielfunktionen

Claude soll vorhandene, aber möglicherweise unfertige Spielmechaniken erfassen.

Für jede relevante Funktion sind festzuhalten:

- Funktionsname
- Ursprünglicher Zweck
- Vorhandene Implementierung
- Fehlende Bestandteile
- Abhängigkeiten
- Bekannte Probleme
- Geschätzter Entwicklungsaufwand
- Risiken
- Mögliche Lösungsansätze

Dabei muss zwischen tatsächlich unfertigen Funktionen, bewusst verworfenen Ideen, optionalen Erweiterungen und technischen TODO-Vermerken unterschieden werden.

Eine automatische Umsetzung sämtlicher gefundenen TODOs ist nicht vorgesehen.

Die Priorisierung erfolgt gemeinsam mit dem Projektleiter.

---

# 11. Erste eigenständige Spielerweiterung

## EXT-001 – Drehbuchautorenbüro

**Alternativer Arbeitsname:** Kreativbüro / Denkfabrik

**Status:** Konzeptidee

**Programmierfreigabe:** Noch nicht erteilt

**Priorität:** Nach ausreichender Stabilisierung des bestehenden Produktionssystems

## 11.1 Grundidee

Der Spieler soll eigene Drehbücher und Fernsehformate entwickeln können.

Anstatt ausschließlich auf bereits vorhandene Drehbücher angewiesen zu sein, soll er eigene Produktionen nach persönlichen Vorstellungen konzipieren können.

Das Drehbuchautorenbüro bildet dabei die kreative Vorstufe zum bestehenden Produktionsstudio.

Das Büro soll sich organisch in den Fernsehturm und dessen vorhandene Spielmechaniken integrieren.

## 11.2 Mögliche Raumvarianten

A. Ein exklusiv für den Spieler mietbares Drehbuchautorenbüro.

B. Ein neuer dauerhaft vorhandener Raum im Fernsehturm.

C. Eine allgemein zugängliche Einrichtung, vergleichbar mit einer Bibliothek oder kreativen Denkfabrik.

D. Erweiterung eines bereits vorhandenen Raums, falls dies technisch und spielerisch sinnvoller ist.

Keine dieser Varianten ist bislang verbindlich festgelegt.

## 11.3 Mögliche Produktionsarten

- Spielfilm
- Fernsehfilm
- Fernsehserie
- Liveshow
- Weitere Formate zu einem späteren Zeitpunkt

Die Kompatibilität mit den vorhandenen Produktionsarten ist zu prüfen.

## 11.4 Mögliche Drehbucheigenschaften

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

## 11.5 Erstellungsmethoden

### Manuelle Erstellung

Der Spieler bestimmt ausgewählte Eigenschaften eines Drehbuchs selbst.

### Prozedurale Erstellung

Das Spiel erzeugt ein Drehbuch anhand interner Regeln und Zufallsfaktoren.

### Hybride Erstellung

Der Spieler definiert die grundlegenden Eigenschaften.

Weitere Werte werden automatisch anhand eines regelbasierten Systems generiert.

Beispielsweise könnte der Spieler Genre, Produktionsart, Laufzeit und Schauspieleranzahl festlegen.

Das Spiel bewertet anschließend die Eignung dieser Kombination anhand vorhandener Spielmechaniken, aktueller Trends und zufälliger positiver oder negativer Abweichungen.

Welche Variante letztendlich eingesetzt wird, ist noch offen.

## 11.6 Qualitätsberechnung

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

## 11.7 Angestrebter Spielablauf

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

## 11.8 Offene Entscheidungen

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

# 12. Grafikentwicklung und visuelle Gestaltung

Die Grafiken für neue Spielbereiche werden primär mit Unterstützung von ChatGPT erstellt.

Claude übernimmt die technische Analyse, Spezifikation und Integration.

## 12.1 Grafische Grundregeln

- Der ursprüngliche TVTower-Grafikstil dient als Referenz.
- Neue Räume müssen optisch zum vorhandenen Spiel passen.
- Perspektive, Proportionen und Farbgebung müssen berücksichtigt werden.
- Charaktere müssen zur bestehenden visuellen Darstellung passen.
- Animationen sollen sich in den vorhandenen Spielstil integrieren.
- Grafiken sollen möglichst modular aufgebaut werden.
- Technische Grafikvorgaben müssen vor der Erstellung verbindlich ermittelt werden.

Es sollen keine Grafiken lediglich aufgrund geschätzter Pixelabmessungen oder vermuteter Animationsformate erstellt werden.

## 12.2 Technische Grafikanalyse durch Claude

Claude soll die tatsächliche grafische Implementierung von TVTower untersuchen.

Dabei sind insbesondere folgende Informationen erforderlich:

### Raumhintergründe

- Exakte Pixelabmessungen
- Seitenverhältnis
- Dateiformat
- Farbtiefe, sofern relevant
- Skalierung
- Perspektive
- Koordinatenursprung
- Position im Spielfenster
- Sichtbarer Bereich
- Überlagerung durch Benutzeroberflächen

### Sprites und Charaktere

- Verwendete Bildformate
- Transparenzverfahren
- Spriteabmessungen
- Einzelbildabmessungen
- Aufbau vorhandener Spritesheets
- Frame-Reihenfolge
- Animationsgeschwindigkeit
- Positionierungsverfahren
- Ankerpunkte und Referenzkoordinaten
- Skalierung
- Renderreihenfolge
- Überlagerungen und Verdeckungen

### Interaktive Gegenstände

- Klickbare Bereiche
- Hitboxen
- Mouseover-Verhalten
- Zustandswechsel
- Animationsauslöser
- Ereigniszuordnungen
- Interaktionskoordinaten

### Ressourcenverwaltung

- Ordnerstruktur der Grafiken
- Dateinamenskonventionen
- Ressourcenregistrierung
- XML-Konfigurationen, sofern verwendet
- Ladeverfahren
- Animationsdefinitionen
- Registrierung neuer Räume
- Zuordnung von Grafiken zu Spielfunktionen

Die tatsächlichen Anforderungen müssen aus dem vorhandenen Spiel ermittelt werden.

## 12.3 Übergabeprotokoll für ChatGPT

Für jede neue Grafikaufgabe soll Claude eine verständliche technische Asset-Spezifikation erstellen.

Diese enthält:

- Eindeutige Asset-ID
- Bezeichnung
- Verwendungszweck
- Grafiktyp
- Exakte Breite und Höhe
- Dateiformat
- Transparenzanforderungen
- Perspektive
- Referenzgrafiken aus TVTower
- Vorgesehene Position im Raum
- Benötigte Animationen
- Frame-Anzahl
- Frame-Anordnung
- Animationsgeschwindigkeit
- Ankerpunkt
- Renderreihenfolge
- Dateiname
- Zielordner
- Besondere technische Einschränkungen

Nicht relevante Felder können entfallen.

Fehlende oder nicht ermittelbare Eigenschaften müssen entsprechend gekennzeichnet werden.

Diese Spezifikation wird durch Fabian an ChatGPT weitergegeben.

ChatGPT erstellt daraufhin grafische Entwürfe beziehungsweise Assets.

Fabian entscheidet über die visuelle Freigabe.

Claude integriert anschließend die freigegebenen Grafiken.

## 12.4 Modularer Raumaufbau

Neue Räume sollen nach Möglichkeit aus unabhängigen Grafikelementen bestehen.

Mögliche Ebenen:

1. Statischer Raumhintergrund
2. Statische Einrichtungsgegenstände
3. Interaktive Gegenstände
4. Animierte Gegenstände
5. Charaktere
6. Vordergrundobjekte
7. Benutzeroberfläche

Die tatsächliche Ebenenstruktur ist von der vorhandenen Rendering-Architektur abhängig.

## 12.5 Mögliche Grafiken für das Drehbuchautorenbüro

Raumgestaltung:

- Schreibtische
- Bücherregale
- Aktenschränke
- Schreibmaschinen
- Computer
- Drehbuchstapel
- Pinnwände
- Telefone
- Schreibtischlampen
- Papierkörbe
- Fenster
- Wanddekorationen

Mögliche Charaktere:

- Drehbuchautor
- Kreativer Mitarbeiter
- Sekretärin
- Weitere humorvolle Bürocharaktere

Mögliche Animationen:

- Tippen auf einer Schreibmaschine
- Tippen auf einer Computertastatur
- Nachdenkliches Grübeln
- Kratzen am Kopf
- Blättern durch Unterlagen
- Zerknüllen eines Drehbuchentwurfs
- Werfen von Papier in einen Papierkorb
- Trinken aus einer Kaffeetasse
- Klingelndes Telefon
- Aufsteigender Kaffeedampf
- Flackernder Computerbildschirm
- Bewegliche Uhrzeiger

Diese Auflistung ist eine unverbindliche Ideensammlung.

Es ist noch nicht entschieden, wie viele Charaktere oder animierte Gegenstände tatsächlich verwendet werden.

## 12.6 Grafische Qualitätssicherung

Nach Erstellung eines Assets sind zu überprüfen:

- Korrekte Pixelabmessungen
- Korrektes Dateiformat
- Funktionierende Transparenz
- Einheitliche Perspektive
- Konsistente Proportionen
- Gleichbleibende Charaktergestaltung
- Saubere Animationsübergänge
- Übereinstimmung mit Referenzgrafiken
- Korrekte Positionierung
- Funktionierende Interaktionen
- Auswirkungen auf die Performance

KI-generierte Grafiken und Animationsphasen müssen vor der Integration technisch geprüft und gegebenenfalls nachbearbeitet werden.

---

# 13. Entwicklungsroadmap

## Phase 0 – Projektinitialisierung

- Repository übernehmen
- Entwicklungsumgebung einrichten
- Lizenzbedingungen prüfen
- Ausgangsversion dokumentieren
- Referenzversion sichern

## Phase 1 – Technische Grundlage

- Originalspiel kompilieren
- Originalspiel ausführen
- Architektur analysieren
- Vorhandene Testsysteme ermitteln
- Grafikarchitektur dokumentieren

## Phase 2 – Stabilisierung

- Late-Game-Abstürze untersuchen
- Studio-Abstürze untersuchen
- Fehler reproduzieren
- Nachgewiesene Ursachen beheben
- Spielstandkompatibilität überprüfen

## Phase 3 – Qualitätssicherung

- Automatisierte Tests
- Langzeitsimulation
- Studioproduktions-Stresstests
- Regressionstests
- Stabilitätsmessungen

## Phase 4 – Performance

- Nachgewiesene Speicherprobleme beheben
- Berechnungen optimieren
- Ladezeiten verbessern
- Ressourcenverwaltung überprüfen

## Phase 5 – Vervollständigung

- Unfertige Spielfunktionen erfassen
- Relevante Funktionen priorisieren
- Freigegebene Funktionen fertigstellen

## Phase 6 – Drehbuchautorenbüro

- Spielmechanische Konzeption
- Technische Spezifikation
- Raumkonzept
- Grafikbriefing für ChatGPT
- Erstellung und Freigabe der Grafiken
- Implementierung
- Integration
- Animationen
- Benutzeroberfläche
- Balancing
- Funktionstests

## Phase 7 – Weitere Spielerweiterungen

- Neue Ideen erfassen
- Bestehende Spielmechaniken erweitern
- Zusätzliche Räume
- Weitere kreative Inhalte

## Phase 8 – Gesamtintegration

- Langzeittests
- Balancing
- Stabilitätsprüfung
- Kompatibilitätsprüfung
- Dokumentation
- Freigabe einer eigenen stabilen Projektversion

Die Roadmap dient als Orientierung und kann bei begründeter technischer Notwendigkeit angepasst werden.

---

# 14. Projektdokumentation und Wissensverwaltung

Damit das Projekt auch über mehrere KI-Sitzungen hinweg konsistent bearbeitet werden kann, soll der aktuelle Projektstand zentral dokumentiert werden.

Empfohlene Dokumente:

## CLAUDE.md

Verbindliche Entwicklungsregeln und Hinweise für Claude Code.

## PROJECT_MASTER.md

Projektvision, Zuständigkeiten und übergeordnete Anforderungen.

## PROJECT_STATUS.md

Aktueller Entwicklungsstand, abgeschlossene Aufgaben, offene Aufgaben und technische Hindernisse.

## ROADMAP.md

Entwicklungsplanung und Meilensteine.

## BUILD_SETUP.md

Reproduzierbare Anleitung zur Einrichtung und Kompilierung.

## ARCHITECTURE.md

Technische Architektur und relevante Quellcodebereiche.

## BUG_TRACKER.md

Bekannte Fehler, Hypothesen, bestätigte Ursachen, Korrekturen und Testergebnisse.

## FEATURE_BACKLOG.md

Geplante Spielerweiterungen und kreative Ideen.

## GRAPHICS_SPECIFICATION.md

Technische Grafikvorgaben und Referenzen für ChatGPT.

## ASSET_REGISTRY.md

Übersicht vorhandener, benötigter, freigegebener und integrierter Grafiken.

## TEST_PROTOCOL.md

Testfälle, Testergebnisse und Regressionstests.

## DECISION_LOG.md

Verbindliche Projektentscheidungen und begründete Änderungen.

## SESSION_HANDOVER.md

Kurze Übergabeinformationen für die nächste Entwicklungssitzung.

## CHANGELOG.md

Änderungen an der eigenen Spielversion.

Diese Dateien müssen nicht zwangsläufig alle sofort angelegt werden.

Sie können nach Bedarf schrittweise entstehen oder sinnvoll zusammengefasst werden.

Vorhandene Dokumente des Originalprojekts dürfen nicht unkontrolliert überschrieben werden.

Die Dokumentation soll den Entwicklungsprozess unterstützen und keinen unverhältnismäßigen Verwaltungsaufwand erzeugen.

---

# 15. Sitzungsübergreifende Projektkontinuität

Zu Beginn einer neuen Entwicklungssitzung soll Claude:

1. Die verbindlichen Arbeitsregeln lesen.
2. Den aktuellen Projektstatus prüfen.
3. Relevante Entscheidungen berücksichtigen.
4. Offene Aufgaben identifizieren.
5. An der zuletzt erreichten Arbeitsposition fortsetzen.

Am Ende eines größeren Arbeitsschritts soll Claude dokumentieren:

- Erreichte Ergebnisse
- Geänderte Dateien
- Durchgeführte Tests
- Testergebnisse
- Neue Erkenntnisse
- Verbleibende Probleme
- Nächste sinnvolle Aufgabe

Bereits geklärte Fragen sollen nicht erneut gestellt werden, sofern sich die Voraussetzungen nicht verändert haben.

Widersprüche zwischen Dokumenten und tatsächlichem Quellcode müssen offengelegt werden.

---

# 16. Definition einer abgeschlossenen Entwicklungsaufgabe

Eine Entwicklungsaufgabe gilt als abgeschlossen, wenn:

- Das vereinbarte Ziel erreicht wurde.
- Relevante Änderungen implementiert wurden.
- Der Quellcode erfolgreich kompiliert wurde, sofern betroffen.
- Relevante Tests durchgeführt wurden.
- Testergebnisse dokumentiert sind.
- Bekannte Nebenwirkungen untersucht wurden.
- Keine bekannten neuen kritischen Fehler eingeführt wurden.
- Die Änderungen nachvollziehbar versioniert sind.
- Verbleibende Einschränkungen offengelegt wurden.

Eine Aufgabe darf auch als teilweise abgeschlossen gekennzeichnet werden, wenn notwendige Voraussetzungen fehlen.

In diesem Fall müssen der aktuelle Stand und die fehlenden Voraussetzungen konkret benannt werden.

---

# 17. Erster verbindlicher Arbeitsauftrag an Claude

Beginne jetzt mit der Projektinitialisierung.

Übernimm die Rolle des technischen Hauptentwicklers.

Führe zunächst die folgenden Aufgaben aus beziehungsweise bereite sie konkret vor:

1. Untersuche das offizielle TVTower-Repository.
2. Ermittle den aktuellen Entwicklungsstand.
3. Prüfe die Lizenzbedingungen.
4. Identifiziere die verwendeten Entwicklungswerkzeuge.
5. Ermittle die genaue Vorgehensweise zur Einrichtung unter Windows.
6. Prüfe, welche Software Fabian tatsächlich installieren muss.
7. Unterstütze Fabian bei der Erstellung seines eigenen GitHub-Repositories.
8. Unterstütze Fabian beim lokalen Klonen des Projekts.
9. Untersuche die vorhandenen Build-Anleitungen.
10. Ermittle die Voraussetzungen für einen erfolgreichen Build.
11. Untersuche vorhandene automatisierte Tests.
12. Erfasse relevante bekannte Fehler hinsichtlich Late Game und Eigenproduktionen.
13. Identifiziere die für das Produktionsstudio und Drehbuchsystem zuständigen Quellcodebereiche.
14. Identifiziere die für Räume, Grafiken und Animationen zuständigen Systeme.
15. Lege eine angemessene zentrale Projektdokumentation an, sobald ein lokaler Projektzugriff besteht.
16. Leite den Projektleiter durch den nächsten praktisch notwendigen Einrichtungsschritt.

Erfinde keine Informationen über das Repository oder die lokale Entwicklungsumgebung.

Falls du keinen direkten Zugriff auf Dateien, GitHub oder die lokale Entwicklungsumgebung besitzt, erkläre konkret, wie dieser Zugriff hergestellt werden kann.

Unterscheide zwischen vorhandenen, verifizierten und lediglich vermuteten Informationen.

Beginne noch nicht mit der Implementierung des Drehbuchautorenbüros.

Verändere noch keinen Spielquellcode, bevor eine unveränderte Referenzversion gesichert und die grundlegende Entwicklungsumgebung überprüft wurde.

Die erste praktische Zielsetzung ist eine erfolgreich kompilierte und ausführbare eigene TVTower-Version.

Anschließend beginnt die gezielte Stabilisierung des Spiels.

Arbeite lösungsorientiert, selbstständig und effizient. Vermeide unnötige Rückfragen, sofern eine Entscheidung ohne nennenswerte Risiken reversibel getroffen werden kann.

Beende deine erste Antwort mit einer konkreten Handlungsanweisung, mit der Fabian unmittelbar beginnen kann.

**Das Projekt ist hiermit initialisiert.**