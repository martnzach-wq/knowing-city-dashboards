# Tallinn: targets, open questions and discrepancies

Targets of KNOWING D3.3 Tables 4 and 6 against the SD model (`city_config.TALLINN`) under BAU (every lever at its
lowest setting) and the KNOWING core pathway (all levers m = 1). The targets live in `cities/tallinn/strategy.yaml`
(`outcomes`); change or add them there. The CO2 per capita targets are **hard** (the backcast solves for them), the
others reported (decisions K4, K15, K18; backcast: `backcast.md`).

## Targets in the dashboard

The SECAP values of Table 4 count a wider boundary than the model and are met by the model already under BAU, so
they cannot separate the pathway from BAU. The dashboard therefore uses targets on the model's own boundary
(decision K15):

| Target | Model quantity | Target | BAU | Pathway | Status (pathway) |
|---|---|---|---|---|---|
| KNOWING pathway KPI 2030 (D3.3 Table 6: 2.06 → 1.14 t per capita) | `emissions_territorial_per_capita`, change against 2019 | −44.7 % | −3.6 % | −39.4 % | missed by 5.3 pp |
| … 2035 (0.80 t) | | −61.2 % | −5.2 % | −57.4 % | missed by 3.8 pp |
| … 2040 (0.49 t) | | −76.2 % | −6.5 % | −74.0 % | missed by 2.2 pp |
| … 2050 (0.09 t; residual under climate neutrality, K18) | | −95.6 % | −8.6 % | −94.4 % | missed by 1.2 pp |
| transport 2025, SECAP 550 kt against an estimated 767 kt in 2019 | `emissions_transport`, change against 2019 | −28.3 % | +0.2 % | −10.9 % | missed |
| transport 2030, SECAP 390 kt | | −49.2 % | 0.0 % | −28.9 % | missed |
| 70 % of trips by PT, foot or bicycle in 2035 | `trip_share_sustainable` | 70 % | 57.5 % | 67.8 % | missed by 2.2 pp |

The SECAP transport value for 2019 is estimated [A]: BAU transport about 850 kt in 2030 (28 % of 3,029 kt), +25 %
against 2007 (about 680 kt), linear between 2007 and 2030 gives 767 kt in 2019 (register TG3).

## Targets of D3.3 Table 4

| Target (D3.3 Table 4) | Model quantity | BAU 2030 | Pathway 2030 | Status | Discrepancy |
|---|---|---|---|---|---|
| total below 2.36 Mt CO2eq in 2030 (SECAP) | `emissions_total` (CO2, with imported electricity) | 1,424 kt | 1,176 kt | context: met under BAU | the emissions of imported electricity fall from 1,686 kt (2019) to 506 kt (2030) with the Estonian grid (oil shale phase-out); the pathway imports more electricity (599 kt) because it electrifies. TG1 |
| CO2 −40 % by 2030 against 2007 | – | – | – | not represented | 2007 emissions are not in D3.3. TG1 |
| climate neutrality 2050 (~ −80 % GHG against 1990) | `emissions_territorial`, change against 2019 | +9 % (2050) | −93 % (2050) | residual = KPI 2050 (K18) | "neutral" and "−80 %" disagree; the residual of the model sectors is the CO2 per capita of the KNOWING pathway in 2050 (as Vienna R1). TG2 |
| transport 550 kt (2025), 390 kt (2030) | `emissions_transport` | 360 kt | 256 kt | as change against 2019 (above) | the model transport is 360 kt in 2019, the SECAP accounting about 767 kt; 390 kt is not −40 % of the 2007 value implied by 550 kt. TG3 |
| 50 % (2025) and 70 % (2035) by PT, foot or bicycle | `trip_share_sustainable` | 57 % (2025) | 60 % (2025), 68 % (2035) | 2025 context (met in 2019), 2035 target | target for residents of the Tallinn region, model for the city's residents. TG4 |
| at least 90 % of district heat from biomass and waste by 2030 | – | – | – | not represented | the IESopt 2050 state replaces gas boilers by heat pumps and electric boilers, not by biomass; the pathway reaches that state by 2040 (decision K16), the 2030 target asks for a renewable share of 90 % ten years earlier. TG5 |
| fossil-free public transport by 2035 | – | – | – | not represented | PT energy is not a separate model output |
| hydrogen-powered city by 2050 | – | – | – | qualitative | |
| efficiency ~29 %; final and fossil energy −87 % against BAU | `final_energy` | 8.40 TWh | 7.57 TWh | context | wording unclear (base, measure, year). TG6 |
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
| change against 2019, D3.3 | | −45 % | −61 % | −76 % | −96 % |
| model pathway (t) | 2.11 | 1.28 | 0.90 | 0.55 | 0.12 |
| change against 2019, model | | −39 % | −57 % | −74 % | −94 % |
| final energy per capita, D3.3 (MWh) | 18.17 | 16.55 | 15.84 | 15.10 | 13.49 |
| model pathway (MWh) | 18.42 | 16.77 | 16.00 | 15.22 | 13.58 |

