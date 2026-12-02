"""Backcast of a city dashboard: the lever multiples that meet every hard target (regsim `solve_backcast`, decision
D64), evaluated with the city's own adapter, so that every mechanism, option and hook of the dashboard applies.

    python -m knowing_dash.backcast cities/<city>/dashboard.yaml deviation|effort [--name NAME] [--option key=value]

deviation: closest to the strategy (min sum (m - 1)^2); effort: least effort (min sum m / hi). Each lever moves
within its slider bounds. Hard targets are the quantities in `targets.hard` of the configuration (outcomes of the
strategy file). The solution goes to <city>/results/backcast_<name>.json, which a preset can load (`file:`).
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

from knowing_dash.adapter import SDAdapter
from knowing_dash.app import sd_model_path
from knowing_dash.schema import TargetsFromStrategy


def solve(adapter: SDAdapter, objective: str, options: dict | None = None, maxiter: int = 60) -> dict:
    """Backcast with the adapter's runs (parallel when the adapter has workers)."""
    from regsim.causal.strategy import solve_backcast
    from regsim.config import StrategyFile

    t = adapter.cfg.targets
    if not isinstance(t, TargetsFromStrategy) or not t.hard:
        raise ValueError("the backcast needs targets from a strategy file with hard quantities")
    strategy = StrategyFile.from_yaml(adapter.root / t.file)
    opts = dict(options or {})
    groups = {lv.key: (lv.lo, lv.hi) for lv in adapter.levers}
    return solve_backcast(
        None,
        None,
        strategy,
        groups,
        list(t.hard),
        objective=objective,
        evaluate_many=lambda ms: adapter.run_many([(m, opts) for m in ms]),
        maxiter=maxiter,
    )


def main(argv: list[str]) -> None:
    if len(argv) < 2 or argv[1] not in ("deviation", "effort"):
        sys.exit(__doc__)
    config, objective = Path(argv[0]), argv[1]
    name = argv[argv.index("--name") + 1] if "--name" in argv else objective
    options = dict(a.split("=", 1) for i, a in enumerate(argv) if i > 0 and argv[i - 1] == "--option")
    adapter = SDAdapter(config, sd_model_path())
    t0 = time.time()
    sol = solve(adapter, objective, options)
    adapter.close()
    out = {
        "objective": objective,
        "options": options,
        "multipliers": {k: round(v, 4) for k, v in sol["multipliers"].items()},
        "margins": sol["margins"].round(5).to_dict("records"),
        "success": sol["success"],
        "message": sol["message"],
        "evaluations": sol["evaluations"],
    }
    path = adapter.root / "results" / f"backcast_{name}.json"
    path.write_text(json.dumps(out, indent=1))
    print(f"{name}: success {sol['success']} ({sol['message']}), {sol['evaluations']} runs, {time.time() - t0:.0f} s")
    print(sol["margins"].round(4).to_string(index=False))
    moved = {k: round(v, 2) for k, v in sol["multipliers"].items() if abs(v - 1) > 0.005}
    print("levers away from 1:", moved)
    print("written", path)


if __name__ == "__main__":
    main(sys.argv[1:])
