"""Built-in lever mechanisms: a lever as a multiple m of its pathway level in the SD model configuration.

A lever's `apply` entry names its mechanism (one key):

    mobility:     <lever>               PI of one mobility lever x m (MobilityConfig.lever_pi): capacity, parking,
                                        area_toll, road_pricing, cycling, pt_traveltime, distance, car_passenger,
                                        ev, ev_tempo (tempo of the EV fleet path), street_green
    energy_split: {groups, part}        volume or carrier-mix part of the gap between reference and CETS rows of
                                        sector groups x m (EnergyDemandConfig.lever_split); part: volume | mix |
                                        mix_tempo (the CETS carrier mix of year 2019 + (t - 2019) x m: an earlier
                                        switch that never overshoots the CETS mix)
    energy_group: <group> | [groups]    whole energy lever of sector groups x m (policy_energy), e.g. freight
    supply:       {group, part, stated} supply group (policy_supply) as size and tempo: the share of the way to the
                                        IESopt 2050 state reaches `size` in 2019 + (stated - 2019) / tempo
    microclimate: trees | unsealing     microclimate lever x m (policy_plant_trees / policy_unseal, decoupled from
                                        traffic calming, D60)
    landuse:      afforestation | backlanes | mixed_forest
                                        land-use measure x m (LandUseConfig.policy_<measure>, share of the CLUMondo
                                        measure)
    flooding:     depaving | permeable_grey | tank_m3_per_ha | roof_mm | drainage_maintenance
                                        flooding measure: its value without the measure + m x (pathway path - that
                                        value) (FloodingConfig.<measure>); or {uptake: <measure>}: uptake of a
                                        measure with a storage volume of the domain model = pathway path x m
                                        (FloodingConfig.measure_uptake)

With every multiple at 1 each mechanism reproduces the pathway of the scenario PI. A city hook `configure` replaces
this module.
"""

from __future__ import annotations

import copy
import dataclasses

YEARS = range(2019, 2051)


def _scaled_path(path: dict | None, m: float) -> dict:
    """A policy-intensity path x m (empty path: constant 1)."""
    if not path:
        return {2019: m, 2050: m}
    return {y: v * m for y, v in path.items()}


def supply_path(size: float = 1.0, tempo: float = 1.0, stated: int = 2050) -> dict:
    """Supply lever of one group (energy_supply.py: value = v2019 + lever x (linear 2019-2050 path - v2019)): the
    share of the way to the 2050 state rises linearly to `size` by 2019 + (stated - 2019) / tempo and is held; lever =
    share x 31 / (t - 2019). size = tempo = 1 with stated 2050 gives lever 1 in every year (the IESopt path)."""
    t_end = 2019 + (stated - 2019) / tempo if tempo > 0 else float("inf")
    out = {}
    for y in YEARS:
        if y == 2019:
            continue
        share = size * min(1.0, (y - 2019) / (t_end - 2019))
        out[y] = share * 31 / (y - 2019)
    out[2019] = out[2020]
    return dict(sorted(out.items()))


def _flood_path(flooding, measure: str, m: float) -> dict:
    """A flooding measure path x m around its value without the measure (the event parameters of the city)."""
    path = getattr(flooding, measure) or {}
    if not path:
        return {}
    ev = flooding.event
    if ev is None:
        import flooding as fl_mod  # module of the SD model checkout

        ev = fl_mod.EventParameters()
    neutral = {"tank_m3_per_ha": ev.tank_m3 / ev.area_m2 * 1e4}.get(measure, getattr(ev, measure, 0.0))
    return {y: neutral + m * (v - neutral) for y, v in path.items()}


def configure(adapter, multipliers: dict, options: dict):
    """City configuration of one run from the built-in mechanisms of the levers."""
    city = adapter.base
    missing = [lv.key for lv in adapter.cfg.levers if not lv.apply]
    if missing:
        raise ValueError(f"levers without a built-in mechanism and no hook `configure`: {missing}")
    mob = copy.copy(city.mobility)
    mob.lever_pi = dict(getattr(city.mobility, "lever_pi", {}) or {})
    ed = copy.copy(city.energy_demand)
    ed.lever_split = {g: dict(v) for g, v in (getattr(city.energy_demand, "lever_split", {}) or {}).items()}
    ed.policy_energy = dict(city.energy_demand.policy_energy or {})
    es = copy.copy(city.energy_supply)
    es.policy_supply = dict(city.energy_supply.policy_supply or {})
    mc = copy.copy(city.microclimate) if city.microclimate is not None else None
    lu = copy.copy(city.land_use) if getattr(city, "land_use", None) is not None else None
    fl = copy.copy(city.flooding) if getattr(city, "flooding", None) is not None else None
    supply: dict[str, dict] = {}
    for lv in adapter.cfg.levers:
        m = float(multipliers.get(lv.key, 1.0))
        ((kind, spec),) = lv.apply.items()
        if kind == "mobility":
            mob.lever_pi[spec] = m
        elif kind == "energy_split":
            for g in spec["groups"]:
                ed.lever_split.setdefault(g, {})[spec["part"]] = m
        elif kind == "energy_group":
            for g in [spec] if isinstance(spec, str) else spec:
                ed.policy_energy[g] = _scaled_path((city.energy_demand.policy_energy or {}).get(g), m)
        elif kind == "supply":
            s = supply.setdefault(spec["group"], {"size": 1.0, "tempo": 1.0, "stated": spec.get("stated", 2050)})
            s[spec["part"]] = m
        elif kind == "microclimate":
            if mc is None:
                raise ValueError(f"lever {lv.key}: the city has no microclimate submodel")
            mc.coupling = None
            field = {"trees": "policy_plant_trees", "unsealing": "policy_unseal"}[spec]
            setattr(mc, field, _scaled_path(getattr(city.microclimate, field), m))
        elif kind == "landuse":
            if lu is None:
                raise ValueError(f"lever {lv.key}: the city has no land-use submodel")
            field = f"policy_{spec}"
            setattr(lu, field, _scaled_path(getattr(city.land_use, field), m))
        elif kind == "flooding":
            if fl is None:
                raise ValueError(f"lever {lv.key}: the city has no flooding submodel")
            if isinstance(spec, dict):
                path = city.flooding.measure_uptake.get(spec["uptake"]) or {2019: 0.0}
                fl.measure_uptake = {**fl.measure_uptake, spec["uptake"]: _scaled_path(path, m)}
            else:
                setattr(fl, spec, _flood_path(city.flooding, spec, m))
        else:
            raise ValueError(f"lever {lv.key}: unknown mechanism {kind!r}")
    for g, s in supply.items():
        es.policy_supply[g] = supply_path(s["size"], s["tempo"], s["stated"])
    out = dataclasses.replace(city, mobility=mob, energy_demand=ed, energy_supply=es)
    if mc is not None:
        out = dataclasses.replace(out, microclimate=mc)
    if lu is not None:
        out = dataclasses.replace(out, land_use=lu)
    if fl is not None:
        out = dataclasses.replace(out, flooding=fl)
    if adapter.cfg.response_band_file and options.get("band") in adapter.response_bands:
        from knowing_dash.response import with_band

        out = with_band(out, adapter.root / adapter.cfg.response_band_file, options["band"])
    hook = getattr(adapter.hooks, "after_configure", None) if adapter.hooks else None
    return hook(adapter, out, multipliers, options) if hook else out
