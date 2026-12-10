"""Climate driver of a city from ISIMIP3b (bias-adjusted to W5E5, daily, 0.5 degree): point series for the city and
yearly indicators per climate member, as expected values over a 21-year window around each year (no weather noise).

    python -m knowing_dash.climate fetch  <city dir> --lat 59.44 --lon 24.75   ISIMIP jobs (needs netCDF4)
    python -m knowing_dash.climate build  <city dir>      indicators -> <city dir>/data/climate_driver.csv

`fetch` keeps its state in <city dir>/data/raw/isimip_jobs.json (git-ignored with the raw files) and can be rerun
until every job is collected. Indicators are set in <city dir>/climate.yaml:

    indicators:
      - {name: hdd155, kind: hdd, base: 15.5}          sum of (base - Tmean) over days with Tmean < base
      - {name: cdd22, kind: cdd, base: 22.0}           sum of (Tmean - base) over days with Tmean > base
      - {name: summer_days, kind: count_above, var: tasmax, threshold: 25.0}
      - {name: rx3day, kind: max_nday, var: pr, days: 3}   annual maximum of the 3-day precipitation sum (mm)

The fetched variables are `variables` in climate.yaml (default tas, tasmax, tasmin); temperatures are read in degC,
precipitation (pr) in mm per day.
"""

from __future__ import annotations

import io
import json
import sys
import time
import urllib.request
import zipfile
from pathlib import Path

import pandas as pd
import yaml

DATA_API = "https://data.isimip.org/api/v1/files/"
FILES_API = "https://files.isimip.org/api/v2"
GCMS = ("gfdl-esm4", "ipsl-cm6a-lr", "mpi-esm1-2-hr", "mri-esm2-0", "ukesm1-0-ll")
SSPS = ("ssp126", "ssp370", "ssp585")
VARS = ("tas", "tasmax", "tasmin")
TO_UNIT = {"pr": lambda v: v * 86400.0}  # kg m-2 s-1 -> mm per day; other variables K -> degC


def variables(city_dir: Path) -> tuple[str, ...]:
    """Variables of a city's climate driver: `variables` in climate.yaml, else VARS."""
    f = city_dir / "climate.yaml"
    spec = yaml.safe_load(f.read_text()) if f.exists() else {}
    return tuple(spec.get("variables") or VARS)


FIRST, LAST = 1991, 2060  # enough for 21-year windows around 2001-2050


def _get(url: str) -> dict:
    with urllib.request.urlopen(url, timeout=120) as r:
        return json.load(r)


def _post(url: str, payload: dict) -> dict:
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def file_paths(gcm: str, scen: str, var: str) -> list[str]:
    """ISIMIP3b global daily files of one member and variable that overlap FIRST..LAST."""
    url = (
        f"{DATA_API}?simulation_round=ISIMIP3b&product=InputData&climate_forcing={gcm}&climate_scenario={scen}"
        f"&climate_variable={var}&time_step=daily&region=global&page_size=100"
    )
    out = []
    for r in _get(url)["results"]:
        a, b = (int(x) for x in Path(r["path"]).stem.split("_")[-2:])
        if b >= FIRST and a <= LAST:
            out.append(r["path"])
    return sorted(out)


def fetch(city_dir: Path, lat: float, lon: float, poll: bool = True) -> dict:
    """Submit one select_point job per member, scenario and variable, then collect finished jobs as csv files."""
    raw = city_dir / "data" / "raw"
    raw.mkdir(parents=True, exist_ok=True)
    state_file = raw / "isimip_jobs.json"
    state = json.loads(state_file.read_text()) if state_file.exists() else {}
    for gcm in GCMS:
        for scen in ("historical", *SSPS):
            for var in variables(city_dir):
                key = f"{gcm}_{scen}_{var}"
                if key in state:
                    continue
                paths = file_paths(gcm, scen, var)
                job = _post(
                    FILES_API, {"paths": paths, "operations": [{"operation": "select_point", "point": [lat, lon]}]}
                )
                state[key] = {"id": job["id"], "status": job["status"], "n": len(paths)}
                state_file.write_text(json.dumps(state, indent=1))
    while True:
        open_jobs = [k for k, v in state.items() if v["status"] != "collected"]
        for key in open_jobs:
            job = _get(f"{FILES_API}/{state[key]['id']}")
            state[key]["status"] = job["status"]
            if job["status"] == "finished":
                with urllib.request.urlopen(job["file_url"], timeout=600) as r:
                    zf = zipfile.ZipFile(io.BytesIO(r.read()))
                frames = [_nc_point(zf.read(n), key.rsplit("_", 1)[1]) for n in zf.namelist() if n.endswith(".nc")]
                pd.concat(frames, ignore_index=True).to_csv(raw / f"{key}.csv", index=False)
                state[key]["status"] = "collected"
            elif job["status"] == "failed":
                del state[key]  # resubmitted on the next run
        state_file.write_text(json.dumps(state, indent=1))
        left = sum(v["status"] != "collected" for v in state.values())
        print(f"{len(state) - left} of {len(state)} jobs collected", flush=True)
        if not left or not poll:
            return state
        time.sleep(60)


