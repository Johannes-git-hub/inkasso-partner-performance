# Partner-Performance im Forderungsmanagement (Power BI)

Anfertigung eines Power-BI-Projekts zur Untersuchung der Leitfrage:
**Welche Rückführung liefern die Inkasso-Partner im Vergleich zum Plan, und woran liegen die Abweichungen?**

Als mögliche Ursachen der Abweichungen wurden die folgenden Möglichkeiten untersucht:
- **Fallvolumen** (Anzahl der Fälle, die ein Partner bekommt)
- **Fallstruktur** (Art der Fälle, z. B. Branche und Forderungshöhe)
- **Bearbeitungsgeschwindigkeit** (wie schnell Fälle abgeschlossen werden)  

<br>

> **Hinweis:** Alle Daten sind **synthetisch** (per Python erzeugt). Es gibt keine echten Kunden-, Partner- oder Unternehmensdaten. Die Auffälligkeiten sind bewusst eingebaut, gezeigt wird das **Vorgehen**, kein echtes Geschäftsergebnis.


## Vorschau des Power-BI Projekts
![Überblick](reports/img/ueberblick.png)

Weitere Seiten: [Abweichungsanalyse](reports/img/abweichungsanalyse.png) und [Partner-Detail für Partner G](reports/img/partner-detail-partner-g.png).

## Worum geht es?

Ein Team steuert 12 Partner in 7 Ländern. Es braucht ein Reporting, das Leistung möglichst fair nach bestehenden Kriterien vergleicht (Ist gegen Plan), Abweichungen sichtbar macht und bei einer Auffälligkeit die Ursachensuche unterstützt.

- 20.500 Fälle (Eingang Januar 2024 bis Juni 2026), 12 Partner, 7 Länder, 3 Branchen
- Gesamte Rückführungsquote rund 30 % (nur abgeschlossene Fälle: rund 32 %), Zielerreichung gesamt rund 100 %

## Kernbefund

**Partner G** erhält von März bis Mai 2026 rund 220 statt rund 60 Fälle pro Monat, überwiegend Bankfälle. Bei den Bankfällen aller Partner in diesem Zeitraum entfallen damit 559 von 1.184 (rund 47 %) auf G, der Befund betrifft also fast die Hälfte des Bankgeschäfts.

- Bei Bankfällen liegt die Rückführungsquote (abgeschlossene Fälle) von G bei rund 15 %, bei den übrigen Partnern zusammen im selben Zeitraum bei rund 33 %.
- Bei Bankfällen sind rund 58 % der Fälle von G noch offen, bei den übrigen Partnern rund 20 %.
- Die **Zielerreichung nach Betrag bleibt trotzdem über 100 %**, weil der Plan das zusätzliche Volumen nicht abbildet. Menge verdeckt hier ein Qualitätsproblem.
- Das spricht für einen Kapazitätsengpass bei der Bearbeitung des neuen Fallstroms. Ein Beweis ist es nicht, Details, Gegenargumente und die Fundstelle jeder Zahl im Bericht stehen in [Analyse Partner G](docs/05_analyse_partner_g.md).

## Woher kommen die Daten?

Echte Inkasso-Daten sind vertraulich. Deshalb sind alle Daten in diesem Projekt **synthetisch** und werden mit zwei kleinen Python-Skripten erzeugt. Jedes Skript hat eine eigene Aufgabe:

