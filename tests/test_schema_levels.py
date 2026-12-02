"""Configuration schema and lever captions (no SD model needed)."""

import pytest
from pydantic import ValidationError

from knowing_dash.levels import level_text
from knowing_dash.schema import CityDashboard, LeverDef


def _lever(**kw):
    return LeverDef(key="x", sector="s", label={"en": "X"}, level={"en": "level", "de": "Niveau"}, **kw)


def test_level_formats():
    assert level_text(_lever(), 1.5, "en") == "1.50 × (level)"
    assert level_text(_lever(), 1.5, "de") == "1.50 × (Niveau)"
    lin = _lever(level_format={"kind": "linear", "offset": 40, "slope": 760, "unit": {"en": "MWp 2030"}})
    assert level_text(lin, 2.0, "en") == "1,560 MWp 2030"
    assert level_text(lin, 2.0, "de") == "1.560 MWp 2030"
    tempo = _lever(level_format={"kind": "tempo", "base": 2024, "stated": 2040})
    assert level_text(tempo, 1.45, "en") == "target year 2035"
    assert level_text(tempo, 0.0, "en") == "–"
    acc = _lever(level_format={"kind": "accelerate", "base": 2025, "span": 15})
    assert level_text(acc, 1.5, "en") == "level; path 1.50× faster (2040 state in 2035)"
    assert level_text(acc, 0.8, "en") == "0.80 × (level)"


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
