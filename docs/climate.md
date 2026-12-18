# Climate information and its transfer

The dashboards test each strategy under a set of climate members. This note describes where the climate information
of each city comes from, what is lost where a city has no climate modelling of its own, and what regsim contributes to
the transfer.

## Two kinds of climate information

| Kind | Demonstrators | Cities without KNOWING climate modelling |
|---|---|---|
| Regional climate change: temperature trend, heating and cooling degree days, hot days | Dynamical downscaling, e.g. Tallinn with WRF driven by one GCM (MPI-ESM1-2-HR) under one emission path (SSP5-8.5) (D3.3) | ISIMIP3b: 5 GCMs x 3 emission paths, bias-adjusted to observations (W5E5) at the grid cell of the city |
| Local effect of measures: greening, unsealing, flood protection | Street- and catchment-scale runs: PALM-4U (Tallinn, Naples, Granollers), SFINCS (Naples), InfoWorks ICM (Granollers) | None |

Every city in this repository has the ISIMIP3b driver (`cities/<city>/climate.yaml`, `data/climate_driver.csv`). The
reference choice of the climate option keeps the city's own climate input of the KNOWING deliverable; the 15 members
form the climate band.

## Accuracy without local downscaling

**Regional climate change.** For annual city-wide values in 21-year windows, a bias-adjusted ensemble at one grid cell
is adequate. The downscaling of the demonstrators is spatially finer but rests on one GCM and one emission path, so it
does not show the spread between models and paths; the ensemble shows this spread as the climate band. The grid cell
does not contain the urban heat island: absolute hot days in the dense centre are underestimated.

**Local effect of measures.** This is the least certain part of a transfer. Without a PALM-4U run, the cooling effect
of trees or unsealing comes from another city: the microclimate submodel estimates coefficients per land-cover class
from the Tallinn PALM-4U table (regsim D26) and recombines them with the land cover of the target city. City-wide the
effects are small, so errors in these coefficients move energy and emission results little, but they matter for heat
exposure.

**Energy and emissions.** Climate enters the SD model through the degree days only: heating rows scale with the heating
degree days, household cooling with the cooling degree days. Energy demand responds clearly; emissions along a pathway
respond little, because the supply that covers the energy emits less and less. For Granollers in 2050 (decisions K52, K56)
the climate band spans 1,296–1,333 GWh of final energy (2.8 %) and 30.47–30.60 kt of total emissions (0.4 %). Missing
local climate modelling therefore matters more for heat and health indicators than for the emission balance.

## Contribution of regsim

regsim provides the present local climate and climatic similarity from public data; the future climate change comes
from projections, the responses to measures from the transfer.

- **Observed degree days for every EU region.** Eurostat heating and cooling degree days at national level
  (`nrg_chdd_a`, `indicators_eurostat_v1.yaml`) and at NUTS-2/3 (`nrg_chddr2_a`, `indicators_causal_v1.yaml`). Eurostat
  uses fixed thresholds (JRC method: HDD = 18 °C − Tmean on days with Tmean ≤ 15 °C; CDD = Tmean − 21 °C on days with
  Tmean ≥ 24 °C), which need not match the base temperatures of a city's energy data. Granollers uses the NUTS-3 values
  of ES511 Barcelona, mean 2014–2024, as base-year anchor (HDD 1,759, CDD 192;
  `cities/granollers/scripts/eurostat_degree_days.py`, decision K52).
- **Climate indicators of D3.6.** 19 indicators of the D3.6 geopackage v2.5 for 1990–2020
  (`indicators_d36_v2.5.yaml`): Köppen–Geiger zone; mean, maximum and minimum of temperature, precipitation, wind
  speed and solar radiation; heat days, tropical nights, desert days, ice days; RX1day and RX5day.
- **Climatic similarity.** The four-tier D3.6 scoring is rebuilt in regsim (`configs/d36_scoring.yaml`); climate and
  terrain form tier T1 with weight 0.4. It answers which demonstrator a new city resembles most in climate.
- **Transfer of the responses.** Effects of measures come from the demonstrators per unit of measure intensity (regsim
  D55), weighted by the similarity of the mobility profile and settlement structure (D56). The cross test, in which each
  demonstrator is predicted from the others, gives the transfer band (D69). Climate is not part of these donor weights:
  with three demonstrators the similarity of the cities does not explain the transfer error (correlation of distance
  and error 0.09 over 6 city pairs, D69); climate acts explicitly through the degree days instead.

The regsim values describe the present climate (observations, 1990–2020 means) at NUTS-3 or grid resolution: future
values still need projections such as ISIMIP3b, and the urban heat island is not resolved.

## Data that improve a new city most

Local evidence on the effect of measures improves a transfer more than a regional downscaling of its own:

- one PALM-4U run or an existing urban-climate analysis, to calibrate the cooling coefficients;
- local degree days with the base temperatures of the city's energy balance.

The bias-adjusted ensemble covers the regional climate signal at the strategic level.
