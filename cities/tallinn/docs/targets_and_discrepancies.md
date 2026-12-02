# Tallinn: targets, open questions and discrepancies

Targets of KNOWING D3.3 Table 4 against the SD model (`city_config.TALLINN`) under BAU (PI = 0) and the KNOWING
core pathway (all levers m = 1). The targets live in `cities/tallinn/strategy.yaml` (`outcomes`); change or add them
there. All are **reported** for now. They become hard targets once the 2007 baseline and the accounting boundary
are aligned (decision K4, register TG1–TG3).

## Targets

| Target (D3.3 Table 4) | Model quantity | BAU 2030 | Pathway 2030 | Status | Discrepancy |
|---|---|---|---|---|---|
| total below 2.36 Mt CO2eq in 2030 (SECAP) | `emissions_total` (CO2, with imported electricity) | 1,303 kt | 1,117 kt | met by a wide margin | boundary: the model counts CO2 of fuel use, local generation and imported electricity in the ABM light / MAED-City area; the SECAP counts CO2eq, probably with more sources; 2019 in the model 2,495 kt. TG1 |
| CO2 −40 % by 2030 against 2007 | – | – | – | not represented | 2007 emissions are not in D3.3. TG1 |
| climate neutrality 2050 (~ −80 % GHG against 1990) | `emissions_total` | 905 kt (2050) | 144 kt (2050) | context | "neutral" and "−80 %" disagree; the residual of the model sectors is to be derived as for Vienna R1. TG2 |
| transport 550 kt (2025), 390 kt (2030) | `emissions_transport` | 350 kt | 246 kt | met | the model transport is 360 kt in 2019, while D3.3 gives about 850 kt for 2030 under BAU (28 % of 3,029 kt); 390 kt is not −40 % of the 2007 value implied by 550 kt. TG3 |
| 50 % (2025) and 70 % (2035) by PT, foot or bicycle | `trip_share_sustainable` | 57 % (2025) | 61 % (2025), 68 % (2035) | 2025 met, 2035 missed by 1.7 pp | target for residents of the Tallinn region, model for the city's residents. TG4 |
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
