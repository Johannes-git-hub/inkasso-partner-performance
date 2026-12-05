# 3. Datenmodell

[← zurück zur Übersicht](../README.md)

## Überblick

```mermaid
erDiagram
    dim_partner ||--o{ fact_faelle : "partner_id"
    dim_partner ||--o{ fact_plan : "partner_id"
    dim_datum ||--o{ fact_faelle : "Date = eingangsdatum"
    dim_datum ||--o{ fact_plan : "Date = monat"
```

Alle Beziehungen sind 1:n, die Filterrichtung ist „einzeln" (von der Dimension zur Faktentabelle).

| Tabelle | Rolle | Körnung |
|---|---|---|
| `fact_faelle` | Faktentabelle (Ist) | ein Fall |
| `fact_plan` | Faktentabelle (Plan) | ein Partner und ein Eingangsmonat |
| `dim_partner` | Dimension | ein Partner |
| `dim_datum` | Dimension (Kalender) | ein Tag |

## Entscheidungen und Begründungen

**Galaxy-Schema statt Einzelstern.** Zwei Faktentabellen mit unterschiedlicher Körnung (Fall gegen Partner und Monat) teilen sich dieselben Dimensionen. Jede Faktentabelle bildet für sich einen sauberen Stern. *Alternative:* Plan und Ist in einer Tabelle, das ginge nur mit Detailverlust oder doppelt gezählten Werten.

**Keine direkte Beziehung zwischen den Faktentabellen.** `partner_id` ist in beiden Tabellen nicht eindeutig, eine Beziehung wäre n:n und würde Planwerte vervielfachen. Ist und Plan werden über die gemeinsamen Dimensionen (*conformed dimensions*) verglichen.

**Eine eigene Kalendertabelle.** Sie ist lückenlos und als Datumstabelle markiert, damit Time-Intelligence-Funktionen wie `SAMEPERIODLASTYEAR` funktionieren. Die automatische Datum-Hierarchie ist deaktiviert, damit nicht für jede Datumsspalte versteckte Tabellen entstehen.

**Filterrichtung „einzeln".** Beidseitige Filter können zu mehrdeutigen Filterwegen führen. Folge: Dimensionen sind nicht untereinander verknüpft, deshalb lässt sich zum Beispiel kein Slicer mit Feldern aus `dim_datum` und `dim_partner` kombinieren.

**`branche` bleibt in der Faktentabelle.** Es gibt nur drei Werte. Bei mehr Attributen würde eine eigene Dimension entstehen.

**Aktive Beziehung über das Eingangsdatum.** Fälle werden dem Monat ihres Eingangs zugeordnet. Eine zusätzliche, inaktive Beziehung über das Abschlussdatum (für „im Monat abgeschlossen") ist als Ausblick vorgesehen.

## Kalendertabelle (DAX)

```
dim_datum =
ADDCOLUMNS(
    CALENDAR(DATE(2024,1,1), DATE(2026,12,31)),
    "Jahr", YEAR([Date]),
    "Quartal", "Q" & QUARTER([Date]),
    "Monat Nr", MONTH([Date]),
    "Monat", FORMAT([Date], "MMM"),
    "Monatsanfang", DATE(YEAR([Date]), MONTH([Date]), 1)
)
```
