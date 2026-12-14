# Naples: targets, open questions and discrepancies

The table compares the targets with the SD model (`city_config.NAPLES`) under BAU, where every lever is at its
lowest setting, and under the KNOWING pathway of D3.4, where all levers are at m = 1. The targets live in
`cities/naples/strategy.yaml` (`outcomes`); change or add them there. Both targets are hard; the backcast solves for
them (decision K30).

## Targets in the dashboard

| Target | Model quantity | Target | BAU | Pathway | Status (pathway) |
|---|---|---|---|---|---|
| PAESC 2030: CO2 −43.7 % against 2005 | `emissions_total`, change against 2019 | −30.8 % | +1.6 % | −25.0 % | missed by 5.8 pp |
| Climate neutrality 2050 (residual of the pathway) | `emissions_total` | 195 kt | 2,324 kt | 195 kt | met |

**Baseline.** The PAESC inventory is 2,913 kt CO2 in 2005 and 2,369 kt in 2019. The 2030 target (−43.7 % against
2005, PAESC Tabella 56) is therefore −30.8 % against 2019 (0.563 × 2,913 / 2,369 = 0.692). It applies to the model's
total CO2 of 2,433 kt in 2019 (register NG1).

**Climate neutrality 2050.** It is read as the residual of the model sectors under the KNOWING pathway in 2050: 195
kt, almost all of it transport fuels (register NG2).

**EU Mission.** Naples is not one of the EU climate-neutral and smart cities; the PAESC is the only city target.

## Backcast

| Solution | Levers away from 1 | 2030 | 2050 |
|---|---|---|---|
| Closest to the pathway | gas and oil plants retired earlier (tempo 1.31), fleet transformation tempo 1.17 and size 1.10, small moves of PV, wind, refurbishment and pricing (1.01-1.05) | −30.8 % | 174 kt |
| Least effort | gas and oil plants tempo 1.98, fleet size 1.15 (upper bound) and tempo 1.06, industrial switch 0.98, heating switch tempo 1.02; heating and freight switch at 1; all other levers 0 | −30.8 % | 195.05 kt (0.05 kt above the target; solver at its iteration limit) |

The gap to the PAESC 2030 target lies mainly in power supply: the gas CHP plants (628 MW) and the oil plants run until
the IESopt path retires them, and an earlier retirement closes most of the 6 pp. The flood measures have no CO2
effect and drop to 0 in the least-effort solution.

## Accounting

| Item | PAESC | Model |
|---|---|---|
| Electricity | consumption × constant national factor 0.483 t/MWh (since 2005) | local plants (gas CHP, oil) by fuel, plus the balance with the grid at the grid factor |
| 2019 | 2,369 kt | 2,433 kt: local plants 1,285 kt, electricity balance −193 kt (export), transport 918 kt, buildings 379 kt, industry 43 kt |
| Electricity consumption 2019 × 0.483 + direct fuels | | 2.55 TWh × 0.483 = 1,232 kt + 1,341 kt = 2,572 kt |

The two balances differ by 3 % in 2019. They diverge over time, since the PAESC keeps the constant factor while the
model follows the local plants and the grid.

## Population and system boundary

| Source | 2019 | 2050 |
|---|---|---|
| MAED-City (D3.4a Tables A-15, A-16) | 954,318 | 862,454 |
| ABM light core area (151 zones) | 1,065,939 | 999,851 |
| Municipality (LAU 2021 / PAESC / D3.4 text) | 940,940 / 911,697 / 914,758 | |

The energy model follows MAED-City: final energy 2019 is 9,228 GWh, against 9.59 MWh per head × 0.954 million =
9,152 GWh in D3.4a. The mobility model keeps the ABM light area, on which its trip rates and levers are calibrated.
Per-capita values use the MAED-City population (register NG3).

## Flooding

The flooding submodel (SD model `docs/flooding.md`) runs the pluvial calibration of D2.4 on the city area and scales
the result to the SFINCS runs of D3.4 within the municipal boundary.

