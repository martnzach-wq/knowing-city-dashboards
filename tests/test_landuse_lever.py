"""Land-use levers (built-in mechanism `landuse`): m scales the share of a CLUMondo measure. Needs the SD model."""

import os
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
SD = Path(os.environ.get("KNOWING_SD_MODEL", REPO.parent / "knowing-integrated-sd-model"))
CFG = REPO / "cities" / "south_westphalia" / "dashboard.yaml"
pytestmark = pytest.mark.skipif(not (SD / "city_config.py").exists(), reason="SD model not found")


def test_landuse_lever_scales_its_measure_only():
    from knowing_dash.adapter import SDAdapter

    a = SDAdapter(CFG, str(SD), workers=1)
    full = a.run(a.defaults(), {})
    half = a.run({**a.defaults(), "afforestation": 0.5}, {})
    gain = full.loc[2050, "lulucf_sink_afforestation"]
    assert gain > 0
    assert half.loc[2050, "lulucf_sink_afforestation"] == pytest.approx(0.5 * gain)
    assert half.loc[2050, "lulucf_sink_backlanes"] == pytest.approx(full.loc[2050, "lulucf_sink_backlanes"])
    assert half.loc[2050, "emissions_territorial"] == pytest.approx(full.loc[2050, "emissions_territorial"])
