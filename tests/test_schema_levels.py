"""Configuration schema and lever captions (no SD model needed)."""

import pytest
from pydantic import ValidationError

from knowing_dash.levels import level_text
from knowing_dash.schema import CityDashboard, LeverDef


def _lever(**kw):
    return LeverDef(key="x", sector="s", label={"en": "X"}, level={"en": "level", "de": "Niveau"}, **kw)


def test_level_formats():
    assert level_text(_lever(), 1.0, "en") == "level"
    assert level_text(_lever(), 0.71, "en") == "71 % of the strategy level (strategy: level)"
    assert level_text(_lever(), 0.71, "de") == "71 % des Strategie-Niveaus (strategy: Niveau)".replace(
        "strategy", "Strategie"
    )
    assert level_text(_lever(), 0.0, "en") == "reference, without the measure"
    path = _lever(effect="exogenous path")
    assert level_text(path, 0.5, "en") == "50 % of the way from the reference to the strategy path (strategy: level)"
    tpl = _lever(level_format={"template": {"en": "+{10} / {20} %, share {0.4:80} %"}})
    assert level_text(tpl, 1.0, "en") == "+10 / 20 %, share 80 %"
    assert level_text(tpl, 0.71, "en") == "+7.1 / 14 %, share 57 %"
    assert level_text(tpl, 0.0, "de") == "+0 / 0 %, share 0,4 %"
    lin = _lever(level_format={"kind": "linear", "offset": 40, "slope": 760, "unit": {"en": "MWp 2030"}})
    assert level_text(lin, 2.0, "en") == "1,560 MWp 2030"
    assert level_text(lin, 2.0, "de") == "1.560 MWp 2030"
    tempo = _lever(level_format={"kind": "tempo", "base": 2024, "stated": 2040})
    assert level_text(tempo, 1.45, "en") == "target year 2035"
    assert level_text(tempo, 0.0, "en") == "no further change (reference)"
    assert level_text(tempo, 0.1, "en") == "target year after 2100"
    acc = _lever(level_format={"kind": "accelerate", "base": 2025, "span": 15})
    assert level_text(acc, 1.5, "en") == "level; path 1.50 times as fast (2040 state in 2035)"
    assert level_text(acc, 1.5, "de") == "Niveau; Pfad 1,50-mal so schnell (Stand 2040 schon 2035)"
    assert level_text(acc, 0.8, "en") == "80 % of the strategy level (strategy: level)"


def test_schema_round_trip_and_strictness(tmp_path):
    cfg = CityDashboard.model_validate(
        {
            "city": "tallinn",
            "title": {"en": "T"},
            "levers": [{"key": "a", "sector": "m", "label": {"en": "A"}}],
            "facets": [{"key": "theme", "label": {"en": "Theme"}, "values": [["e", {"en": "E"}]], "open": ["e"]}],
            "tags": {"q": {"theme": ["e", "f"]}},
        }
    )
    cfg.dump(tmp_path / "c.yaml")
    assert CityDashboard.load(tmp_path / "c.yaml") == cfg
    with pytest.raises(ValidationError):
        CityDashboard.model_validate({"city": "x", "title": {"en": "T"}, "unknown_field": 1})
    with pytest.raises(ValidationError):
        CityDashboard.model_validate({"schema_version": 2, "city": "x", "title": {"en": "T"}})


def test_markers_and_range_figure(tmp_path):
    import pandas as pd

    from knowing_dash.figures import range_figure

    cfg = CityDashboard.model_validate(
        {
            "city": "x",
            "title": {"en": "T"},
            "markers": [{"year": 2032, "label": {"en": "weather year"}, "quantities": ["hot_days"]}],
            "context_figures": {
                "other": {
                    "file": "r.csv",
                    "title": {"en": "Other model"},
                    "start": "a",
                    "end": "b",
                    "start_label": {"en": "A"},
                    "end_label": {"en": "B"},
                    "panel": "city",
                    "note": "n",
                }
            },
        }
    )
    assert cfg.markers[0].year == 2032
    table = pd.DataFrame(
        {"city": ["p", "p", "q"], "item": ["x", "y", "x"], "a": [1, 2, 3], "b": [2, 1, 5], "n": [0, 0, 1]}
    )
    fig = range_figure(cfg.context_figures["other"], table, "en")
    assert len(fig.data) == 3 + 2 * 2  # a line per item, start and end markers per panel
    starts = [list(d.x) for d in fig.data if d.name == "A"]
    ends = [list(d.x) for d in fig.data if d.name == "B"]
    assert starts == [[1, 2], [3]] and ends == [[2, 1], [5]]


def test_external_series_definition():
    cfg = CityDashboard.model_validate(
        {
            "city": "x",
            "title": {"en": "T"},
            "external_series": [
                {"quantity": "emissions_road", "file": "d.csv", "column": "reference", "label": {"en": "Other model"}}
            ],
        }
    )
    assert cfg.external_series[0].dash == "dot" and cfg.external_series[0].column == "reference"


def test_logo_from_the_package_assets_and_switched_off(tmp_path, monkeypatch):
    from knowing_dash.adapter import _logo
    from knowing_dash.schema import LogoDef

    d = LogoDef(file="ait_logo.svg", alt={"en": "AIT"}, height=32)
    logo = _logo(d, tmp_path)  # not next to the configuration: taken from knowing_dash/assets
    assert logo.src.startswith("data:image/svg+xml;base64,") and logo.height == 32
    assert _logo(None, tmp_path) is None
    monkeypatch.setenv("DASH_LOGO", "off")
    assert _logo(d, tmp_path) is None
