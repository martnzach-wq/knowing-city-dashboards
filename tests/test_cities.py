"""Regression tests of every public city (rule K2): the pathway (all m = 1) reproduces the SD model at the scenario
PI, every lever at its lowest setting reproduces the reference (K14), and the central run equals the saved regression table cities/<city>/results/regression.csv. Needs the SD model
(KNOWING_SD_MODEL or ../knowing-integrated-sd-model); skipped without it. Update a regression table only on purpose:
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


def test_pathway_reproduces_the_model(adapter):
    from regsim.causal.strategy import strategy_outcomes

    path = strategy_outcomes(adapter.model, adapter.base, adapter.cfg.pi)
    run = adapter.run(adapter.defaults(), {})
    cols = [c for c in path.columns if c in run.columns]
    assert np.allclose(run[cols].to_numpy(), path[cols].to_numpy(), rtol=1e-12, atol=1e-9, equal_nan=True)


def test_central_run_equals_regression_table(adapter):
    from knowing_dash.regression import compare

    assert compare(adapter) == []


def test_lowest_setting_reproduces_the_reference(adapter):
    """Every lever at its lowest setting is the reference (K14): equal to the SD model at the reference PI."""
    name = adapter.reference_live
    ref = adapter.references[name]["results"]
    run = adapter.run(adapter.reference_multipliers(), {})
    cols = [c for c in ref.columns if c in run.columns]
    assert np.allclose(run[cols].to_numpy(), ref[cols].to_numpy(), rtol=1e-9, atol=1e-9, equal_nan=True)