The final energy agrees within 1.5 %; transport, buildings and industry use the MAED-City rows and agree with them.
The CO2 difference was in district heat (decision K16): the model counted the DH boilers by heat output and the
waste CHP as renewable, MAED-City counts fuel input and the fossil part of the waste (D3.3: 901 kt direct CO2 in
2019); and the KPIs imply district heat fossil-free by about 2040, while the IESopt path reaches its 2050 state in
2050. The model now counts the boilers by fuel input (efficiency 0.9) and the fossil part of the waste CHP (379 t per
GWh of heat and power, calibrated to the 901 kt) [A], and the pathway reaches the IESopt district-heat state by 2040.
The per-capita level of 2019 differs by the population (model 427,000, MAED-City 436,772).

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

## Kinks of the imported-electricity emissions

The emission factor of the Estonian grid is given at 2019 (0.78 kg/kWh), 2024 (0.42, reported), 2030 (0.20) and
2050 (0.02) and interpolated linearly in between (SD model `grid_emission_factor`, desk-research anchors). The
emissions of imported electricity in the reference therefore fall by 134 to 153 kt per year until 2024, by 73 to
86 kt per year from 2024 to 2030 and by about 16 kt per year after 2030 (1,707 kt in 2019, 989 kt in 2024, 511 kt
in 2030). The largest yearly change, 2023 to 2024, is the last year of the steepest segment, not a step.

## Microclimate against PALM-4U

Means of the PALM-4U scenario rasters within the city boundary (GISCO LAU 2021; Zenodo 10.5281/zenodo.25017130, the
version with the corrected Tmax 2040; same 30 h forcing in every scenario) against the reference, and the SD
microclimate submodel at the pathway (SD model pin b03e3a5, decision K55):

| Hot day | 2030 | 2040 | 2050 |
|---|---|---|---|
| Tmax PALM-4U | −0.087 K | −0.097 K | −0.176 K |
| Tmax SD (scale 1.982) | −0.078 K | −0.102 K | −0.178 K |
| Tmin PALM-4U | −0.057 K | −0.114 K | −0.177 K |
| Tmin SD (scale 0.882) | −0.111 K | −0.105 K | −0.141 K |

