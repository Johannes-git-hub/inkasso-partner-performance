# 6. Report-Aufbau und Visual-Wahl

[← zurück zur Übersicht](../README.md)

Regel hinter allen Entscheidungen: **Eine Achse, eine Einheit.** Visuals werden danach gewählt, welche Frage sie beantworten.

## Seite „Überblick"

![Überblick](../reports/img/ueberblick.png)

| Visual | Zweck und Begründung |
|---|---|
| Textfeld mit Titel und Untertitel | Der Titel nennt Thema und Vergleich (Ist gegen Plan), der Untertitel stellt die Leitfrage in Kurzform. Die ausführliche Leitfrage mit den möglichen Ursachen steht in der README und in `docs/01`. Eine lange Frage als Überschrift nähme zu viel Platz. |
| Karte „Allgemeiner Überblick" (Fälle, Rückführung, Quote abgeschlossen, Zielerreichung) | Eine Karte mit vier Kennzahlen, je eine pro Kartenelement, auf einen Blick. Wer den Bericht öffnet, sieht zuerst den Gesamtstand. |
| Säulendiagramm Ist gegen Plan nach Eingangsmonat | Zeitverlauf mit zwei Größen gleicher Einheit. Das Ist gehört zu den Fällen, die in diesem Monat eingegangen sind, nicht zu den Zahlungen des Monats. Ist in kräftigem Blau, Plan in Grau (die Referenz tritt zurück). Säulenlängen lassen sich genau vergleichen, Y-Achse beginnt bei 0. Der Untertitel weist darauf hin, dass die neuesten Eingangsmonate noch unvollständig sind (offene Fälle), damit der Abfall am Ende nicht als echter Einbruch gelesen wird. |
| Balkendiagramm Zielerreichung je Partner (sortiert, Linie bei 100 %) | Partnernamen lesen sich waagerecht besser, Sortierung zeigt die Rangfolge, die Linie zeigt, wer das Ziel erreicht. |
| Tabelle je Partner (Fälle, Quote der abgeschlossenen Fälle) | Mehrere Kennzahlen mit verschiedenen Einheiten lassen sich nebeneinander lesen. Datenbalken heben Unterschiede hervor. |
| Slicer Jahr und Land | Nutzer filtern den ganzen Bericht selbst. Zwei getrennte Slicer, weil beide Dimensionen nicht direkt verknüpft sind. |

*Entscheidung:* Fallzahl (Tausende) und Quote (0 bis 1) auf einer Achse machen die Quote unsichtbar. Deshalb zwei getrennte Visuals statt eines kombinierten.

## Seite „Abweichungsanalyse"

![Abweichungsanalyse](../reports/img/abweichungsanalyse.png)

Die Seite folgt der zweiteiligen Leitfrage: Die Matrix zeigt, **wo** Partner vom Plan abweichen, die Vergleichstabellen zeigen, **woran** es liegt.

| Visual | Zweck und Begründung |
|---|---|
| Matrix Partner × Jahr, aufklappbar auf Quartal, Rot-Grün-Farbskala mit Symbolen auf Zielerreichung | Ausreißer über Partner und Zeit sind farblich schneller zu erkennen als in Zahlen. Das Plus-Symbol vor dem Jahr klappt die Jahre in Quartale auf, so bleibt die Matrix im Startzustand übersichtlich. Die Mitte der Farbskala liegt bei 100 % (Plan erreicht), damit Farbe die Frage „über oder unter Plan?“ beantwortet und nicht nur den Abstand zum Durchschnitt der Zellen. Zusätzlich markieren Symbole drei Stufen: grüner Kreis ab 100 % (Plan erreicht oder übertroffen), Dreieck von 80 % bis unter 100 % (knapp unter Plan, beobachten), rote Raute unter 80 % (deutlich unter Plan). Die Symbole sorgen dafür, dass die Aussage nicht allein an der Farbe hängt (Rot-Grün-Schwäche, Schwarz-Weiß-Druck). Die 80-%-Grenze ist eine pragmatische Annahme, im echten Betrieb würde sie mit dem Fachbereich festgelegt. Der Untertitel weist darauf hin, dass 2026 noch unvollständig ist (offene Fälle), weil die roten 2026-Zellen sonst als echte Verschlechterung gelesen würden. |
| Vergleichstabelle März bis Mai 2026, alle Branchen | Alle Partner im selben Zeitraum mit denselben Kennzahlen. |
| Kopie der Tabelle, zusätzlich auf Branche „Bank" gefiltert | Trennt Fallstruktur von Leistung (Bank gegen Bank). Visual-Filter statt Seitenfilter, damit die Matrix alle Zeiträume zeigt. Die Spalte Zielerreichung fehlt hier bewusst, weil der Plan nicht nach Branche vorliegt (siehe `docs/04`, Stolpersteine). |

## Seite „Partner-Detail" (Drill-through)

![Partner-Detail, Drill-through auf Partner G](../reports/img/partner-detail-partner-g.png)

| Visual | Zweck und Begründung |
|---|---|
| Karte mit dynamischem Titel „Partner-Detail: <Partner>" | Das Measure `Partner-Detail Titel` zeigt per `SELECTEDVALUE` den gewählten Partner, ohne Auswahl (Seite direkt geöffnet) den Ersatztext „alle Partner“. Der Drill-through-Filter ist im fertigen Bericht nicht sichtbar, ohne Titel wüsste man nicht, welcher Partner gemeint ist. |
| Säulen: Fälle nach Monat | Volumen im Zeitverlauf. |
| Linie: Quote abgeschlossen nach Monat | Eine Linie zeigt den Trend einer Quote besser als Säulen. |
| Säulen: Ist gegen Plan nach Monat | Zeigt für den gewählten Partner, ob das Ist den Plan trifft. Bei Partner G liegt das Ist in mehreren Monaten über dem Plan, obwohl die Quote sinkt. Der Untertitel weist auf die unvollständigen jüngsten Monate hin. |
| Tabelle nach Branche | Fallstruktur des gewählten Partners (Fälle und Quote, ohne Zielerreichung, da der Plan nicht nach Branche vorliegt). |
| Karte Laufzeit Ø | Geschwindigkeit des Partners. |

## Hinweise
- Auf allen drei Seiten steht als Fußzeile der Hinweis „Synthetische Daten", damit einzelne Seiten (Screenshot, PDF) nicht als echtes Ergebnis gelesen werden.
- Seiten und Visuals tragen aussagekräftige Titel, Measures haben Beschreibungen (Eigenschaften → Beschreibung).
