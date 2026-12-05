# 5. Analyse: Partner G im Frühjahr 2026

[← zurück zur Übersicht](../README.md)

## 1. Was ist aufgefallen?
Partner G bekommt von März bis Mai 2026 rund 220 statt rund 60 Fälle pro Monat. Die Zielerreichung nach Betrag liegt über 100 %, die Quote der abgeschlossenen Fälle bricht aber ein.

*Fundstelle:* Seite „Partner-Detail", aufgerufen per Drill-through auf Partner G (Seite „Überblick", Tabelle „Partnerübersicht", Rechtsklick auf Partner G). Säulendiagramm „Neu eingegangene Fälle je Monat": März bis Mai 2026 je rund 215 bis 226 Fälle, davor höchstens rund 75.

*Gewicht des Befunds:* Bei den Bankfällen aller Partner von März bis Mai 2026 entfallen 559 von 1.184 Fällen (rund 47 %) auf Partner G. Fundstelle: Seite „Abweichungsanalyse", Tabelle „…: nur Bankfälle", Spalte „Fälle (eingegangene)", Zeile Partner G und Zeile Gesamt. Der hohe Anteil offener Fälle betrifft also einen großen Teil des Bankgeschäfts in diesem Zeitraum und nicht nur einen Randbereich.

## 2. Womit wurde verglichen?
- Partner G im Frühjahr gegen sich selbst davor
- gegen alle **anderen** Partner im selben Zeitraum (der Gesamtwert enthält G selbst und verzerrt den Vergleich)
- **Bank gegen Bank**, um die Fallstruktur herauszurechnen

## 3. Befunde

Alle Werte gelten für Eingänge von März bis Mai 2026. Die Seite ist „Abweichungsanalyse", die Tabellen heißen „Partnervergleich, Eingänge März bis Mai 2026: alle Branchen" und „…: nur Bankfälle". Zeitraum (und bei der zweiten Tabelle die Branche Bank) sind im jeweiligen Visual voreingestellt, es muss nichts markiert werden.

| Kennzahl | Partner G | übrige 11 Partner zusammen | Fundstelle für Partner G |
|---|---|---|---|
| Rückführungsquote (abgeschlossen), nur Bank | 14,67 % | rund 32,9 % | Tabelle „nur Bankfälle", Zeile Partner G, Spalte Rückführungsquote |
| Rückführungsquote (abgeschlossen), alle Branchen | 17,07 % | rund 32,9 % | Tabelle „alle Branchen", Zeile Partner G |
| Anteil offener Fälle, nur Bank | 58,50 % | rund 19,7 % | Tabelle „nur Bankfälle", Spalte „Fälle (offener Anteil)" |
| Anteil offener Fälle, alle Branchen | 52,96 % | rund 20,6 % | Tabelle „alle Branchen", Spalte „Fälle (offener Anteil)" |
| Zielerreichung (Betrag) | 133,44 % | – | Tabelle „alle Branchen", Spalte Zielerreichung |

**Wie entsteht „übrige Partner zusammen"?** Diese Spalte steht in keinem Visual, weil die Gesamt-Zeile der Tabellen Partner G mit einrechnet (Quote alle Branchen: 29,49 %, offen 29,18 %). Zum Nachvollziehen in der bestehenden Tabelle: Tabelle anklicken, im Filterbereich bei „Filter für dieses Visual" im Feld `partner_name` Partner G abwählen, dann die Gesamt-Zeile ablesen. Danach den Filter wieder zurücksetzen (nicht speichern). Die Werte wurden außerdem außerhalb von Power BI mit denselben Definitionen gegen die CSV-Dateien nachgerechnet. Die Einzelwerte der anderen Partner liegen bei Bankfällen zwischen rund 25 und 45 % Quote und zwischen rund 12 und 27 % offenen Fällen (Tabelle „nur Bankfälle", mit Scrollbalken).

*Fundstelle der Zielerreichung über 100 %:* Seite „Abweichungsanalyse", Matrix „Zielerreichung nach Partner", Spalte Partner G: 112 % (2024), 122 % (2025), 110 % (2026), Gesamt 116 %.

Der Gesamtwert für G über alle 30 Monate (Quote 31,88 %, Laufzeit 120 gegen 118 Tage) wirkt unauffällig. *Fundstelle:* Seite „Partner-Detail" mit Drill-through auf Partner G (Tabelle nach Branche, Zeile Gesamt, und Karte Ø Laufzeit). Die 118 Tage über alle Partner zeigt dieselbe Seite ohne Auswahl, die Gesamtquote 31,93 % die Seite „Überblick". Er mischt aber normale Monate mit dem Auffälligkeitszeitraum und **verdeckt den Einbruch**. Erst die Aufteilung nach Zeiträumen zeigt ihn.

## 4. Erklärungen

| Erklärung | Einschätzung |
|---|---|
| **Fallstruktur** (mehr Bankfälle, höhere Forderungen) | erklärt nur einen Teil: Auch Bank gegen Bank bleibt eine große Lücke |
| **Bearbeitung oder Kapazität** | wird durch den hohen Anteil offener Fälle gestützt (Rückstau) |
| **Datenartefakt** (Status nicht gepflegt) | mit diesen Daten nicht auszuschließen |

Formulierung: *„Deutlicher Rückstau, vereinbar mit einem Kapazitätsengpass"*, kein Beweis. „Überlastung" lässt sich mit diesen Daten nicht belegen oder widerlegen, nur mit Argumenten stützen.

## 5. Warum bleibt die Zielerreichung über 100 %?
`Rückführung Zielerreichung` vergleicht absolute Euro. Mit dem Mehrfachen an Fällen kommt auch bei schlechter Quote mehr Geld herein. Der Plan wurde für den zusätzlichen Fallstrom nicht angehoben. Die Zielerreichung **verdeckt** damit ein Effizienzproblem: Menge sieht gut aus, Qualität nicht.

## 6. Was wissen wir nicht?
- Woher der zusätzliche Fallstrom kommt (neuer Mandant, neues Portfolio, Marktereignis)
- Wie leicht die Fälle einzutreiben sind (keine Informationen zu Schuldnern oder Forderungsarten)
- Kapazität der Partner (Mitarbeiterzahl, Marktgröße)
- ob die Pläne aller Partner nach denselben Kriterien erstellt wurden

## 7. Empfehlung
1. Beim Partnermanagement klären, ob G einen neuen Mandanten oder ein neues Portfolio bekommen hat.
2. Kapazität von G prüfen.
3. Zielerreichung und Quote **immer nebeneinander** steuern und klären, ob der Plan am Eingangsvolumen ausgerichtet oder als Zielquote definiert wird.
4. Den Anteil offener Fälle nach Alter als Frühwarnwert beobachten.

## Vorgehen im Report
Die Matrix „Zielerreichung nach Partner" (Seite „Abweichungsanalyse", aufklappbar von Jahr zu Quartal, Farbskala und Symbole für die Zielerreichung) zeigt, bei welchen Partnern es Abweichungen gibt. Per Drill-through auf die Seite „Partner-Detail" werden Fallzahl und Quote im Zeitverlauf, die Branchenverteilung und Ist gegen Plan je Monat angezeigt. Vergleichstabellen für März bis Mai 2026 (alle Branchen und nur Bank) liefern die Vergleichswerte oben.
