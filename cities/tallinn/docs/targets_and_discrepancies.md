# Tallinn: targets, open questions and discrepancies

Targets of KNOWING D3.3 Tables 4 and 6 against the SD model (`city_config.TALLINN`) under BAU (every lever at its
lowest setting) and the KNOWING core pathway (all levers m = 1). The targets live in `cities/tallinn/strategy.yaml`
(`outcomes`); change or add them there. All are **reported** until the residual for 2050 is derived (decisions K4,
K15, T5).

## Targets in the dashboard

The SECAP values of Table 4 count a wider boundary than the model and are met by the model already under BAU, so
they cannot separate the pathway from BAU. The dashboard therefore uses targets on the model's own boundary
(decision K15):

| Target | Model quantity | Target | BAU | Pathway | Status (pathway) |
|---|---|---|---|---|---|
| KNOWING pathway KPI 2030 (D3.3 Table 6: 2.06 → 1.14 t per capita) | `emissions_territorial_per_capita`, change against 2019 | −44.7 % | −5.1 % | −36.5 % | missed by 8.2 pp |
| … 2035 (0.80 t) | | −61.2 % | −6.9 % | −52.5 % | missed by 8.7 pp |
| … 2040 (0.49 t) | | −76.2 % | −8.4 % | −67.2 % | missed by 9.0 pp |
| … 2050 (0.09 t) | | −95.6 % | −11.0 % | −94.0 % | missed by 1.6 pp |
| climate neutrality 2050, provisional | `emissions_territorial`, change against 2019 | −90 % | +6.4 % | −92.9 % | met |
| transport 2025, SECAP 550 kt against an estimated 767 kt in 2019 | `emissions_transport`, change against 2019 | −28.3 % | −1.3 % | −13.0 % | missed |
| transport 2030, SECAP 390 kt | | −49.2 % | −2.7 % | −31.5 % | missed |
| 70 % of trips by PT, foot or bicycle in 2035 | `trip_share_sustainable` | 70 % | 57.5 % | 68.3 % | missed by 1.7 pp |

The SECAP transport value for 2019 is estimated [A]: BAU transport about 850 kt in 2030 (28 % of 3,029 kt), +25 %
against 2007 (about 680 kt), linear between 2007 and 2030 gives 767 kt in 2019 (register TG3).

## Targets of D3.3 Table 4

| Target (D3.3 Table 4) | Model quantity | BAU 2030 | Pathway 2030 | Status | Discrepancy |
|---|---|---|---|---|---|
| total below 2.36 Mt CO2eq in 2030 (SECAP) | `emissions_total` (CO2, with imported electricity) | 1,303 kt | 1,117 kt | context: met under BAU | the emissions of imported electricity fall from 1,707 kt (2019) to 513 kt (2030) with the Estonian grid (oil shale phase-out); the pathway imports more electricity (589 kt) because it electrifies. TG1 |
| CO2 −40 % by 2030 against 2007 | – | – | – | not represented | 2007 emissions are not in D3.3. TG1 |
| climate neutrality 2050 (~ −80 % GHG against 1990) | `emissions_territorial`, change against 2019 | +6 % (2050) | −93 % (2050) | provisional target −90 % | "neutral" and "−80 %" disagree; the residual of the model sectors is to be derived as for Vienna R1. TG2 |
| transport 550 kt (2025), 390 kt (2030) | `emissions_transport` | 350 kt | 246 kt | as change against 2019 (above) | the model transport is 360 kt in 2019, the SECAP accounting about 767 kt; 390 kt is not −40 % of the 2007 value implied by 550 kt. TG3 |
| 50 % (2025) and 70 % (2035) by PT, foot or bicycle | `trip_share_sustainable` | 57 % (2025) | 61 % (2025), 68 % (2035) | 2025 context (met in 2019), 2035 target | target for residents of the Tallinn region, model for the city's residents. TG4 |
| at least 90 % of district heat from biomass and waste by 2030 | – | – | – | not represented | the IESopt 2050 state replaces gas boilers by heat pumps and electric boilers, not by biomass; the 2030 target and the 2050 supply state point in different directions. TG5 |
| fossil-free public transport by 2035 | – | – | – | not represented | PT energy is not a separate model output |
| hydrogen-powered city by 2050 | – | – | – | qualitative | |
| efficiency ~29 %; final and fossil energy −87 % against BAU | `final_energy` | 8.36 TWh | 7.53 TWh | context | wording unclear (base, measure, year). TG6 |
| national targets (Estonia −70 % by 2030, 42 % renewables, 32–33 TWh) | – | – | – | context | national scope |

