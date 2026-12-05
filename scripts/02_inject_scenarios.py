"""Teil 2: baut Szenarien und Datenqualitätsprobleme in die sauberen Daten ein (Lösungsschlüssel der Analyse).

Aufruf aus dem Repository-Hauptordner: python scripts/02_inject_scenarios.py
Eingabe: ./data/clean/   Ausgabe: ./data/final/ (die Dateien, die in Power BI geladen werden)

Eingebaut sind:
  A  Fallstrom-Szenario: Partner 7 ("Partner G") erhält von März bis Mai 2026 zusätzlich 500 Bankfälle
     mit hohen Forderungen, niedriger Zahlungswahrscheinlichkeit (25 %) und längerer Bearbeitungsdauer.
     Der Plan (plan.csv) kennt diese zusätzlichen Fälle nicht.
  B  Datenqualität: 120 doppelte Datensätze, 80 abgeschlossene Fälle ohne Abschlussdatum,
     60 Fälle mit Abschlussdatum vor dem Eingangsdatum, ein Land als "Niederlande" statt "NL".
"""
import numpy as np
import pandas as pd
from pathlib import Path

rng = np.random.default_rng(7)
IN, OUT = Path("data/clean"), Path("data/final"); OUT.mkdir(parents=True, exist_ok=True)
f = pd.read_csv(IN / "faelle.csv", parse_dates=["eingangsdatum", "abschlussdatum"])
p = pd.read_csv(IN / "partner.csv")
plan = pd.read_csv(IN / "plan.csv")
STICHTAG = pd.Timestamp("2026-09-30")

# A: Neuer Fallstrom bei Partner 7 im Frühjahr 2026
n = 500
neu = pd.DataFrame({"fall_id": np.arange(f.fall_id.max() + 1, f.fall_id.max() + 1 + n), "partner_id": 7})
neu["eingangsdatum"] = pd.Timestamp("2026-03-01") + pd.to_timedelta(rng.integers(0, 92, n), unit="D")
neu["branche"] = "Bank"
neu["forderung_eur"] = np.round(rng.lognormal(7.3, 0.7, n), 2)
zahlt = rng.random(n) < 0.25
neu["rueckfuehrung_eur"] = np.where(zahlt, np.round(neu.forderung_eur * rng.beta(2, 4, n), 2), 0.0)
ende = neu.eingangsdatum + pd.to_timedelta(np.ceil(rng.gamma(4, 55, n)).astype(int), unit="D")
offen = ende > STICHTAG
neu["abschlussdatum"] = ende.where(~offen)
neu["rueckfuehrung_eur"] = np.where(offen, 0.0, neu.rueckfuehrung_eur)
neu["status"] = np.where(offen, "offen", "abgeschlossen")
f = pd.concat([f, neu], ignore_index=True)

# B: Datenqualität
dups = f.sample(120, random_state=1)
f = pd.concat([f, dups], ignore_index=True)                       # doppelte Datensätze
zu = f[f.status == "abgeschlossen"].sample(80, random_state=2).index
f.loc[zu, "abschlussdatum"] = pd.NaT                              # abgeschlossen, aber ohne Datum
neg = f[f.status == "abgeschlossen"].sample(60, random_state=3).index
f.loc[neg, "abschlussdatum"] = f.loc[neg, "eingangsdatum"] - pd.Timedelta(days=5)   # Abschluss vor Eingang
p.loc[p.land == "NL", "land"] = "Niederlande"                      # uneinheitliche Schreibweise

f = f.sort_values("fall_id").reset_index(drop=True)
p.to_csv(OUT / "partner.csv", index=False)
f.to_csv(OUT / "faelle.csv", index=False)
plan.to_csv(OUT / "plan.csv", index=False)
print("Teil 2 fertig. Daten liegen in ./data/final/ ->", len(f), "Zeilen in faelle.csv")