def _nc_point(data: bytes, var: str) -> pd.DataFrame:
    """One point file of a select_point job (NetCDF4, days since a reference date) as a table time, var (K)."""
    import netCDF4  # needed only to collect ISIMIP jobs (extra "climate")

    with netCDF4.Dataset("point.nc", memory=data) as d:
        t = d.variables["time"]
        unit, since = t.units.split(" since ")
        if unit != "days" or getattr(t, "calendar", "standard") not in ("standard", "gregorian", "proleptic_gregorian"):
            raise ValueError(f"unexpected time axis: {t.units}, {getattr(t, 'calendar', None)}")
        time = pd.Timestamp(since) + pd.to_timedelta(t[:].astype(float), unit="D")
        return pd.DataFrame({"time": time, var: d.variables[var][:].ravel().astype(float)})


def load_daily(city_dir: Path) -> pd.DataFrame:
    """Daily point series (gcm, ssp, date and the city's variables), historical joined to each SSP."""
    raw = city_dir / "data" / "raw"
    vars_ = variables(city_dir)
    frames = []
    for gcm in GCMS:
        per_var = {}
        for var in vars_:
            hist = _read_point(raw / f"{gcm}_historical_{var}.csv", var)
            for ssp in SSPS:
                fut = _read_point(raw / f"{gcm}_{ssp}_{var}.csv", var)
                per_var.setdefault(ssp, []).append(pd.concat([hist, fut]))
        for ssp, parts in per_var.items():
            d = pd.concat(parts, axis=1)
            frames.append(d.assign(gcm=gcm, ssp=ssp).reset_index())
    out = pd.concat(frames, ignore_index=True)
    return out[["gcm", "ssp", "date", *vars_]]


def _read_point(path: Path, var: str) -> pd.DataFrame:
    """One collected point series (csv written by `fetch`): a time column and the variable (temperatures K -> degC,
    precipitation kg m-2 s-1 -> mm per day), by date."""
    d = pd.read_csv(path)
    tcol = next(c for c in d.columns if c.lower() in ("time", "date"))
    vcol = (
        next(c for c in d.columns if c != tcol and var in c.lower())
        if any(var in c.lower() for c in d.columns)
        else next(c for c in d.columns if c != tcol)
    )
    s = pd.Series(
        TO_UNIT.get(var, lambda v: v - 273.15)(d[vcol].to_numpy(float)),
        index=pd.DatetimeIndex(pd.to_datetime(d[tcol]).dt.normalize(), name="date"),
        name=var,
    )
    return s[~s.index.duplicated()].to_frame()


def indicator(day: pd.DataFrame, spec: dict) -> pd.Series:
    """Daily contribution of one indicator (summed per year afterwards)."""
    if spec["kind"] == "hdd":
        return (spec["base"] - day["tas"]).clip(lower=0)
    if spec["kind"] == "cdd":
        return (day["tas"] - spec["base"]).clip(lower=0)
    if spec["kind"] == "count_above":
        return (day[spec["var"]] >= spec["threshold"]).astype(float)
    raise ValueError(f"unknown indicator kind {spec['kind']!r}")


def annual_indicator(day: pd.DataFrame, spec: dict) -> pd.Series:
    """Yearly value of one indicator: the sum of the daily contributions, or for kind max_nday the annual maximum
    of the `days`-day sum of `var`."""
    if spec["kind"] == "max_nday":
        return day[spec["var"]].rolling(int(spec["days"])).sum().groupby(day.index.year).max()
    return indicator(day, spec).groupby(day.index.year).sum()


def build(city_dir: Path, years=range(2001, 2051), half_window: int = 10) -> pd.DataFrame:
    """Yearly indicators per member: mean over the years Y - half_window .. Y + half_window."""
    spec = yaml.safe_load((city_dir / "climate.yaml").read_text())
    daily = load_daily(city_dir)
    rows = []
    for (gcm, ssp), d in daily.groupby(["gcm", "ssp"]):
        d = d.set_index("date").sort_index()
        annual = pd.DataFrame({s["name"]: annual_indicator(d, s) for s in spec["indicators"]})
        annual = annual.loc[FIRST:LAST]
        for y in years:
            w = annual.loc[y - half_window : y + half_window]
            rows.append({"gcm": gcm, "ssp": ssp, "year": y, **w.mean().round(3).to_dict()})
    out = pd.DataFrame(rows)
    out.to_csv(city_dir / "data" / "climate_driver.csv", index=False)
    return out