## Internal inconsistencies of D3.3 Table 4

- "Local heating: grows slightly from 4,490 to 4,449 GWh" and "Heat produced: increases from 4,646 GWh to 4,515 GWh":
  both values decrease.
- "Transport-related GHG emissions … reduced by at least 40 % compared to 2007, i.e. to 550 kt … by 2025 and 390 kt
  by 2030": the two values cannot both be −40 % of one 2007 value.
- City GHG: "climate neutrality by 2050, aligned with an ~80 % GHG reduction compared to 1990".

## What "the dashboard reproduces the pathway" means

With every lever at m = 1 the dashboard reproduces the SD model's Tallinn pathway run (PI = 1) to rounding. With every lever at its lowest setting it reproduces BAU (PI = 0) to rounding; BAU contains the new buildings of
the PALM-4U scenarios (decision K14). The SD
model itself is calibrated against the domain models (ABM light, MAED-City, IESopt, PALM-4U; regsim
`docs/causal/demonstrator_calibration_targets.md`) and keeps their calibration differences; the table below shows
them for the MAED-City KPIs.

## Model against the MAED-City KPIs of the CETS (D3.3 Table 6)

| | 2019 | 2030 | 2035 | 2040 | 2050 |
|---|---|---|---|---|---|
| CO2 per capita within the city, D3.3 (t) | 2.06 | 1.14 | 0.80 | 0.49 | 0.09 |
| model pathway (t) | 1.85 | 1.17 | 0.88 | 0.60 | 0.11 |
| final energy per capita, D3.3 (MWh) | 18.17 | 16.55 | 15.84 | 15.10 | 13.49 |
| model pathway (MWh) | 18.42 | 16.68 | 15.90 | 15.11 | 13.49 |

The final energy agrees within 1.5 %. CO2 per capita is 10 % lower in 2019 (emission factors per carrier; D3.3 Table
3 against the model's 211 and 258 t/GWh) and up to 0.1 t higher from 2035.

## Pathway levels: D3.3 Fig. 77 against the model

| Lever | Fig. 77 | Model | Note |
|---|---|---|---|
| 15-minute city | land-use mix +5 / +10 / +15 % (2030 / 2040 / 2050) | 5 % shorter trips from 2030 | TMOB2 |
| district heat electric boilers | 98 MW by 2050 | 70 MW (IESopt state) | TEN3 |
| refurbishment | 1.9–2.0 %/yr | CETS rows (rate not an input) | TEN1 |
| fuel regulation (firewood) | own measure | inside the biomass rows | TEN2 |
| renaturalisation, new buildings, municipal retrofits | Table 34 nos. 1–4, 9 | not represented | TMC2 |
| urban development (new buildings) | PALM-4U scenarios | part of the reference (BAU and pathway), not a lever | decision K14 |

## Data and documents to obtain

The register `cities/tallinn/data/data_gap_register.csv` lists each item with the question and possible informants.
Most important: the SECAP 2030 baseline inventory of 2007 and its boundary (TG1), the accounting of transport
emissions (TG3) and the residual emissions for 2050 (TG2).

## Microclimate against PALM-4U

Domain means of the PALM-4U scenario rasters (Zenodo 18256266; same 30 h forcing in every scenario) against the
reference, and the SD microclimate submodel at the pathway after the fit of decision K11:

| Hot day | 2030 | 2040 | 2050 |
|---|---|---|---|
| Tmax PALM-4U | −0.072 K | −0.066 K | −0.066 K |
| Tmax SD (scale 0.543) | −0.021 K | −0.054 K | −0.086 K |
| Tmin PALM-4U | −0.087 K | −0.114 K | −0.147 K |
| Tmin SD (scale 1.203) | −0.041 K | −0.104 K | −0.165 K |

PALM's daytime cooling is complete in 2030, the SD path grows with the trees (young trees counted as mature ten years
on); one scale per output leaves up to 0.05 K. The cooling degree days are unchanged by the fit. Register TMC1.
