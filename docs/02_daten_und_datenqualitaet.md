# 2. Daten und Datenqualität

[← zurück zur Übersicht](../README.md)

## Datenquelle
Alle Daten sind synthetisch und werden in zwei Schritten mit Python erzeugt (`scripts/`, fester Seed, damit reproduzierbar): Skript 01 erzeugt fehlerfreie Basisdaten, Skript 02 baut Datenqualitätsprobleme und ein Partner-Szenario ein. Power BI lädt die Ergebnisse von Skript 02 (`data/final/`) als Rohdaten und bereinigt sie selbst (Ablauf und Begründung: [README](../README.md#woher-kommen-die-daten)). Das hat zwei Vorteile: Es gibt keine Datenschutzfragen, und die Ursachen der Auffälligkeiten sind bekannt, sodass die Analyse überprüfbar ist (siehe [Limitationen](07_limitationen_und_ausblick.md)).

## Tabellen

| Tabelle | Eine Zeile steht für | Inhalt |
|---|---|---|
| `partner.csv` | einen Partner | Name, Land (12 Partner, 7 Länder) |
| `faelle.csv` | einen Inkasso-Fall | Eingang, Branche, Forderung, Rückführung, Abschluss, Status |
| `plan.csv` | einen Partner in einem Eingangsmonat | geplante Rückführung in Euro |

## Spalten (Auswahl)

| Spalte | Bedeutung |
|---|---|
| `fall_id` | eindeutige Nummer eines Falls |
| `partner_id` | Schlüssel zur Partnertabelle |
| `eingangsdatum` | Tag, an dem der Fall beim Partner einging |
| `branche` | Telekom, Bank oder Energie |
| `forderung_eur` | Höhe der Forderung |
| `rueckfuehrung_eur` | bislang zurückgeholter Betrag (bei offenen Fällen 0) |
| `abschlussdatum` | leer bei offenen Fällen |
| `status` | „offen" oder „abgeschlossen" |
| `plan_rueckfuehrung_eur` | geplante Rückführung (Partner und Monat) |

## Datenqualitätsprotokoll

| Befund | Anzahl | Entscheidung | Begründung |
|---|---|---|---|
| Doppelte `fall_id` | 120 | **löschen** | Kopien würden Fallzahl und Beträge verdoppeln |
| Abgeschlossen ohne Abschlussdatum | 80 | **markieren**, Laufzeit leer | Fall und Rückführung sind real, nur die Laufzeit ist nicht berechenbar |
| Abschluss vor Eingang | 59 | **markieren**, Laufzeit leer | Welches Datum falsch ist, ist unbekannt, deshalb keine Raterei |
| Land „Niederlande" statt „NL" | 1 | **korrigieren** | einheitliche Schreibweise für Filter und Gruppierung |
| Dezimalpunkt als Tausendertrenner gelesen | alle Betragsspalten | **korrigieren** | Typ mit Gebietsschema *Englisch (USA)* setzen |

Leere Abschlussdaten bei offenen Fällen sind **kein** Befund, sondern korrekt.

*Fundstelle:* Diese Befunde stammen nicht aus einer Berichtsseite, sondern aus Power Query (*Start → Daten transformieren*): Spaltenprofil und Spaltenqualität (Ansicht auf „gesamtes Dataset" gestellt), Prüfregel für doppelte `fall_id` und die Spalte `dq_hinweis`. Das Ergebnis (20.500 Fälle nach Entfernen der Dubletten) zeigt der Bericht auf der Seite „Überblick" in der Karte „Allgemeiner Überblick" (Eingegangene Fälle).

**Umsetzung:** Eine Prüfspalte `dq_hinweis` markiert Zeilen mit Auffälligkeiten (Ergebnis nach Bereinigung: 20.361 ok, 80 und 59 markiert, insgesamt 20.500 Fälle). Die Laufzeit (`laufzeit_tage`) wird nur berechnet, wenn das Abschlussdatum vorhanden und nicht vor dem Eingang liegt. So verfälschen markierte Fälle den Durchschnitt nicht und gehen mit ihrer Rückführung trotzdem in die Beträge ein.

## Erkenntnisse aus der Aufbereitung
- **Plausibilitätsprüfung vor dem Bau:** Falsch gelesene Beträge (Rückführung höher als Forderung) fielen nur durch eine fachliche Plausibilitätsüberlegung auf, nicht durch einen Fehler in Power BI. Seitdem gilt: Kontrollsumme gegen die Rohdatei und Prüfregeln.
- **Rohdaten bleiben unverändert:** Nach dem Öffnen und Speichern einer CSV in einem anderen Programm enthielten Spaltennamen und Werte führende Leerzeichen. Rohdaten werden nicht verändert, Bereinigung erfolgt ausschließlich in Power Query (Trimmen von Spaltennamen und Textwerten).
- **Spaltenprofil:** Es berücksichtigt standardmäßig nur die ersten 1.000 Zeilen. Für Qualitätsprüfungen auf „gesamtes Dataset" umstellen.
