# South Westphalia: backcast of the KNOWING pathway

Lever multiples that meet the hard targets, solved with `python -m knowing_dash.backcast
cities/south_westphalia/dashboard.yaml deviation|effort` (regsim `solve_backcast`, SLSQP with forward differences;
each lever within its slider bounds). The solutions are presets of the dashboard ("Backcast: …"); the test checks
that they meet every hard target (`tests/test_cities.py`). Decisions K22, K23 and K26.

## Hard targets

CO2 within the region (`emissions_territorial`, source balance without imported electricity and without the
land-use sink) against 2019, from the KSG targets against 1990 (`targets_and_discrepancies.md`): −45.0 % (2030),
−81.2 % (2040) and −97.9 % (2045, net zero as the 2050 residual of the pathway).

## Results (v3)

| | Pathway (all m = 1) | Closest to the pathway | Least effort | KSG target |
|---|---|---|---|---|
| CO2 within the region 2030 / 2040 / 2045 against 2019 | −35.8 / −74.7 / −92.0 % | −45.0 / −89.2 / −98.2 % | −45.0 / −93.3 / −97.9 % | −45.0 / −81.2 / −97.9 % |
| margin 2030 / 2040 / 2045 | −9.2 / −6.5 / −5.9 pp | 0.0 / +8.0 / +0.3 pp | 0.0 / +12.1 / 0.0 pp | |
| residual 2045 (of which transport, buildings, industry) | 769 kt (517, 71, 151) | 171 kt (128, 8, 5) | 201 kt (132, 0, 0) | |
| transport CO2 2030 | 2,823 kt | 2,309 kt | 2,001 kt | |
| CO2 within the region minus the land-use sink 2045 (context, ≤ 0) | −6,443 kt | −7,041 kt | −6,842 kt | |

**An earlier fleet switch closes the 2045 gap.** The tempo of the fleet transformation (`ev_tempo`) takes the
zero-emission car share of the pathway of a later year and holds it at the 2050 share (91 %, at the upper bound
1.09 of the fleet lever about 99 %), so the fleet never goes beyond the pathway. Closest to the pathway, the
fleet reaches its 2050 share around 2043 (tempo 1.27); least effort, around 2039 (tempo 1.54). The 2045 transport
residual falls from 352 kt (v2) to about 130 kt, mostly freight and other transport fuels.

**The fuel switch of buildings and industry carries the rest.** Households and services and industry reach their
2050 CETS carrier mix between 2043 and 2046 (heating switch tempo 1.17–1.19, industrial electrification 1.19–1.31). The tempo
levers take the CETS shares of a later year and never go beyond the CETS mix (SD model
`lever_split[group]["mix_tempo"]`).

**Closest to the pathway** (min sum (m − 1)²) leaves every other lever at or near its pathway level (parking,
distance, refurbishment, industrial efficiency 1.00–1.05). **Least effort** (min sum m / hi) counts every lever
alike, whatever its cost, and drops every lever that does not change the source balance once the fleet and the
fuel switch come earlier: the mobility levers, refurbishment, industrial efficiency, PV, wind, most of the district
heat switch (tempo 0.38) and the land-use measures. It shows which levers carry the targets, not a recommended
strategy; its solver converged with every target met. The solver closest to the pathway stopped at the iteration
limit with every target met.

Upper bounds of freight (1.0) and the car fleet (1.09): the CETS path takes fossil freight fuel and fossil car fuel
to about zero by 2050, so a larger multiple turns these rows negative. No row of either solution is negative.

v2 → v3 (K26): the fleet tempo lever and the refitted road pricing (SD model PR #18) close the 2045 gap of 1.6 pp;
the presets declare no shortfall.

Recomputed with the SD model 1.0.0-rc1 (adjustment rate 0.5, K42): the least-effort fleet tempo falls from 1.56 to
1.45 and the industrial electrification tempo rises from 1.22 to 1.38; the solver now converges.

Recomputed with the SD model after 1.0.0-rc1 (trips of the population change, gradual fossil phase-out; K43): the
least-effort fleet tempo rises to 1.54, the industrial electrification tempo falls to 1.31 and the district heat
tempo rises from 0.09 to 0.38; at the pathway, transport CO2 2030 is 35 kt lower with the smaller population.

## Open points

- Freight and other transport fuels as the remaining 2045 residual, and its compensation by the land-use sink.
- Unit costs of the levers for a cost-weighted effort.
