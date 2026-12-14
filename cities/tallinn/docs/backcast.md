# Tallinn: backcast of the KNOWING pathway

Lever multiples that meet every hard target, solved with `python -m knowing_dash.backcast
cities/tallinn/dashboard.yaml deviation|effort` (regsim `solve_backcast`, SLSQP with forward differences; each lever
within its slider bounds). The solutions are presets of the dashboard ("Backcast: …") and are tested to still meet
the hard targets (`tests/test_cities.py`). Decision K18.

## Hard targets

CO2 per capita within the city as change against 2019, the KPIs of the KNOWING pathway (D3.3 Table 6): −44.7 %
(2030), −61.2 % (2035), −76.2 % (2040), −95.6 % (2050). The value of 2050 is the residual of the model sectors
under climate neutrality, about 47 kt, mostly transport (as Vienna R1). Transport (SECAP, as change against an
estimated 2019 value) and the 70 % share of walking, cycling and PT in 2035 are reported.

## Results

Recomputed with the SD model after 1.0.0-rc1 (adjustment rate 0.5, trips of the population change; K42, K43).

| | Pathway (all m = 1) | Closest to the pathway | Least effort |
|---|---|---|---|
| CO2 per capita 2030 / 2035 / 2040 / 2050 against 2019 | −39.4 / −57.4 / −74.0 / −94.4 % | −44.7 / −64.8 / −76.2 / −97.0 % | −44.7 / −64.4 / −76.2 / −97.2 % |
| hard targets met | 0 of 4 | 4 of 4 | 4 of 4 |
| transport CO2 2030 | 256 kt | 244 kt | 228 kt |
| walking, cycling and PT 2035 (target 70 %) | 67.8 % | 68.5 % | 71.6 % |
| final energy 2050 | 6.93 TWh | 6.80 TWh | 8.62 TWh |

**Closest to the pathway** (min sum (m − 1)²) moves few levers: district heat reaches its IESopt 2050 state in 2035
instead of 2040 (m = 1.31), the zero-emission car share rises to about 96 % in 2050 (m = 1.20), the area toll is 10 %
higher, freight, refurbishment, industrial efficiency and the other local supply 2–4 % higher; everything else stays within 1 % of the
pathway. The binding years are 2030 and 2040; 2035 and 2050 keep a margin of 3.6 and 1.4 pp.

**Least effort** (min sum m / hi) counts every lever alike, whatever its cost, because unit costs are not available
for Tallinn yet. It reaches the CO2 targets with district heat by 2036 (m = 1.28), a fully electric car fleet by 2050, the
area toll doubled, the other local supply faster (m = 1.48), the heating switch and industry electrification at
their pathway level, and drops refurbishment, efficiency, PV, the pull measures for PT and cycling, and the
adaptation levers. Final energy then stays 24 % higher in 2050; the solution shows which levers carry the CO2
targets, not a recommended strategy. Its solver stopped at the iteration limit with every target met.

The district-heat transition decides the 2030 and 2040 targets: both solutions bring it forward to 2035–2036.

## Open points

- Unit costs of the levers for a cost-weighted effort (as Vienna `lever_costs`).
- The residual of 2050 by sector and its compensation (register TG2) and the SECAP alignment (TG1, TG3); the
  questions to the city are in `data_requests.md`.
