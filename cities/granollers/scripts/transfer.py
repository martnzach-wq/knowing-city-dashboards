"""Transferred mode-choice response of Granollers (no ABM light runs): single-measure effects of the donors Tallinn,
Naples and South Westphalia (ABM light, 2040) as similarity-weighted semi-elasticities at Granollers' measure
intensities (regsim D55, D56, D69), logit scale and adjustment as the donors' weighted means, lever factors fitted to
the central effects and to both ends of the measure-specific transfer band. Writes data/transfer.json (central
calibration, copied into the SD model configuration) and data/response_band.json (band ends for the dashboard).
Usage (repository root): KNOWING_SD_MODEL=<path> python cities/granollers/scripts/transfer.py"""

import json
import os
from pathlib import Path

import numpy as np
from regsim.causal import sd_knowing as sk

from knowing_dash.response import fit_factors

ROOT = Path(__file__).resolve().parents[1]
SD = Path(os.environ.get("KNOWING_SD_MODEL", ROOT.parents[2] / "knowing-integrated-sd-model"))
DONORS = {"TALLINN": "abm_light_tallinn.csv", "NAPLES": "abm_light_naples.csv", "SOUTH_WESTPHALIA": "abm_light_swf.csv"}
YEAR = 2040

if __name__ == "__main__":
    model = sk.load(str(SD))
    abm = SD / "abm_base_year"
    donors = {d: sk.abm_light_targets(abm / f)[1].xs(YEAR, level=1) for d, f in DONORS.items()}
    t = sk.transfer_effects_weighted(
        model, "GRANOLLERS", donors, YEAR, band=sk.TRANSFER_BAND_BY_MEASURE, lever_features=sk.LEVER_FEATURES
    )
    w = t["weights"]
    mob = model.city("GRANOLLERS").mobility
    mob.logit_scale = float(sum(w[d] * model.city(d).mobility.logit_scale for d in w.index))
    mob.logit_adjustment = float(sum(w[d] * model.city(d).mobility.logit_adjustment for d in w.index))
    cal = {
        e: fit_factors(model, "GRANOLLERS", t[k])
        for e, k in (("central", "effects"), ("weak", "weak"), ("strong", "strong"))
    }
    out = {
        "year": YEAR,
        "rule": "similarity-weighted transfer from Tallinn, Naples and South Westphalia; measure-specific band (D69)",
        "weights": w.to_dict(),
        "weights_by_lever": t["weights_by_lever"].to_dict(orient="index"),
        "logit_scale": mob.logit_scale,
        "logit_adjustment": mob.logit_adjustment,
        "effects": t["effects"].to_dict(),
        "weak": t["weak"].to_dict(),
        "strong": t["strong"].to_dict(),
        "single": t["single"].to_dict(),
        "cal_central": cal["central"],
        "cal_weak": cal["weak"],
        "cal_strong": cal["strong"],
    }
    (ROOT / "data" / "transfer.json").write_text(json.dumps(out, indent=1, default=float))
    band = {k: out[k] for k in ("year", "rule", "effects", "weak", "strong", "single", "cal_weak", "cal_strong")}
    (ROOT / "data" / "response_band.json").write_text(json.dumps(band, indent=1, default=float))
    print("weights", {k: round(v, 3) for k, v in w.items()})
    print(f"logit scale {mob.logit_scale:.4f} adjustment {mob.logit_adjustment:.4f}")
    for k in ("effects", "weak", "strong"):
        print(k, {m: round(v, 2) for m, v in out[k].items() if np.isfinite(v)})
    for k in ("cal_central", "cal_weak", "cal_strong"):
        print(k, {m: round(v, 3) for m, v in out[k].items()})
