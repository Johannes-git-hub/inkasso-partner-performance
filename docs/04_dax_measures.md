# 4. DAX-Measures

[← zurück zur Übersicht](../README.md)

## Namenskonvention
`<Gegenstand> <Art>` mit Leerzeichen, ohne technische Kürzel (zum Beispiel `Rückführung Betrag`, `Fälle offen Anteil`).
- **Gegenstand zuerst:** Alle Rückführungs-Measures stehen in der Feldliste untereinander.
- **Keine technischen Endungen wie `_SUM`:** Measure-Namen erscheinen in Visuals als Achsenbeschriftung und Legende und werden auch von Fachleuten gelesen. Die Aggregation kann sich außerdem später ändern.
- **Eigene Tabelle `_Kennzahlen`:** Alle Measures liegen gebündelt in einer leeren Tabelle.

## Katalog

| Measure | Formel | Zweck |
|---|---|---|
| Fälle Eingang Anzahl | `COUNTROWS(fact_faelle)` | Neueingänge nach Eingangsdatum, offen und abgeschlossen |
| Forderung Betrag | `SUM(fact_faelle[forderung_eur])` | Volumen |
| Rückführung Betrag | `SUM(fact_faelle[rueckfuehrung_eur])` | zurückgeholter Betrag |
| Rückführung Quote | `DIVIDE([Rückführung Betrag], [Forderung Betrag])` | Quote über alle Fälle |
| Rückführung Quote abgeschlossen | `CALCULATE([Rückführung Quote], fact_faelle[status] = "abgeschlossen")` | faire Quote ohne Verzerrung durch offene Fälle |
| Fälle mit Rückführung Anzahl | `CALCULATE([Fälle Eingang Anzahl], fact_faelle[rueckfuehrung_eur] > 0)` | Zähler der Erfolgsquote |
| Fälle Erfolgsquote | `DIVIDE([Fälle mit Rückführung Anzahl], [Fälle Eingang Anzahl])` | Anteil erfolgreicher Fälle |
| Fälle offen Anzahl | `CALCULATE([Fälle Eingang Anzahl], fact_faelle[status] = "offen")` | Rückstau |
| Fälle offen Anteil | `DIVIDE([Fälle offen Anzahl], [Fälle Eingang Anzahl])` | Rückstau relativ vergleichbar |
| Laufzeit Ø (Tage) | `AVERAGE(fact_faelle[laufzeit_tage])` | Geschwindigkeit, nur abgeschlossene und gültige Fälle |
| Rückführung Plan | `SUM(fact_plan[plan_rueckfuehrung_eur])` | Planwert |
| Rückführung Zielerreichung | `IF(ISFILTERED(fact_faelle[branche]), BLANK(), DIVIDE([Rückführung Betrag], [Rückführung Plan]))` | Ist gegen Plan, nur je Partner und Zeitraum auswertbar (bei Branchenfilter leer, siehe Stolpersteine) |
| Partner-Detail Titel | `"Partner-Detail: " & SELECTEDVALUE(dim_partner[partner_name], "alle Partner")` | dynamischer Titel der Drill-through-Seite, zeigt den gewählten Partner |
| Rückführung Vorjahr | `CALCULATE([Rückführung Betrag], SAMEPERIODLASTYEAR(dim_datum[Date]))` | Vorjahresvergleich |
| Rückführung Veränderung ggü. Vorjahr | `DIVIDE([Rückführung Betrag] - [Rückführung Vorjahr], [Rückführung Vorjahr])` | prozentuale Veränderung |

## Begründungen

- **`DIVIDE` statt `/`:** Bei Nenner 0 (zum Beispiel ein Partner ohne Fälle in einem Filter) liefert `DIVIDE` leer statt eines Fehlers.
- **`COUNTROWS` statt `DISTINCTCOUNT`:** Pro Fall gibt es genau eine Zeile. Das ist schneller und eindeutig.
- **`AVERAGE` ignoriert leere Werte:** Darum bleibt die Laufzeit bei offenen und fehlerhaften Fällen leer statt 0.
- **`ISFILTERED` in der Zielerreichung:** Das Measure schützt sich selbst. Wird die Branche gefiltert oder gruppiert, liefert es leer statt einer falschen Zahl (Begründung unter Stolpersteine).
- **Filterkontext statt Extra-Measures:** Visual-Filter, Slicer, Zeilen und Spalten erzeugen den Filterkontext, in dem Measures rechnen. `CALCULATE` ist nur nötig, wenn ein Measure den Kontext *intern* ändern soll (zum Beispiel nur abgeschlossene Fälle).

## Stolpersteine
Die Stolpersteine sind beim Bau beobachtet worden. Soweit sie sich im fertigen Bericht nicht mehr zeigen, steht dabei, wie man sie nachstellt.

- **Offene Fälle** stehen mit voller Forderung im Nenner der Quote (zu sehen auf „Überblick" im Säulendiagramm „Rückführung Ist vs. Plan": die jüngsten Monate fallen ab). Für faire Vergleiche `Rückführung Quote abgeschlossen` nutzen und nur Fälle gleichen Alters vergleichen.
- **Vorjahresvergleich auf Jahresebene** ist für 2026 irreführend, weil es nur Eingänge von Januar bis Juni gibt. (Die Measures `Rückführung Vorjahr` und `Rückführung Veränderung ggü. Vorjahr` liegen im Modell, werden aber derzeit in keinem Visual des Berichts gezeigt.) Auf Monatsebene ist der Vergleich unproblematisch.
- **Laufzeit** berücksichtigt nur abgeschlossene Fälle. Langsame, noch offene Fälle fehlen im Durchschnitt (Survivorship-Verzerrung).
- **Zielerreichung über 100 %** ist kein Fehler. Der Plan ist ein Richtwert, keine Obergrenze.
- **Zielerreichung nach Branche ist nicht auswertbar.** Der Plan liegt nur je Partner und Monat vor, `fact_plan` hat keine Verbindung zur Branche. (Nachstellen: Tabelle mit Spalte `branche` und einer Zielerreichung ohne `ISFILTERED`.) Ein Branchenfilter schränkt nur das Ist im Zähler ein, der Nenner bleibt der Gesamtplan des Partners. Die Werte wären dann Anteile am Gesamtplan (im Test: Bank, Energie und Telekom ergaben zusammen rund 100 %) und keine Zielerreichung. Die Quote nach Branche ist dagegen korrekt, weil Zähler und Nenner beide aus `fact_faelle` kommen und der Branchenfilter beide erreicht.
