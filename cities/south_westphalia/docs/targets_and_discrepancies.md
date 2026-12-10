# South Westphalia: targets, open questions and discrepancies

The table compares the targets with the SD model (`city_config.SOUTH_WESTPHALIA`) under BAU, where every lever is at
its lowest setting, and under the KNOWING pathway of D3.5, where all levers are at m = 1. The targets live in
`cities/south_westphalia/strategy.yaml` (`outcomes`); change or add them there.

- **Hard targets** come from the German Climate Protection Act (KSG); the backcast solves for them.
- **Context targets** are the climate neutrality of D3.5 and net zero including the land-use sink.

Decisions K20 and K21 set this split; the backcast is described in `backcast.md`.

## Targets in the dashboard

| Target | Model quantity | Target | BAU | Pathway | Status (pathway) |
|---|---|---|---|---|---|
| KSG 2030: GHG −65 % against 1990 | `emissions_territorial`, change against 2019 | −45.0 % | −4.0 % | −36.3 % | missed by 8.7 pp |
| KSG 2040: −88 % against 1990 | | −81.2 % | −6.2 % | −74.6 % | missed by 6.6 pp |
| KSG 2045: net zero (residual of the pathway in 2050, 202 kt) | | −97.9 % | −11.4 % | −91.9 % | missed by 6.0 pp |
| D3.5: climate neutrality 2050, direct CO2 of the CETS (about 253 kt) | `emissions_direct` | 253 kt | 8,301 kt | 202 kt | context: met |
| net zero 2045 including the land-use sink | `emissions_territorial_net_of_sink` | ≤ 0 | +1,448 kt | −6,438 kt | context: met |

**Boundary of the hard targets.** `emissions_territorial` counts fuel combustion together with the local power and
heat plants and leaves out imported electricity. This is a source balance, as the KSG uses. In 2019 it is
9,587 kt.

**Baseline.** No 1990 inventory exists for the five districts (register SG1). The KSG percentages are therefore
scaled with the national change from 1990 to 2019, using the UBA KSG sector table (as of 2026) for GHG without
LULUCF:

| | Value |
|---|---|
| Germany 1990 | 1,253.1 Mt |
| Germany 2019 | 798.0 Mt |
| Ratio 2019 / 1990 | 0.6368 |
| KSG 2030 (−65 % against 1990), against 2019 | −45.0 % |
| KSG 2040 (−88 % against 1990), against 2019 | −81.2 % |

The CO2 change of the sectors the model covers differs by sector:

| KSG sector | CO2 2019 / 1990 |
|---|---|
| Energy industry | 0.58 |
| Industry | 0.68 |
| Buildings | 0.60 |
| Transport | 1.01 |

With a regional baseline the targets would shift. Transport-heavy regions such as South Westphalia probably reduced
less since 1990 than the national total did, so their targets against 2019 would be milder.

**Net zero 2045.** The KSG counts the LULUCF sink towards net zero. Here the sink is kept apart (decision K20). The
hard target for 2045 is therefore the residual of the model sectors under the KNOWING pathway in 2050: 202 kt, mostly
transport and industry fuels. That residual has to be reached five years earlier (register SG2).

## Discrepancies

| Item | Finding | Register |
|---|---|---|
| Pathway and KSG | The KNOWING pathway of D3.5 aims at climate neutrality in 2050 and misses every KSG target by 6–9 pp. With the fleet transformation and the carrier switch of buildings and industry brought forward (tempo levers) the backcast meets all three (v3; v2 missed 2045 by 1.6 pp, `backcast.md`). | SG1, SG2 |
| Land-use sink | The CLUMondo sink is 6.2 Mt CO2 in 2019, two thirds of the emissions. Net zero including the sink is met under the pathway already in 2030, and its BAU value falls by 57 % to 2045. The sink is gross forest sequestration of the CLUMondo results; harvest and the calamity loss since 2018 are not netted against it. It is therefore context only. | SG3 |
| Road pricing, cycling, car sharing | In the ABM light the shift away from the car comes mainly from fewer car-passenger trips (11.7 % → 3.4 % by 2050). These three levers hardly reach that shift. Road pricing, refitted from its lower bound (v3), has a model effect of −1.45 pp against −3.16 pp in the ABM single-measure run; the full ABM effect would overshoot the pathway of all measures by 6 pp. The levers stay in the dashboard with a data-gap note. | SG4 |
| Degree days | The ISIMIP grid cell has about 15 % fewer heating degree days than MAED-City (2,436 against 2,881 in 2019). Only the member's change since 2019 enters, on the MAED-City path 2,881 → 2,600. | SG5 |
| IESopt weather years | The 2050 weather years of IESopt, Normal Year (NY, 2032) and Heatwave Year (HW, 2046), are markers in the climate band. Most of the HW − NY difference falls outside summer, so it describes the whole weather year more than the summer heat wave itself. The climate run they come from is not documented. | SG6 |

## Not represented

- **Sector targets of the KSG** (annual emission budgets per sector): the model has no sector boundary of the
  national inventory.
- **District targets:** the climate protection concepts of the five districts (Hochsauerlandkreis, Märkischer
  Kreis, Olpe, Siegen-Wittgenstein and Soest) set different target years. Collecting them is open.
