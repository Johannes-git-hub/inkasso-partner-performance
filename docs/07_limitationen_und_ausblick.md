# 7. Limitationen und Ausblick

[← zurück zur Übersicht](../README.md)

## Limitationen

**Daten**
- Die Daten sind **synthetisch**, die Auffälligkeiten sind bewusst eingebaut. Gezeigt wird das Vorgehen, kein echtes Geschäftsergebnis. Der Vorteil: Das Ergebnis lässt sich gegen den bekannten Lösungsschlüssel (`scripts/02_inject_scenarios.py`) prüfen. In echten Daten ist die Wahrheit unbekannt.
- Kennzahlendefinitionen sind gängige Branchenlogik, nicht die interner Systeme.
- Zinsen, Mahnkosten und Provisionen sind nicht modelliert. Die Rückführung ist nicht der Umsatz eines Inkassounternehmens.

**Vergleichbarkeit der Partner**
- Die Partner arbeiten in verschiedenen Ländern. Rechtslage, Kultur, Zahlungsverhalten, Branchenereignisse (zum Beispiel eine Bankauflösung oder untragbare Tarife) und Marktgrößen sind nicht berücksichtigt. Woher ein Fallstrom kommt, lässt sich aus den Daten nicht ablesen.
- Es wird angenommen, dass alle Partner gleiche Grundvoraussetzungen haben. Fallzahlen müssten ins Verhältnis zur Marktgröße oder Kapazität gesetzt werden, beides liegt nicht vor.
- Einzelne Monate mit wenigen Fällen schwanken stark und sind vorsichtig zu lesen.

**Methodik**
- Junge Eingangsmonate enthalten noch viele offene Fälle (Reifegradproblem). Vergleiche gelten nur für Fälle gleichen Alters. Sichtbar auf „Überblick" im Säulendiagramm „Rückführung Ist vs. Plan" (jüngste Monate fallen ab) und auf „Abweichungsanalyse" in der Matrix, Zeile 2026 (viel Rot, Untertitel weist darauf hin).
- Die Laufzeit zählt nur abgeschlossene Fälle (Survivorship-Verzerrung). Betrifft die Karte „Ø Laufzeit" auf „Partner-Detail".
- Der Vorjahresvergleich auf Jahresebene ist für 2026 irreführend (nur Januar bis Juni).
- Die Zielerreichung ist nur je Partner und Zeitraum aussagekräftig. Der Plan liegt nicht nach Branche vor, bei einem Branchenfilter gibt das Measure deshalb leer zurück.

## Ausblick
- **Reifekurve:** Rückführung nach Alter des Falls, für faire Vergleiche junger und alter Fälle.
- **Forderungsklassen** statt nur Branche, um die Fallstruktur genauer zu trennen.
- **Plan** am Eingangsvolumen ausrichten oder zusätzlich eine Zielquote einführen.
- **Plan je Branche**, damit auch die Zielerreichung nach Branche ausgewertet werden kann.
- **Inaktive Beziehung über das Abschlussdatum** mit `USERELATIONSHIP` für „im Monat abgeschlossen".
- **DAX für gleiche Zeiträume** im Jahresvergleich.
- **Datenquelle in PostgreSQL** statt CSV, Transformationen in SQL.
- **Englische Kurzfassung** der Dokumentation.