| Skript | Aufgabe | Ergebnis |
|---|---|---|
| `scripts/01_generate_clean_data.py` | Erzeugt eine **fehlerfreie Ausgangsbasis** aus Partnern, Fällen und Plan, ohne Fehler und ohne Sonderfälle. („Clean" meint hier fehlerfrei erzeugt, nicht nachträglich bereinigt.) | `data/clean/` (Zwischenergebnis, nicht im Repository) |
| `scripts/02_inject_scenarios.py` | Macht daraus **Rohdaten, wie sie in der Praxis ankommen**: Es baut Datenqualitätsprobleme ein (Dubletten, fehlende oder unlogische Datumsangaben, uneinheitliche Ländernamen) und ein Geschäftsszenario (Partner G erhält im Frühjahr 2026 deutlich mehr Fälle bei schlechterer Quote). | **`data/final/`: Diese drei CSV-Dateien werden in Power BI geladen.** |

```mermaid
flowchart LR
    A["Skript 01<br/>fehlerfreie Basisdaten"] --> B["Skript 02<br/>baut Fehler und<br/>Partner-G-Szenario ein"]
    B --> C["data/final/<br/>3 CSV-Dateien (Rohdaten)"]
    C --> D["Power BI<br/>Power Query bereinigt"]
    D --> E["Datenmodell,<br/>Measures, Report"]
```

**Für Power BI gilt:** Geladen wird ausschließlich `data/final/` (20.620 Zeilen in `faelle.csv`, nach dem Entfernen der Dubletten bleiben 20.500 Fälle). Diese Dateien sind **bewusst noch nicht aufbereitet**. Die Bereinigung geschieht in Power BI (Power Query), siehe [Daten und Datenqualität](docs/02_daten_und_datenqualitaet.md). `data/clean/` wird nicht geladen.

**Warum zwei Skripte?**
- **Echte Daten sind nie sauber.** Ohne Skript 02 gäbe es in Power Query nichts zu bereinigen und in der Analyse nichts zu finden. Das Projekt soll zeigen, wie man mit unsauberen Daten umgeht.
- **Das Szenario ist bekannt.** Deshalb lässt sich prüfen, ob die Analyse die eingebaute Auffälligkeit tatsächlich findet. Bei echten Daten ist die Ursache vorher unbekannt.
- **Die Trennung macht nachvollziehbar,** welche Fehler und Sonderfälle absichtlich eingebaut wurden und welche Daten davor vorlagen.

Skript 02 enthält den Lösungsschlüssel der Analyse. Wer die Analyse selbst nachvollziehen möchte, liest es am besten erst nach der eigenen Auswertung.

## Was zeigt das Projekt?

| Bereich | Umsetzung |
|---|---|
| Datenmodell | Galaxy-Schema (Variante des Sternschemas mit zwei Faktentabellen, Ist und Plan, die sich die Dimensionen Partner und Datum teilen) |
| Datenaufbereitung | Power Query: Gebietsschema, Dubletten, Prüfspalte für Datenqualität, Laufzeitberechnung |
| DAX-Measures | Quoten, Plan/Ist, Vorjahresvergleich, Filterkontext (`CALCULATE`, `DIVIDE`, `SAMEPERIODLASTYEAR`) |
| Analyse | Matrix mit bedingter Formatierung, Drill-through-Seite, fairer Vergleich (gleiche Branche, gleicher Zeitraum) |
| Datengenerierung | Python (pandas), reproduzierbar mit festem Seed |

## Dokumentation

Diese Seite ist die Kurzfassung. Die folgenden Dokumente sind ausführlicher und nennen bei den Befunden, in welchem Visual (Seite, Visual, Filter) sie sich im Bericht nachvollziehen lassen:

1. [Fragestellung und Kennzahlen](docs/01_fragestellung_und_kennzahlen.md)
2. [Daten und Datenqualität](docs/02_daten_und_datenqualitaet.md)
3. [Datenmodell](docs/03_datenmodell.md)
4. [DAX-Measures](docs/04_dax_measures.md)
5. [Analyse Partner G](docs/05_analyse_partner_g.md)
6. [Report-Aufbau und Visual-Wahl](docs/06_report_aufbau.md)
7. [Limitationen und Ausblick](docs/07_limitationen_und_ausblick.md)

## Den Bericht erkunden (Power BI Desktop)

Der Bericht ist zum Ausprobieren gebaut. Screenshots und PDF zeigen nur den Startzustand. Slicer, Aufklappen und Drill-through erschließen sich erst im interaktiven Bericht, daher lohnt sich Power BI Desktop. Ein möglicher Rundgang:

1. **Überblick:** Die Slicer „Eingangsjahr" und „Land des Partners" setzen, alle Visuals reagieren. Am Säulendiagramm gilt: Die neuesten Eingangsmonate sind noch unvollständig, weil viele Fälle offen sind.
2. **Abweichungsanalyse:** In der Matrix lassen sich die Jahre über das Plus-Symbol vor dem Jahr in Quartale aufklappen. Partner G liegt bei der Zielerreichung über 100 %. In den Vergleichstabellen (Eingänge März bis Mai 2026) hat Partner G dagegen die niedrigste Rückführungsquote und den höchsten Anteil offener Fälle.
3. **Drill-through:** Auf der Seite „Überblick" in der Tabelle „Partnerübersicht" Rechtsklick auf „Partner G", dann *Drillthrough → Partner-Detail*. Die Seite „Partner-Detail" zeigt nun die Fälle je Monat, die Quote, Ist gegen Plan und die Branchen dieses Partners. Zurück geht es mit der Pfeil-Schaltfläche oben links (in Power BI Desktop mit Strg+Klick).
4. **Für motivierte Leser zum Reindenken in das Projekt:** Warum liegt die Zielerreichung von Partner G über 100 %, obwohl seine Quote einbricht? Die Auflösung steht in [Analyse Partner G](docs/05_analyse_partner_g.md).

## Projekt ansehen und ausführen

- **Ohne Power BI:** Screenshots in `reports/img/` und PDF-Export in `reports/`. Die `.pbix`-Datei lässt sich auf GitHub herunterladen. Sie öffnet sich nur mit Power BI Desktop (Windows).
- **Mit Power BI Desktop:** `powerbi/inkasso_partner_performance.pbix` öffnen. Der Ordnerpfad zu den CSV-Dateien ist an folgender Stelle zu finden: *Start → Daten transformieren → Parameter verwalten*, Parameter `DatenOrdner` (mit abschließendem Backslash, z. B. `C:\inkasso-partner-performance\data\final\`). Danach *Schließen & Übernehmen*. 
Beachte: Beträge werden mit Gebietsschema *Englisch (USA)* gelesen, weil die CSV-Dateien einen Dezimalpunkt nutzen.
- **Daten neu erzeugen** (optional, Python 3, `pip install -r requirements.txt`; die fertigen Dateien liegen bereits in `data/final/`), aus dem Hauptordner:

```
python scripts/01_generate_clean_data.py
python scripts/02_inject_scenarios.py
```

Dank festem Zufalls-Seed entstehen bei jedem Lauf identische Dateien. Was die beiden Skripte tun und warum es zwei gibt, steht oben unter „Woher kommen die Daten?".

## Struktur

```
├─ README.md
├─ docs/          vertiefende Dokumentation
├─ data/final/    die 3 CSV-Rohdateien, die Power BI lädt (synthetisch)
├─ scripts/       01 = fehlerfreie Basisdaten, 02 = eingebaute Fehler und Szenario (Python)
├─ powerbi/       .pbix-Datei
└─ reports/       PDF-Export und Screenshots
```

## Autor

Johannes Brenner, Hamburg. B.A. Internationale Wirtschaft und Entwicklung, Weiterbildung Data Science.
