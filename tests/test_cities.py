"""Regression tests of every public city (rule K2): the pathway (all m = 1) reproduces the SD model at the scenario
PI, every lever at its lowest setting reproduces the reference (K14), and the central run equals the saved regression
table cities/<city>/results/regression.csv. Needs the SD model (KNOWING_SD_MODEL or ../knowing-integrated-sd-model);
skipped without it. Update a regression table only on purpose:
python -m knowing_dash.regression cities/<city>/dashboard.yaml --write"""

import os
from pathlib import Path

import numpy as np
import pytest

REPO = Path(__file__).resolve().parents[1]
SD = Path(os.environ.get("KNOWING_SD_MODEL", REPO.parent / "knowing-integrated-sd-model"))
CITIES = sorted(p for p in (REPO / "cities").glob("*/dashboard.yaml"))
pytestmark = pytest.mark.skipif(not (SD / "city_config.py").exists(), reason="SD model not found")


@pytest.fixture(scope="module", params=CITIES, ids=lambda p: p.parent.name)
def adapter(request):
    from knowing_dash.adapter import SDAdapter

    a = SDAdapter(request.param, str(SD), workers=1)
    yield a
    a.close()


def _indicators(adapter) -> set[str]:
    """Columns the dashboard takes from the climate driver or computes on its own population (they replace a model
    output of the same name, e.g. the tropical nights of the heat-health submodel)."""
    out = set(adapter.cfg.climate.indicators) if adapter.driver is not None else set()
    if adapter.cfg.per_capita is not None:  # per-capita values on the dashboard's own population
        out |= {f"{q}_per_capita" for q in adapter.cfg.per_capita.quantities}
    return out


def test_pathway_reproduces_the_model(adapter):
    from regsim.causal.strategy import strategy_outcomes

    path = strategy_outcomes(adapter.model, adapter.base, adapter.cfg.pi)
    run = adapter.run(adapter.defaults(), {})
    cols = [c for c in path.columns if c in run.columns and c not in _indicators(adapter)]
    assert np.allclose(run[cols].to_numpy(), path[cols].to_numpy(), rtol=1e-12, atol=1e-9, equal_nan=True)


def test_central_run_equals_regression_table(adapter):
    from knowing_dash.regression import compare

    assert compare(adapter) == []


def test_lowest_setting_reproduces_the_reference(adapter):
    """Every lever at its lowest setting is the reference (K14): equal to the SD model at the reference PI."""
    name = adapter.reference_live
    ref = adapter.references[name]["results"]
    run = adapter.run(adapter.reference_multipliers(), {})
    cols = [c for c in ref.columns if c in run.columns and c not in _indicators(adapter)]
    assert np.allclose(run[cols].to_numpy(), ref[cols].to_numpy(), rtol=1e-9, atol=1e-9, equal_nan=True)


def test_backcast_presets_meet_the_hard_targets(adapter):
    """Every saved backcast solution (preset with a file) still meets the hard targets, or misses them by no more than
    the preset's declared shortfall: it must be solved again when the model or the targets change."""
    from regsim.app.strategy_adapter import target_status

    hard = [t for t in adapter.targets if t.hard]
    for name, p in adapter.presets.items():
        if not adapter.cfg.presets[name].file or not hard:
            continue
        status = target_status(adapter.run(p["multipliers"], p["options"]), hard)
        assert (status.margin >= -1e-3 - adapter.cfg.presets[name].shortfall).all(), name


def test_response_band_moves_the_pathway_only(adapter):
    """Each band end changes the pathway's mobility and leaves the reference (no levers) unchanged."""
    for b in adapter.response_bands:
        path = adapter.run(adapter.defaults(), {"band": b})
        central = adapter.run(adapter.defaults(), {})
        assert abs(path.loc[2035, "trip_share_car"] - central.loc[2035, "trip_share_car"]) > 1e-3, b
        ref = adapter.run(adapter.reference_multipliers(), {"band": b})
        base = adapter.run(adapter.reference_multipliers(), {})
        assert np.allclose(ref["trip_share_car"], base["trip_share_car"], rtol=1e-9), b


def test_context_figures_pass_the_stable_y_axis(adapter):
    """The overview fixes the y axis of every chart (regsim D75); the context figures of a city (e.g. the IESopt
    weather-year dumbbell chart, categories on the y axis) keep their own axes."""
    from regsim.app.strategy_dash import hold_y

    for k, f in adapter.context_figures.items():
        for lang in adapter.cfg.languages:
            assert hold_y(f.make(lang), None) is None, k


def test_every_city_shows_the_logo(adapter):
    assert adapter.logo is not None and adapter.logo.src.startswith("data:image/svg+xml")


def test_net_import_split_into_import_and_export(adapter):
    """The net import of the electricity chart is stacked on the local generation, a net export drawn below zero."""
    parts = adapter.stacks.get("power_mix", [])
    net = [p for p in parts if p.quantity == "power_net_import"]
    assert len(net) == 1 and net[0].negative.get("en") == "Net export" and not net[0].overlay
