# Granollers: SD model against the preliminary v8 results

The preliminary results of Granollers come from the standalone v8 model (Vensim-based, recalibrated by hand,
"Granollers SD Model Results", 12 slides). This page compares them with the KNOWING SD model at the pinned commit
(`city_config.GRANOLLERS`, pkm method `centroid`, street greening in the pathway since decision K56). Both runs are the
pathway at m = 1. The SD model takes its measures from the KNOWING pathway figure, and its traveller reaction is
transferred from Tallinn and Naples.

## Main differences

| Quantity | v8 slides | SD model, pathway (m = 1) | SD model, reference (no measures) |
|---|---|---|---|
| CO2 2019 / 2025 / 2030 / 2050 (kt) | 311 / 244 / 171 / 21 | 312 / 257 / 187 / 31 | 312 / 283 / 255 / 249 |
| CO2 2050: grid / buildings and industry / transport / CHP (kt) | 3 / 9 / 7 / about 0 | 4.3 / 9.4 / 15.1 / 1.8 | 3.9 / 136.8 / 94.9 / 13.5 |
| Car share of passenger-km, driver and passenger, 2019 → 2050 | 67 % → 16 % | 67 % → 47 % | 67 % → 67 % |
| Public transport share 2050 | 41 % | 37 % | 22 % |
| Walking and cycling share 2019 → 2050 | 12 % → 42 % | 11 % → 16 % | 11 % → 11 % |
| Fossil car km per inhabitant 2019 → 2050 | 4,217 → 125 | 4,217 → 589 | 4,217 → 4,217 |
| Zero-emission car share 2030 / 2040 / 2050 | 20 / 55 / 80 % | 20 / 55 / 80 % | 0.2 % |
| Final energy 2019 → 2050 (GWh) | 1,374 → 1,394 (one slide: 1,281) | 1,360 → 1,332 | 1,360 → 1,731 |
| Fossil final energy 2050 (GWh): industry / services / household heating / cars | 35 / 0 / 0 / 3 | 35 / 0 / 0 / 34 | 318 / 121 / 67 / 242 |
| PV 2050 | 250 MWp (375 GWh) | 79.9 MWp (120 GWh) | 2 MWp |
| Grid import 2050 (GWh) | 560 | 856 | 788 |

Grid emission factor (0.190 / 0.060 / 0.005 t/MWh in 2019 / 2030 / 2050) and fuel factor (270 t/GWh) are the same in
both models.

## Where the two agree

- **Buildings and industry.** Both follow the same CETS rows of the energy input. Fossil final energy 2050 of
  industry (35 GWh), services (0) and household heating (0) is identical; electric household heating rises in both.
- **Fleet and grid.** The EV path and the grid emission factor are identical, so grid and building emissions 2050
  agree within 1.3 kt.

## Where they differ, and why

1. **Mode shift (largest gap, 8.1 kt in 2050).** The v8 model reaches 16 % car passenger-km by 2050. It gets
   there with street greening as a utility shift of ±2 ("large effect"), car-occupancy measures (0.5 / 1.5 / 1.5) and
   hand-calibrated factors. Street greening is adaptation measure 1 of the pathway figure (at least 2,000 trees by
   2030); the SD model takes it over with the v8 effect (decision K56). Car occupancy is not on the pathway figure and
   stays out. For the transport measures the SD model uses the reaction of Tallinn and Naples, transferred at
   Granollers' intensities. The car share then falls to 47 % (driver and passenger) and fossil car km to 589 per
   inhabitant. Fitting the SD
   model's mode choice to the v8 trajectories needs a logit scale at the upper bound of the search (2.0, against 0.18
   transferred) and still leaves errors above 25 % (calibration report of the SD model, "fits to the v8
   checkpoints"). The strong end of the response band lowers the 2050 car-driver share of passenger-km to 20 % and the
   emissions to 25.9 kt (SD model `docs/transfer_band.md`); it does not reach the v8 mode split.
2. **PV and grid import.** The pathway figure plans 79.9 MWp, the slides 250 MWp. The 255 GWh of missing PV
   generation plus the higher electricity use of the SD model (heat pumps and e-cars) explain the
   import of 856 GWh against 560 GWh. Emissions differ little, because the grid factor is 0.005 t/MWh in 2050.
3. **Emissions 2025 and 2030.** The SD model lies 13 kt (2025) and 16 kt (2030) above the slides, mainly from the
   slower mode shift; the slides give no sector split for these years.
4. **Reference.** The slides show no reference run. The SD model's reference (every lever off) keeps the 2019 energy
   intensity per inhabitant and the 2019 EV share and grows with the population (60,108 → 76,500): 249 kt in 2050.
   The former SD reference followed the CETS rows and reached 47 kt, so the measures appeared to cut only 14 kt.

## Consequences for the dashboard

- The pathway misses the PAESC 2030 target (-40 % against 2019, 187.1 kt) by 0.2 kt and meets net zero 2050 by
  construction (residual 30.6 kt). The backcast presets show which levers close the gap.
- Of the two extra measures of v8, street greening is part of the pathway with the v8 effect and has its own lever
  (decision K56). Car occupancy is not on the pathway figure and has no lever.
- Open questions are in `data/data_gap_register.csv` (GG1-GG5): PAESC base year and scope, residual emissions 2050,
  the energy reference without MAED-City, an ABM light check of the transferred reaction, and the PV target
  (79.9 against 250 MWp).
