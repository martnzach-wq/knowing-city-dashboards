# climate_driver.csv

Yearly climate indicators of South Westphalia per climate member, written by `python -m knowing_dash.climate build
cities/south_westphalia` from point series of the ISIMIP3b climate input data (bias-adjusted to W5E5 v2.0, daily,
0.5°; the grid cell at 51.1° N, 8.0° E in the Sauerland). Each value is the mean over the 21 years
around the year (1991–2060 data), so the series carry no weather noise.

Members: GFDL-ESM4, IPSL-CM6A-LR, MPI-ESM1-2-HR, MRI-ESM2-0, UKESM1-0-LL under SSP1-2.6, SSP3-7.0 and SSP5-8.5
(historical runs up to 2014).

| Column | Definition |
|---|---|
| hdd155 | heating degree days, base 15.5 °C (as MAED-City), K·d per year |
| cdd22 | cooling degree days, base 22 °C, K·d per year |
| summer_days | days with tasmax ≥ 25 °C |
| hot_days | days with tasmax ≥ 30 °C |
| tropical_nights | days with tasmin ≥ 20 °C |

## Comparison with the MAED-City reference

Median over the five GCMs (range in brackets).

| | MAED-City (D3.5 Table 13) | ISIMIP3b SSP3-7.0 | ISIMIP3b SSP1-2.6 | MPI-ESM1-2-HR SSP3-7.0 |
|---|---|---|---|---|
| HDD 2019 | 2,881 | 2,436 (2,330–2,479) | 2,442 (2,364–2,515) | 2,479 |
| HDD 2050 | 2,600 (CETS) | 2,175 (1,963–2,294) | 2,331 (2,116–2,433) | 2,294 |
| HDD change 2019–2050 | −9.8 % | −10.7 % | −4.5 % | −7.4 % |
| CDD 2019 | 21 | 18 (12–19) | 17 (11–27) | 12 |
| CDD 2050 | 37 (CETS) | 30 (24–97) | 23 (22–60) | 24 |

The grid cell has about 15 % fewer heating degree days than MAED-City in 2019; the relative change to 2050 agrees.
The dashboard therefore anchors the driver to the MAED value of 2019 and adds the member's change since 2019 in K·d
(as for Tallinn: `hdd: {column: hdd155, anchor: {2019: 2881}, reference: {2019: 2881, 2050: 2600}}`). On the higher
MAED level this is a relative change about one sixth smaller than at the grid cell: MPI-ESM1-2-HR SSP3-7.0 gives
2,696 K·d in 2050 (−6.4 %, grid cell −7.5 %), the 15 members range from 2,366 to 2,900 K·d (−17.9 % to +0.7 %).

Source: ISIMIP3b input data, <https://data.isimip.org>, Lange, S. and Büchner, M. (2021): ISIMIP3b bias-adjusted
climate input data, ISIMIP Repository, <https://doi.org/10.48364/ISIMIP.842396.1>. Licence: CC BY 4.0. The raw point
series (`data/raw/`) are not committed.