Within the city boundary the raster levels match the class table of the submodel (2019 Tmax 29.65 against 29.66 °C);
the whole PALM domain, used before (scale 0.481 / 1.203), is three times the city and includes sea and surroundings.
The feature effects are those of the published Vensim calibration (`mc1.cin`, Zenodo 10.5281/zenodo.18420255):
sealed area and buildings warm, trees cool, as in D2.4 Figure 28; building development therefore offsets part of the
cooling (2050: +0.041 K of −0.178 K Tmax) and warms the reference (2050 BAU Tmax +0.041 K, Tmin +0.018 K). One scale
per output leaves up to 0.054 K (Tmin 2030; PALM's 2030 cooling is in part run-to-run variability of single runs) and
at most 0.036 K otherwise. The cooling degree days of the pathway are unchanged by the fit (beta 0.082 per K).
Register TMC1.

## Climate members (ISIMIP3b) against MAED-City

The dashboard offers the 15 ISIMIP3b members of Tallinn's grid cell (5 GCMs × 3 SSPs, `data/climate_driver.csv`) and
the reference choice "as D3.3" (WRF driven by MPI-ESM1-2-HR, SSP5-8.5), which keeps the MAED-City paths (decisions
K12, K17). A member enters the energy model as its change since 2019 on top of these paths.

| 21-year means, 2019 → 2050 | MAED-City (D3.3) | ISIMIP MPI-ESM1-2-HR SSP5-8.5 | 15 members (range of the change) |
|---|---|---|---|
| heating degree days (15.5 °C) | 3,800 → 3,400 (−400) | 3,349 → 3,057 (−292) | −84 to −797, median −449 |
| cooling degree days (22 °C) | 8.6 → 15 (+6.4) | 5.6 → 15.1 (+9.5) | +3.6 to +69.9, median +10.5 |
| summer days (≥ 25 °C) | – | 13 → 20 | +2.7 to +34.9 |
| hot days (≥ 30 °C) | – | 0.3 → 1.2 | +0.1 to +9.9 |
| tropical nights (≥ 20 °C) | – | 0.2 → 1.1 | 0 to +5.8 |

The ISIMIP level of the heating degree days lies about 450 below MAED-City (grid cell with sea, station and period
differences); only the change enters the model. The MPI member of ISIMIP warms more slowly in winter than the WRF
trend of D3.3 (−292 against −400 degree days).

Effect on the pathway in 2050 over the 15 members: final energy 6.63–7.10 TWh (reference 6.89), total CO2
142–148 kt (reference 144), CO2 within the city unchanged at 57 kt (heating comes mostly from district heat and heat
pumps), household cooling electricity 0.3–2.0 GWh (reference 0.4). The hazard indicators belong to the grid cell
and carry no urban heat island (register TCL2); the half of the service rows that follows the heating degree days is
an assumption (TCL1).

## IESopt weather years

The weather years of the IESopt 2050 runs are markers in the climate band: 2029 (Normal Year 2050) and 2040
(Heatwave Year 2050). In the 21-year means of the 15 members the Normal Year lies below the two-thirds percentile of
the hot days 2024-2050 in 12 members, the Heatwave Year at or above it in 9. The climate run IESopt took the years
from is not documented. The weather-year chart shows the 2050 energy system of both runs; the electricity demand
chart carries both as hidden points (decisions K36, K38).

## Response band

The band "weak / strong" shows how strongly people respond to the mobility levers (decision K19,
`data/response_band.json`, script `scripts/response_band.py`). Its ends are the weakest and strongest of Tallinn's own
ABM light effect and the effects transferred from Naples and from South Westphalia, measure by measure ("what if
people in Tallinn responded as in the other KNOWING cities"); the lever factors are fitted to each end.

| Pathway | weak | central | strong |
|---|---|---|---|
| walking, cycling and PT 2035 (target 70 %) | 61.6 % | 67.8 % | 72.7 % |
| car share of trips 2035 | 38.4 % | 32.2 % | 27.3 % |
| transport CO2 2030 | 282 kt | 256 kt | 230 kt |
| CO2 per capita within the city 2030, against 2019 (target −44.7 %) | −36.7 % | −39.4 % | −42.1 % |

The weak end comes mostly from Naples and South Westphalia, which respond less to the area toll, traffic calming and
PT; the strong end from Naples' response to road pricing (−15.8 % car trips against −6.1 %) and parking. The regsim
transfer band (0.27–3.47 ×) is not used for Tallinn: it measures the error of a transfer and, on top of Tallinn's own
effects, gave an area toll of −72 % car trips and a car share of 8 % in 2035 (register TMOB4).

