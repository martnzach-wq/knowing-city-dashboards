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

Recomputed with the SD model 1.0.0-rc1 (adjustment rate 0.5, K42).

| | Pathway (all m = 1) | Closest to the pathway | Least effort |
|---|---|---|---|
| CO2 per capita 2030 / 2035 / 2040 / 2050 against 2019 | −40.7 / −58.5 / −75.0 / −94.7 % | −44.7 / −64.1 / −76.2 / −96.1 % | −44.7 / −63.7 / −76.2 / −96.2 % |
| hard targets met | 0 of 4 | 4 of 4 | 4 of 4 |
| transport CO2 2030 | 249 kt | 242 kt | 224 kt |
| walking, cycling and PT 2035 (target 70 %) | 67.9 % | 68.4 % | 71.7 % |
| final energy 2050 | 6.89 TWh | 6.82 TWh | 8.61 TWh |

**Closest to the pathway** (min sum (m − 1)²) moves few levers: district heat reaches its IESopt 2050 state in 2036
instead of 2040 (m = 1.25), the zero-emission car share rises to about 88 % in 2050 (m = 1.10), the area toll is 7 %
higher, freight, refurbishment and the other local supply 1–2 % higher; everything else stays within 1 % of the
pathway. The binding years are 2030 and 2040; 2035 and 2050 keep a margin of 2.9 and 0.5 pp.

**Least effort** (min sum m / hi) counts every lever alike, whatever its cost, because unit costs are not available
for Tallinn yet. It reaches the CO2 targets with district heat by 2037 (m = 1.20), a fully electric car fleet by 2050, the
area toll doubled, the other local supply faster (m = 1.47), the heating switch and industry electrification at
their pathway level, and drops refurbishment, efficiency, PV, the pull measures for PT and cycling, and the
adaptation levers. Final energy then stays 25 % higher in 2050; the solution shows which levers carry the CO2
targets, not a recommended strategy.

The district-heat transition decides the 2030 and 2040 targets: both solutions bring it forward to 2036–2037.

## Open points

- Unit costs of the levers for a cost-weighted effort (as Vienna `lever_costs`).
- The residual of 2050 by sector and its compensation (register TG2) and the SECAP alignment (TG1, TG3); the
  questions to the city are in `data_requests.md`.
