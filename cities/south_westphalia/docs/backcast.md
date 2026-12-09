# South Westphalia: backcast of the KNOWING pathway

Lever multiples that come as close as the levers allow to the hard targets, solved with `python -m
knowing_dash.backcast cities/south_westphalia/dashboard.yaml deviation|effort` (regsim `solve_backcast`, SLSQP with
forward differences; each lever within its slider bounds). The solutions are presets of the dashboard ("Backcast:
…"). The hard targets are out of reach within the lever bounds, so each preset declares its shortfall (`shortfall:
0.041`, the largest miss as a share of 2019) and the test checks that the solution misses no target by more
(`tests/test_cities.py`). Decision K22.

## Hard targets

CO2 within the region (`emissions_territorial`, source balance without imported electricity and without the
land-use sink) against 2019, from the KSG targets against 1990 (`targets_and_discrepancies.md`): −45.0 % (2030),
−81.2 % (2040) and −97.9 % (2045, net zero as the 2050 residual of the pathway, 202 kt).

## Results

| | Pathway (all m = 1) | Closest to the pathway | Least effort | KSG target |
|---|---|---|---|---|
| CO2 within the region 2030 / 2040 / 2045 against 2019 | −36.3 / −74.6 / −91.9 % | −41.0 / −79.3 / −94.4 % | −41.0 / −79.3 / −94.4 % | −45.0 / −81.2 / −97.9 % |
| shortfall 2030 / 2040 / 2045 | 8.7 / 6.6 / 6.0 pp | 4.1 / 1.9 / 3.5 pp | 4.1 / 1.9 / 3.5 pp | |
| residual 2045 (transport, buildings, industry) | 775 kt (541, 71, 151) | 539 kt (352, 58, 130) | 539 kt (352, 58, 130) | 202 kt |
| transport CO2 2030 | 2,865 kt | 2,689 kt | 2,689 kt | |
| CO2 within the region minus the land-use sink 2045 (context, ≤ 0) | −6,438 kt | −6,673 kt | −6,504 kt | |

Both objectives reach the same emissions, which are those of every lever at its upper bound: capacity, parking,
PT travel time and distance ×2, the zero-emission car share ×1.09 (about 100 % of the fleet by 2050), refurbishment
and industrial efficiency ×1.5 and district heat twice as fast. Road pricing, cycling and car sharing have no
further effect once these levers are at their bounds, so the closest solution keeps them near 1 and the least-effort
solution drops them; PV, wind and the land-use measures do not change the source balance and drop to 0 in the
least-effort solution. The heating switch and industrial electrification stay at 1, their upper bound: a larger
multiple would extrapolate the carrier mix beyond the CETS path.

Upper bounds of freight (1.0) and the car fleet (1.09): the CETS path takes fossil freight fuel and fossil car fuel
to about zero by 2050, so a larger multiple turns these rows negative (freight ×1.1: −166 GWh; car fleet ×1.1:
−5 GWh). With the earlier bounds 1.5 and 1.1 the backcast reached −42.4 / −82.0 / −97.4 % only through negative
transport emissions after 2046.

The gap is a finding: the KSG targets need the carrier switch of buildings and industry earlier than the CETS path
of D3.5 plans it. Bringing the CETS carrier mix of households, services and industry forward by a quarter (2050 mix
in 2044) with every other lever at its bound gives −45.7 / −89.3 / −96.3 % (estimate with a local patch of the SD
model; not part of the dashboard).

## Open points

- A lever that brings the CETS carrier mix forward (mix tempo, as the supply tempo levers) instead of scaling it.
- Unit costs of the levers for a cost-weighted effort.
- The 2045 residual by sector and its compensation by the land-use sink.