| Item | Finding | Register |
|---|---|---|
| SFINCS areas | 8.00 km² in the baseline within GISCO LAU IT_063049; Table A-9 of D3.4 gives 8.24 km², about 3 % more, on its own boundary. | |
| Scenario events | Each SFINCS scenario uses one WRF peak event; SSP2-4.5 floods less than the baseline because its event rains more over Campania than over Naples. The scenarios are not used as a climate trend. | NG5 |
| SD flooding of D3.4 | Peak depths below 3 cm and no significant effect of the sponge city. On the city area the event model lowers the peak by at most 7 % with every grey surface depaved, against −18 % flood volume of the sponge city in SFINCS. The measures therefore act as SFINCS storage volumes. | NG5 |
| Design event | The example event of the published model (88 mm in 72 h); the rain series of the SFINCS events and of the three calibration events of D2.4 are not published. | NG5 |
| Damages | Table A-9 gives damages (241 million EUR in the baseline); the dashboard shows areas and volume only. | |

## Urban heat and climate

The microclimate submodel is calibrated on the PALM-4U greening run of D3.4 (SD model `docs/microclimate_naples.md`). Its unsealing follows the lever for the PAESC infiltration areas, the same SECAP measure as in SFINCS.

| Item | Finding | Register |
|---|---|---|
| PALM-4U scenarios | The archive holds two future runs; Future_scenario1 has the static driver of the reference, so only one greening run exists. Its difference to the reference (±0.01 K over the domain) is turbulent noise. | NG7 |
| Greening | 268.6 ha of paving turned into shrubs (D3.4 names 357 ha of changed cells; 87 ha lie under buildings and do not act). City average at full uptake: −0.025 K by day, −0.18 K at night, CDD −3.4 %. Locally up to −0.8 K by day and −5.5 K at night on the greened cells. | NG7 |
| Trees | The Naples runs plant no trees; the dashboard has no tree lever. | NG7 |
| Degree days | ISIMIP3b gives 296-323 CDD (base 22 °C, 2005-2020) against 326 in MAED-City, and 0.335 relative CDD change per K. A member's change since 2019 is added to the MAED-City values; the reference choice keeps MAED-City (CDD 326 → 610, HDD 544 → 540). | NG6 |
| Design rain | Scales with the member's annual maximum 3-day rain against 2019; the 15 members change it by −16 % to +25 % by 2050 (median +4 %). | NG6 |
| IESopt weather years | Markers in the climate band at 2042 (Normal Year 2050) and 2033 (Heatwave Year 2050). In the 21-year means of the 15 members the Heatwave Year lies in a cooler state than the Normal Year (hot days 2024-2050: Heatwave Year at or above the two-thirds percentile in 2 members, Normal Year below it in 3), because it comes nine years earlier in a warming climate. The climate run IESopt took the years from is not documented. | NG6 |

## Response band

The response band shows how strongly people could react to the mobility levers (`data/response_band.json`, script
`scripts/response_band.py`, decision K33). Its ends are the weakest and strongest of the ABM light single-measure
effects on car trips in 2040: Naples' own and those transferred from Tallinn and South Westphalia (area toll from
Tallinn only). The band-end factors are the central factors x (end effect / own effect), as for South Westphalia.

| Measure | Weak | Own | Strong |
|---|---|---|---|
| Traffic calming | −0.85 % | −1.15 % | −3.12 % |
| Parking management | −2.03 % | −3.32 % | −3.55 % |
| Area toll | −5.63 % | −5.63 % | −20.75 % (Tallinn) |
| Road pricing | −2.24 % | −13.33 % | −13.33 % |
| Cycling optimisation | −0.18 % | −0.75 % | −0.75 % |
| Public transport optimisation | −0.73 % | −4.26 % | −4.26 % |
| 15-minute city | −0.45 % | −0.45 % | −2.09 % |
| Car occupancy incentives | −0.11 % | −2.20 % | −2.20 % |

Naples' own effects are already the strongest for five measures, so the band reaches mostly towards weaker
reactions. At the pathway (every m = 1) the car trip share in 2040 is 26.9 / 22.4 / 16.1 % (weak / central /
strong), and CO2 in 2050 209.4 / 194.9 / 180.5 kt. The cycling factor is 3.96 at the central and the strong end
(joint refit with the adjustment rate 0.5; before at its bound of 100, NG4). The reference is unchanged.

## Other discrepancies

| Item | Finding | Register |
|---|---|---|
| Pathway and PAESC 2030 | The KNOWING pathway reduces total CO2 by 25.0 % by 2030 against 2019, 5.8 pp short of the PAESC target. The PAESC inventory already fell by 9.2 % from 2019 to 2022 (2,151 kt). | NG1 |
| Cycling lever | Its calibration factor sits at the upper bound 100 of the joint fit on the ABM light export. | NG4 |
