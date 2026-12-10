"""Climate driver path of the package (decision K12) with a synthetic driver on the Tallinn configuration: the
reference choice leaves the run unchanged, a member that follows the reference degree-day paths reproduces it, a
warmer member lowers heat demand, and the band runs over every member. Needs the SD model; skipped without it."""

import os
import shutil
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
import yaml

REPO = Path(__file__).resolve().parents[1]
SD = Path(os.environ.get("KNOWING_SD_MODEL", REPO.parent / "knowing-integrated-sd-model"))
pytestmark = pytest.mark.skipif(not (SD / "city_config.py").exists(), reason="SD model not found")
CITY = REPO / "cities" / "tallinn"
YEARS = np.arange(2001, 2051)


def _driver() -> pd.DataFrame:
    def lin(y, a, b):  # value a in 2019, b in 2050, linear
        return a + (b - a) * (y - 2019) / 31

    rows = []
    for gcm, hdd2050, cdd2050 in (("same", 3400.0, 15.0), ("warm", 3000.0, 30.0)):
        for y in YEARS:
            rows.append(
                {"gcm": gcm, "ssp": "ssp585", "year": y, "hdd155": lin(y, 3800, hdd2050),
                 "cdd22": lin(y, 8.6, cdd2050), "hot_days": lin(y, 2, 6)}
            )  # fmt: skip
    return pd.DataFrame(rows)


@pytest.fixture(scope="module")
def adapters(tmp_path_factory):
    from knowing_dash.adapter import SDAdapter

    d = tmp_path_factory.mktemp("tallinn")
    cfg = yaml.safe_load((CITY / "dashboard.yaml").read_text(encoding="utf-8"))
    (d / "data").mkdir()
    for f in (
        "strategy.yaml",
        "data/data_gap_register.csv",
        "data/abm_light_road_co2.csv",
        "data/iesopt_weather_electricity.csv",
    ):
        # relative to the config
        shutil.copy(CITY / f, d / f)
    _driver().to_csv(d / "driver.csv", index=False)
    plain_cfg = {k: v for k, v in cfg.items() if k != "climate"}  # the city without its climate driver
    (d / "plain.yaml").write_text(yaml.safe_dump(plain_cfg, allow_unicode=True, sort_keys=False), encoding="utf-8")
    if not any(p["quantity"] == "hot_days" for p in cfg["pathways"]):
        cfg["pathways"].append({"quantity": "hot_days", "label": {"en": "Hot days"}})
    cfg["climate"] = {
        "driver": "driver.csv",
        "series": ["final_energy", "hot_days"],
        "indicator_member": "same/ssp585",
        "hdd": {
            "column": "hdd155",
            "anchor": {2019: 3800},
            "reference": {2019: 3800, 2050: 3400},
            "services_share": 0.5,
        },
        "cdd": {"column": "cdd22", "anchor": {2019: 8.6}, "reference": {2019: 8.6, 2050: 15.0}},
        "indicators": {"hot_days": "hot_days"},
    }
    (d / "dashboard.yaml").write_text(yaml.safe_dump(cfg, allow_unicode=True, sort_keys=False), encoding="utf-8")
    with_climate = SDAdapter(d / "dashboard.yaml", str(SD), workers=1)
    plain = SDAdapter(d / "plain.yaml", str(SD), workers=1)
    yield with_climate, plain
    with_climate.close()
    plain.close()


def test_reference_choice_leaves_the_run_unchanged(adapters):
    a, plain = adapters
    run = a.run(a.defaults(), {"climate": "reference"})
    base = plain.run(plain.defaults(), {})
    pd.testing.assert_frame_equal(run[base.columns], base)
    assert run.loc[2050, "hot_days"] == pytest.approx(6.0)  # indicators of the indicator member


def test_member_on_the_reference_paths_reproduces_the_run(adapters):
    a, _ = adapters
    ref = a.run(a.defaults(), {"climate": "reference"})
    same = a.run(a.defaults(), {"climate": "same/ssp585"})
    for q in ("final_energy", "emissions_total", "cooling_electricity_gwh"):
        assert np.allclose(same[q], ref[q], rtol=1e-9, equal_nan=True), q


def test_warmer_member_lowers_heat_demand(adapters):
    a, _ = adapters
    ref = a.run(a.defaults(), {"climate": "reference"})
    warm = a.run(a.defaults(), {"climate": "warm/ssp585"})
    assert warm.loc[2050, "final_energy"] < ref.loc[2050, "final_energy"]
    assert warm.loc[2050, "cooling_electricity_gwh"] > ref.loc[2050, "cooling_electricity_gwh"]
    assert warm.loc[2019, "final_energy"] == pytest.approx(ref.loc[2019, "final_energy"], rel=1e-9)


def test_band_runs_over_every_member(adapters):
    a, _ = adapters
    band = a.run_climate_band(a.defaults(), {})
    assert set(band.member) == {"same/ssp585", "warm/ssp585"}
    assert set(band.quantity) == {"final_energy", "hot_days"}


def test_flood_risk_follows_the_emission_path():
    """climate.flood_risk maps the member's emission path to the future climate of a risk-table flooding submodel."""
    import dataclasses
    import sys

    sys.path.insert(0, str(SD))
    import city_config as cc

    from knowing_dash import climate
    from knowing_dash.schema import ClimateDef

    city = dataclasses.replace(cc.GRANOLLERS, flooding=cc.GRANOLLERS_FLOODING)
    spec = ClimateDef(flood_risk={"ssp126": "b", "ssp370": {"b": 0.31, "a": 0.69}, "ssp585": "a"})
    assert climate.apply_member(city, pd.DataFrame(), "reference", spec) is city
    out = climate.apply_member(city, pd.DataFrame(), "gfdl-esm4/ssp370", spec)
    assert out.flooding.risk_climate_future == {"b": 0.31, "a": 0.69}
    assert climate.apply_member(city, pd.DataFrame(), "gfdl-esm4/ssp126", spec).flooding.risk_climate_future == "b"
    with pytest.raises(ValueError):
        climate.apply_member(city, pd.DataFrame(), "gfdl-esm4/ssp245", spec)
    off = climate.apply_member(city, pd.DataFrame(), "gfdl-esm4/ssp126", ClimateDef())
    assert off.flooding.risk_climate_future == "a"
