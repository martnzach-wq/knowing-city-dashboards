"""Response band of South Westphalia: envelope of the own ABM light effects (central) and the effects transferred from
Tallinn and Naples (knowing_dash.response, decisions K19, K27); band-end
factors relative to the central calibration. Writes cities/south_westphalia/data/response_band.json.
Usage (repository root): KNOWING_SD_MODEL=<path> python cities/south_westphalia/scripts/response_band.py"""

import os
from pathlib import Path

from regsim.causal import sd_knowing

from knowing_dash.response import build

ROOT = Path(__file__).resolve().parents[1]
SD = Path(os.environ.get("KNOWING_SD_MODEL", ROOT.parents[2] / "knowing-integrated-sd-model"))

if __name__ == "__main__":
    model = sd_knowing.load(str(SD))
    abm = SD / "abm_base_year"
    r = build(
        model,
        "SOUTH_WESTPHALIA",
        abm / "abm_light_swf.csv",
        {"TALLINN": abm / "abm_light_tallinn.csv", "NAPLES": abm / "abm_light_naples.csv"},
        ROOT / "data" / "response_band.json",
        relative=True,  # the central factors come from a joint fit of pathway and effects (decision K27)
    )
    for k in ("effects", "weak", "strong"):
        print(k, {m: round(v, 2) for m, v in r[k].items()})
    for k in ("cal_weak", "cal_strong"):
        print(k, {m: round(v, 3) for m, v in r[k].items()})
