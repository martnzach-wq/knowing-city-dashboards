"""Regression table of a city: the central run (all m = 1, default options) and the reference runs, saved as
cities/<city>/results/regression.csv and compared by the tests.

    python -m knowing_dash.regression cities/<city>/dashboard.yaml [--write]
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

RTOL = 1e-9


def table(adapter) -> pd.DataFrame:
    runs = {"central": adapter.run(adapter.defaults(), {})}
    runs |= {f"reference_{k}": v["results"] for k, v in adapter.references.items()}
    long = [r.reset_index().melt(id_vars="year", var_name="quantity").assign(run=n) for n, r in runs.items()]
    return pd.concat(long, ignore_index=True)[["run", "quantity", "year", "value"]]


def path_of(adapter) -> Path:
    return adapter.root / "results" / "regression.csv"


def compare(adapter) -> list[str]:
    """Differences between the current runs and the saved table (empty: identical within RTOL)."""
    saved = pd.read_csv(path_of(adapter))
    now = table(adapter)
    m = saved.merge(now, on=["run", "quantity", "year"], how="outer", suffixes=("_saved", "_now"), indicator=True)
    out = [f"missing in one table: {r.run} {r.quantity} {r.year}" for r in m[m._merge != "both"].itertuples()]
    both = m[m._merge == "both"]
    a, b = both.value_saved.to_numpy(float), both.value_now.to_numpy(float)
    bad = ~np.isclose(a, b, rtol=RTOL, atol=1e-9, equal_nan=True)
    out += [f"{r.run} {r.quantity} {r.year}: {r.value_saved} -> {r.value_now}" for r in both[bad].itertuples()]
    return out


def main(argv: list[str]) -> None:
    from knowing_dash.adapter import SDAdapter
    from knowing_dash.app import sd_model_path

    a = SDAdapter(argv[0], sd_model_path(), workers=1)
    if "--write" in argv:
        path_of(a).parent.mkdir(parents=True, exist_ok=True)
        table(a).to_csv(path_of(a), index=False)
        print("written", path_of(a))
    else:
        diff = compare(a)
        print("\n".join(diff[:20]) or "identical")
        sys.exit(1 if diff else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
