# climate_driver.csv

Yearly climate indicators of Tallinn per climate member, written by `python -m knowing_dash.climate build
cities/tallinn` from point series of the ISIMIP3b climate input data (bias-adjusted to W5E5 v2.0, daily, 0.5°;
grid cell 59.25–59.75° N, 24.5–25.0° E, which includes sea). Each value is the mean over the 21 years around the
year (1991–2060 data), so the series carry no weather noise.

Members: GFDL-ESM4, IPSL-CM6A-LR, MPI-ESM1-2-HR, MRI-ESM2-0, UKESM1-0-LL under SSP1-2.6, SSP3-7.0 and SSP5-8.5
(historical runs up to 2014).

| Column | Definition |
|---|---|
| hdd155 | heating degree days, base 15.5 °C (as MAED-City), K·d per year |
| cdd22 | cooling degree days, base 22 °C, K·d per year |
| summer_days | days with tasmax ≥ 25 °C |
| hot_days | days with tasmax ≥ 30 °C |
| tropical_nights | days with tasmin ≥ 20 °C |

Source: ISIMIP3b input data, <https://data.isimip.org>, Lange, S. and Büchner, M. (2021): ISIMIP3b bias-adjusted
climate input data, ISIMIP Repository, <https://doi.org/10.48364/ISIMIP.842396.1>. Licence: CC BY 4.0. The raw point
series (`data/raw/`) are not committed.
