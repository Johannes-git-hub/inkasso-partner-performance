# 1. Fragestellung und Kennzahlen

[← zurück zur Übersicht](../README.md)

## Fachlicher Hintergrund (kurz)
Ein **Gläubiger** (z. B. Bank, Telekom- oder Energieanbieter) hat eine offene Forderung. Ein **Fall** ist genau eine solche Forderung. Sie wird über einen lokalen **Partner** im Ausland bearbeitet. **Erfolg** heißt, dass Geld zurückgeholt wird (**Rückführung**). Je älter ein Fall wird, desto unwahrscheinlicher ist die Zahlung, deshalb zählt auch die **Geschwindigkeit**.

Die Definitionen unten sind gängige Branchenlogik und im Projekt festgelegt. In einem echten Umfeld würden sie mit den Stakeholdern abgeglichen.

## Leitfrage
*Welche Rückführung liefern die Inkasso-Partner im Vergleich zum Plan, und woran liegen die Abweichungen?*

Mögliche Ursachen, die der Bericht trennbar machen soll: **Fallvolumen**, **Fallstruktur** (z. B. Branche, Forderungshöhe) und **Bearbeitungsgeschwindigkeit**. Im Bericht steht die Kurzform „Wo weichen Partner vom Plan ab, und woran liegt es?" als Untertitel unter dem Titel „Rückführung der Inkasso-Partner im Vergleich zum Plan" auf der Seite „Überblick".

## Stakeholder-Annahme
Das Partnermanagement will Partner vergleichen, Abweichungen früh erkennen und bei Auffälligkeiten die Ursache eingrenzen.

## Kennzahlen

| Kennzahl | Definition |
|---|---|
| Fälle (Eingang) | Anzahl Fälle nach Eingangsdatum |
| Rückführungsquote (Betrag) | Σ Rückführung ÷ Σ Forderung |
| Erfolgsquote (Fälle) | Fälle mit Rückführung > 0 ÷ alle Fälle |
| Ø Laufzeit | Mittelwert (Abschlussdatum − Eingangsdatum), nur abgeschlossene Fälle |
| Zielerreichung | Ist-Rückführung ÷ Plan-Rückführung |
| Anteil offener Fälle | Fälle mit Status „offen" ÷ alle Fälle |

**Warum Betrag und Fallquote?** Die Betragsquote ist nach Forderungshöhe gewichtet, die Fallquote zählt nur Fälle. Erst beide zusammen zeigen, ob ein Partner viele kleine oder wenige große Fälle gut einholt.

## Wichtige fachliche Entscheidung: offene Fälle
Offene Fälle haben noch keine verbuchte Rückführung, stehen aber mit voller Forderung im Nenner. Das drückt die Quote vor allem bei jungen Eingangsmonaten (Kohortenproblem). Deshalb wird zusätzlich die **Quote nur für abgeschlossene Fälle** ausgewiesen und der **Anteil offener Fälle** getrennt gezeigt.

## Annahmen
- Der Plan ist ein Betrag in Euro je Partner und Eingangsmonat (Forderungsvolumen × Zielquote von 28–34 %).
- Rückführung kann in den Daten nicht größer sein als die Forderung (Zinsen und Kosten sind nicht modelliert).
- Alle Partner werden nach denselben Kriterien geplant.
- **Stichtag der Daten ist der 30.09.2026** („heute“ im Datensatz). Fälle, die erst danach enden würden, sind offen. Eingänge gibt es von Januar 2024 bis Juni 2026.