SSP_NAMES = {
    "ssp126": "SSP1-2.6, low emissions",
    "ssp245": "SSP2-4.5, intermediate emissions",
    "ssp370": "SSP3-7.0, high emissions",
    "ssp585": "SSP5-8.5, very high emissions",
}  # IPCC AR6 WG I, Table SPM.1


def member_label(member: str) -> str:
    """Readable name of a member "gcm/ssp", e.g. "MPI-ESM1-2-HR (SSP5-8.5, very high emissions)"."""
    gcm, ssp = member.split("/")
    return f"{gcm.upper()} ({SSP_NAMES.get(ssp, ssp.upper())})"


def member_path(driver: pd.DataFrame, member: str, column: str, anchor: dict[int, float]) -> dict[int, float]:
    """Yearly path of one indicator of a member as the anchor value plus the member's change since the anchor year
    (the warming of the member on top of the level the city's energy rows were built with)."""
    gcm, ssp = member.split("/")
    s = driver[(driver.gcm == gcm) & (driver.ssp == ssp)].set_index("year")[column]
    ((y0, v0),) = anchor.items()
    return {int(y): float(v0 + s.loc[y] - s.loc[y0]) for y in s.index if y >= y0}


def apply_member(city, driver: pd.DataFrame, member: str, spec):
    """City configuration with the degree days of one climate member (`spec`: schema.ClimateDef); "reference"
    returns the city unchanged."""
    import copy
    import dataclasses

    if member == "reference":
        return city
    out = city
    if spec.hdd is not None:
        ed = copy.copy(out.energy_demand)
        ed.heating_degree_days_trajectory = member_path(driver, member, spec.hdd.column, spec.hdd.anchor)
        ed.hdd_reference = dict(spec.hdd.reference)
        ed.hdd_services_heating_share = spec.hdd.services_share
        out = dataclasses.replace(out, energy_demand=ed)
    if getattr(out, "heat_health", None) is not None:  # the heat-health submodel reads the member from its own driver
        gcm, ssp = member.split("/")
        hh = dataclasses.replace(out.heat_health, climate_gcm=gcm, climate_ssp=ssp)
        out = dataclasses.replace(out, heat_health=hh)
    if getattr(spec, "rain", None) is not None and getattr(out, "flooding", None) is not None:
        gcm, ssp = member.split("/")
        r = driver[(driver.gcm == gcm) & (driver.ssp == ssp)].set_index("year")[spec.rain.column]
        scale = {int(y): float(v / r.loc[spec.rain.anchor]) for y, v in r.items() if y >= spec.rain.anchor}
        out = dataclasses.replace(out, flooding=dataclasses.replace(out.flooding, rain_scale=scale))
    fl = getattr(out, "flooding", None)
    if getattr(spec, "flood_risk", None) and fl is not None and getattr(fl, "risk_table_csv", None) is not None:
        ssp = member.split("/")[1]
        if ssp not in spec.flood_risk:
            raise ValueError(f"climate.flood_risk has no future climate for {ssp}")
        out = dataclasses.replace(out, flooding=dataclasses.replace(fl, risk_climate_future=spec.flood_risk[ssp]))
    if spec.cdd is not None:
        mob = copy.copy(out.mobility)
        mob.cooling_degree_days_trajectory = member_path(driver, member, spec.cdd.column, spec.cdd.anchor)
        mob.cooling_degree_days_reference = dict(spec.cdd.reference)
        out = dataclasses.replace(out, mobility=mob)
    return out


def join_indicators(results: pd.DataFrame, driver: pd.DataFrame, member: str | None, columns: dict[str, str]):
    """Results with the driver indicators of one member as extra columns (quantity -> driver column)."""
    if not member:
        return results
    gcm, ssp = member.split("/")
    d = driver[(driver.gcm == gcm) & (driver.ssp == ssp)].set_index("year")
    out = results.copy()
    for quantity, col in columns.items():
        out[quantity] = d[col].reindex(out.index)
    return out


def main(argv: list[str]) -> None:
    cmd, city = argv[0], Path(argv[1])
    if cmd == "fetch":
        lat = float(argv[argv.index("--lat") + 1])
        lon = float(argv[argv.index("--lon") + 1])
        fetch(city, lat, lon, poll="--no-poll" not in argv)
    elif cmd == "build":
        d = build(city)
        print(d.groupby(["gcm", "ssp"]).size().shape[0], "members;", list(d.columns))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
