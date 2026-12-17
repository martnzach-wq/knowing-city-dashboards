"""Observed heating and cooling degree days of the NUTS-3 region of Granollers (ES511 Barcelona) from Eurostat
`nrg_chddr2_a` (JRC method: HDD = 18 degC - Tmean on days with Tmean <= 15 degC; CDD = Tmean - 21 degC on days with
Tmean >= 24 degC), with the NUTS-2 and national values for comparison. Writes data/eurostat_degree_days.csv and
prints the mean of the eleven years 2014-2024 around the anchor year 2019, the anchor of the climate members in
dashboard.yaml (decision K52).
Usage (repository root): python cities/granollers/scripts/eurostat_degree_days.py"""

import itertools
from pathlib import Path

import pandas as pd
import requests

URL = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_chddr2_a"
GEO = ("ES511", "ES51", "ES")
WINDOW = (2014, 2024)
OUT = Path(__file__).resolve().parents[1] / "data" / "eurostat_degree_days.csv"


def fetch() -> pd.DataFrame:
    r = requests.get(URL, params=[("geo", g) for g in GEO] + [("unit", "NR"), ("sinceTimePeriod", "2000")], timeout=60)
    r.raise_for_status()
    d = r.json()
    cats = [list(d["dimension"][k]["category"]["index"]) for k in d["id"]]
    rows = [
        dict(zip(d["id"], combo, strict=True), value=d["value"][str(i)])
        for i, combo in enumerate(itertools.product(*cats))
        if str(i) in d["value"]
    ]
    df = pd.DataFrame(rows).rename(columns={"indic_nrg": "indicator", "time": "year"})
    df["year"] = df.year.astype(int)
    df["source"] = f"Eurostat nrg_chddr2_a (updated {d.get('updated', 'n/a')})"
    return df[["geo", "indicator", "year", "value", "source"]].sort_values(["geo", "indicator", "year"])


def main() -> None:
    df = fetch()
    df.to_csv(OUT, index=False)
    w = df[(df.geo == GEO[0]) & df.year.between(*WINDOW)]
    print(w.groupby("indicator").value.mean().round(1).to_string())


if __name__ == "__main__":
    main()
