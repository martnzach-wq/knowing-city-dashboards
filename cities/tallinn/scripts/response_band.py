"""Response band of Tallinn: own ABM light effects (central) times the transfer band, widened to the effects
transferred from Naples and South Westphalia (knowing_dash.response). Writes cities/tallinn/data/response_band.json.
Usage (repository root): KNOWING_SD_MODEL=<path> python cities/tallinn/scripts/response_band.py"""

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
        "TALLINN",
        abm / "abm_light_tallinn.csv",
        {"NAPLES": abm / "abm_light_naples.csv", "SOUTH_WESTPHALIA": abm / "abm_light_swf.csv"},
        ROOT / "data" / "response_band.json",
    )
    for k in ("effects", "weak", "strong"):
        print(k, {m: round(v, 2) for m, v in r[k].items()})
    for k in ("cal_weak", "cal_strong"):
        print(k, {m: round(v, 3) for m, v in r[k].items()})
