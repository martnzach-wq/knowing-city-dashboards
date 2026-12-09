# South Westphalia: backcast of the KNOWING pathway

Lever multiples that come as close as the levers allow to the hard targets, solved with `python -m
knowing_dash.backcast cities/south_westphalia/dashboard.yaml deviation|effort` (regsim `solve_backcast`, SLSQP with
forward differences; each lever within its slider bounds). The solutions are presets of the dashboard ("Backcast:
…"). The 2045 target is out of reach within the lever bounds, so each preset declares its shortfall (`shortfall:
0.016`, the largest miss as a share of 2019) and the test checks that the solution misses no target by more
(`tests/test_cities.py`). Decisions K22 and K23.

## Hard targets

CO2 within the region (`emissions_territorial`, source balance without imported electricity and without the
land-use sink) against 2019, from the KSG targets against 1990 (`targets_and_discrepancies.md`): −45.0 % (2030),
−81.2 % (2040) and −97.9 % (2045, net zero as the 2050 residual of the pathway, 202 kt).

## Results

| | Pathway (all m = 1) | Closest to the pathway | Least effort | KSG target |
|---|---|---|---|---|
| CO2 within the region 2030 / 2040 / 2045 against 2019 | −36.3 / −74.6 / −91.9 % | −45.2 / −89.3 / −96.3 % | −45.0 / −89.3 / −96.3 % | −45.0 / −81.2 / −97.9 % |
| margin 2030 / 2040 / 2045 | −8.7 / −6.6 / −6.0 pp | +0.2 / +8.1 / −1.6 pp | 0.0 / +8.1 / −1.6 pp | |
| residual 2045 (transport, buildings, industry) | 775 kt (541, 71, 151) | 352 kt (352, 0, 0) | 352 kt (352, 0, 0) | 202 kt |
| transport CO2 2030 | 2,865 kt | 2,689 kt | 2,689 kt | |
| CO2 within the region minus the land-use sink 2045 (context, ≤ 0) | −6,438 kt | −6,858 kt | −6,692 kt | |

**The fuel switch of buildings and industry carries the targets.** Both solutions bring the CETS carrier mix
forward: households and services reach their 2050 mix around 2045 (heating switch tempo 1.19–1.21), industry around
2036–2040 (tempo 1.46–1.76); district heat reaches its IESopt 2050 state around 2045 (tempo 1.19–1.20). The tempo
levers take the CETS shares of a later year and never go beyond the CETS mix (SD model
`lever_split[group]["mix_tempo"]`).

**Transport decides the 2030 target and the 2045 gap.** Capacity, parking, PT travel time, distance and cycling are
at their upper bound (×2) and the zero-emission car share at 1.09 (about 100 % of the fleet by 2050) in both
solutions. In 2045 buildings and industry are at zero and the residual of 352 kt is transport; with every lever at
its upper bound it is the same, so −96.3 % is the reachable minimum and the 2045 target is missed by 1.6 pp
(150 kt). The 2040 target keeps a margin of 8 pp.

**Closest to the pathway** (min sum (m − 1)²) keeps refurbishment at the pathway level, industrial efficiency
slightly higher (1.1), road pricing and car sharing higher (1.67, 1.57). **Least effort** (min sum m / hi) counts
every lever alike, whatever its cost, and drops refurbishment, industrial efficiency, road pricing, car sharing, PV,
wind and the land-use measures, none of which changes the source balance once the fuel switch comes earlier; the
solution shows which levers carry the targets, not a recommended strategy.

Upper bounds of freight (1.0) and the car fleet (1.09): the CETS path takes fossil freight fuel and fossil car fuel
to about zero by 2050, so a larger multiple turns these rows negative. No row of either solution is negative.

v1 → v2 (K23): the tempo levers of the heating switch and industrial electrification close the 2030 and 2040 gaps
(before: 4.1 and 1.9 pp) and narrow the 2045 gap from 3.5 to 1.6 pp.

## Open points

- The 2045 transport residual (freight and other transport fuels, the remaining fossil car fuel) and its
  compensation by the land-use sink.
- Unit costs of the levers for a cost-weighted effort.
