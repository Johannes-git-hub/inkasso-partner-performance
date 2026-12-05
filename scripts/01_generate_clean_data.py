"""Teil 1: erzeugt saubere synthetische Inkasso-Daten (alle Daten sind frei erfunden).

Aufruf aus dem Repository-Hauptordner: python scripts/01_generate_clean_data.py
Ergebnis: drei CSV-Dateien in ./data/clean/
  partner.csv  - Stammdaten der Partner (1 Zeile je Partner)
  faelle.csv   - 1 Zeile je Inkasso-Fall (Eingang, Forderung, Rückführung, Abschluss)
  plan.csv     - Plan-Rückführung in EUR je Partner und Eingangsmonat

Variablen-Überblick (Details im Kommentar direkt an der jeweiligen Stelle):
  N          Anzahl der Fälle
  STICHTAG   "heute" im Datensatz; Fälle, die danach enden würden, sind noch offen
  p_basis    Grund-Wahrscheinlichkeit, dass ein Fall zahlt (je Partner verschieden)
  p_zahlung  p_basis, bei großen Forderungen um 10 Prozentpunkte gesenkt
  zahlt      Zufallsentscheidung je Fall: True = es wird (teilweise) gezahlt
  anteil     Anteil der Forderung, der im Zahlungsfall zurückkommt
  laufzeit   Bearbeitungsdauer in Tagen
  offen      True = Fall ist am STICHTAG noch nicht abgeschlossen
"""
import numpy as np
import pandas as pd
from pathlib import Path

rng = np.random.default_rng(42)          # fester Seed -> bei jedem Lauf dieselben Daten
OUT = Path("data/clean"); OUT.mkdir(parents=True, exist_ok=True)
STICHTAG = pd.Timestamp("2026-09-30")    # "heute" im Datensatz
N = 20000                                # Anzahl Fälle

# --- Partner (Dimension) ---
partner = pd.DataFrame({
    "partner_id": range(1, 13),
    "partner_name": [f"Partner {c}" for c in "ABCDEFGHIJKL"],
    "land": ["PL", "PL", "ES", "ES", "IT", "IT", "FR", "FR", "NL", "RO", "GR", "GR"],
})

# --- Fälle (Fakten) ---
fall = pd.DataFrame({"fall_id": np.arange(1, N + 1)})
# Jeder Fall wird einem Partner zugeordnet; die Partner sind unterschiedlich groß (Dirichlet-Gewichte)
fall["partner_id"] = rng.choice(partner.partner_id, N, p=rng.dirichlet(np.ones(12) * 6))
# Eingangsdatum: zufälliger Tag zwischen 01.01.2024 und 30.06.2026
start, ende = pd.Timestamp("2024-01-01"), pd.Timestamp("2026-06-30")
fall["eingangsdatum"] = start + pd.to_timedelta(rng.integers(0, (ende - start).days + 1, N), unit="D")
fall["branche"] = rng.choice(["Telekom", "Bank", "Energie"], N, p=[0.40, 0.35, 0.25])
# mult: Branchenfaktor - Bank-Forderungen sind im Schnitt höher, Telekom niedriger
mult = fall["branche"].map({"Telekom": 0.8, "Bank": 1.6, "Energie": 1.0})
# Forderungshöhe: viele kleine, wenige sehr große Beträge (Lognormalverteilung), in EUR
fall["forderung_eur"] = np.round(rng.lognormal(6.5, 0.9, N) * mult, 2)

# p_basis: Grund-Zahlungswahrscheinlichkeit je Partner (zwischen 45 % und 70 %) = "Qualität" des Partners
p_basis = rng.uniform(0.45, 0.70, 12)[fall.partner_id - 1]
# p_zahlung: Wahrscheinlichkeit je Fall; Forderungen über 2000 EUR sind schwerer einzutreiben (-10 Prozentpunkte)
p_zahlung = np.where(fall.forderung_eur > 2000, p_basis - 0.10, p_basis)
# zahlt: Würfelwurf je Fall mit Wahrscheinlichkeit p_zahlung -> True/False
zahlt = rng.random(N) < p_zahlung
# anteil: Teilzahlungen, im Schnitt ca. 60 % der Forderung (Beta-Verteilung zwischen 0 und 1)
anteil = rng.beta(3, 2, N)
fall["rueckfuehrung_eur"] = np.where(zahlt, np.round(fall.forderung_eur * anteil, 2), 0.0)

# laufzeit: Bearbeitungsdauer in Tagen, Ø ca. 120 Tage (Gammaverteilung)
laufzeit = np.ceil(rng.gamma(4, 30, N)).astype(int)
abschluss = fall["eingangsdatum"] + pd.to_timedelta(laufzeit, unit="D")
# offen: Fälle, die erst nach dem Stichtag enden würden, sind noch offen
offen = abschluss > STICHTAG
fall["abschlussdatum"] = abschluss.where(~offen)       # offene Fälle: kein Abschlussdatum
fall["rueckfuehrung_eur"] = np.where(offen, 0.0, fall["rueckfuehrung_eur"])  # noch nichts verbucht
fall["status"] = np.where(offen, "offen", "abgeschlossen")

# --- Plan: Plan-Rückführung in EUR je Partner und Eingangsmonat ---
# Berechnung: Forderungsvolumen des Monats x Zielquote (zufällig 28-34 %). Gespeichert wird der EUR-Betrag, nicht die Quote.
fall["monat"] = fall["eingangsdatum"].dt.to_period("M").dt.to_timestamp()
plan = fall.groupby(["partner_id", "monat"], as_index=False)["forderung_eur"].sum()
plan["plan_rueckfuehrung_eur"] = np.round(plan.forderung_eur * rng.uniform(0.28, 0.34, len(plan)), 2)
plan = plan.drop(columns="forderung_eur")

partner.to_csv(OUT / "partner.csv", index=False)
fall.drop(columns="monat").to_csv(OUT / "faelle.csv", index=False)
plan.to_csv(OUT / "plan.csv", index=False)
print("Teil 1 fertig:", len(fall), "Fälle,", len(plan), "Planzeilen")
