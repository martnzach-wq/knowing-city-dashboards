"""Response band of a city (weak / strong reaction of people to the mobility levers), the counterpart of Vienna's
transferred band (decisions D55, D56) for a city with its own ABM light calibration (decision K19): the central
reaction stays the city's own; the band ends are the envelope of its own single-measure effects and the effects
transferred from each other demonstrator ("what if people here responded as in the other cities"), without the
transfer band of regsim, which measures the error of a transfer, not of a city's own ABM runs. The lever factors
(lever_calibration) are fitted to each end with the logit scale and adjustment held. The result is a json the
configuration names in `response_band_file`.
"""

from __future__ import annotations

import copy
import dataclasses
import json
from pathlib import Path

import pandas as pd


def band_effects(model, city: str, own: pd.Series, donors: dict[str, pd.Series], year: int = 2040) -> dict:
    """Weak and strong single-measure effects (% change of car trips; negative) of `city`: the weakest and the
    strongest of its own effect and the single-donor transfers."""
    from regsim.causal.sd_knowing import transfer_effects

    single = pd.DataFrame({d: transfer_effects(model, city, {d: e}, year)[0] for d, e in donors.items()})
    single = single.reindex(own.index)
    both = pd.concat([own.rename("own"), single], axis=1)
    return {"effects": own, "weak": both.max(axis=1), "strong": both.min(axis=1), "single": single}


def fit_factors(model, city: str, effects: pd.Series) -> dict[str, float]:
    """Lever factors that reproduce `effects`, logit scale and adjustment held at the city's values."""
    from regsim.causal.sd_knowing import recalibrate_joint

    mob = model.city(city).mobility
    mu, kappa = mob.logit_scale, mob.logit_adjustment
    empty = pd.DataFrame({"quantity": pd.Series(dtype=str), "value": pd.Series(dtype=float)})
    res = recalibrate_joint(
        model,
        city,
        empty,
        effects,
        logit_scale_bounds=(mu * 0.9999, mu * 1.0001),
        adjustment_bounds=(kappa * 0.9999, min(kappa * 1.0001, 1.0)),
    )
    return {k[4:]: float(v) for k, v in zip(res.parameter, res.value, strict=True) if k.startswith("cal:")}


def relative_factors(
    model, city: str, own: pd.Series, end: pd.Series, bounds: tuple[float, float] = (0.01, 100.0)
) -> dict[str, float]:
    """Lever factors of a band end relative to the city's central calibration: each factor x (end effect / own
    effect), within `bounds`. For a city whose central factors come from a joint fit of pathway and effects, where
    a fit to the effects alone would put a band end on the wrong side of the central reaction."""
    from regsim.causal.sd_knowing import MEASURE_LEVERS

    cal = dict(model.city(city).mobility.lever_calibration)
    out = {}
    for measure, e in end.items():
        key = MEASURE_LEVERS[measure][1]
        if key not in cal or measure not in own or own[measure] == 0:
            continue
        out[key] = float(min(max(cal[key] * e / own[measure], bounds[0]), bounds[1]))
    return out


def build(
    model,
    city: str,
    own_csv: Path,
    donor_csvs: dict[str, Path],
    out: Path,
    year: int = 2040,
    relative: bool = False,
) -> dict:
    """Band effects and the lever factors of both ends, written to `out`. `relative`: factors scaled from the central
    calibration (`relative_factors`) instead of fitted to the end effects (`fit_factors`)."""
    from regsim.causal.sd_knowing import abm_light_targets

    own = abm_light_targets(own_csv)[1].xs(year, level=1)
    donors = {d: abm_light_targets(p)[1].xs(year, level=1) for d, p in donor_csvs.items()}
    b = band_effects(model, city, own, donors, year)
    if relative:
        cal = {e: relative_factors(model, city, b["effects"], b[e]) for e in ("weak", "strong")}
    else:
        cal = {e: fit_factors(model, city, b[e]) for e in ("weak", "strong")}
    result = {
        "year": year,
        "rule": "envelope of own and single-donor effects"
        + ("; factors relative to the central calibration" if relative else ""),
        "effects": b["effects"].to_dict(),
        "weak": b["weak"].to_dict(),
        "strong": b["strong"].to_dict(),
        "single": b["single"].to_dict(),
        "cal_weak": cal["weak"],
        "cal_strong": cal["strong"],
    }
    out.write_text(json.dumps(result, indent=1, default=float))
    return result


def with_band(city, path: Path, band: str):
    """City configuration with the lever factors of one band end ("weak", "strong"); other values: unchanged."""
    if band not in ("weak", "strong"):
        return city
    cal = json.loads(Path(path).read_text())["cal_" + band]
    mob = copy.deepcopy(city.mobility)
    mob.lever_calibration = {**mob.lever_calibration, **cal}
    return dataclasses.replace(city, mobility=mob)
