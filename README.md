# knowing-city-dashboards

Strategy dashboards for cities modelled with the [KNOWING integrated SD model](https://github.com/martnzach-wq/KNOWING-integrated-SD-model):
the levers of a city's pathway as multiples of their planned level, live model runs, targets and margins, response
and climate bands, lever contributions, scenario comparison and the assumptions behind each lever.

The dashboard core is the regsim strategy dashboard (`regsim.app`); this repository adds a generic adapter for the
SD model and one configuration per city.

| City | Reference | Strategy | Status |
|---|---|---|---|
| Tallinn | BAU (MAED-City, PI = 0) | KNOWING core pathway (D3.3 Fig. 77, Tables 31–34) | mitigation and adaptation levers, CO2 targets (hard) and backcast, climate members and band (ISIMIP3b) |
| South Westphalia | BAU (MAED-City, PI = 0) | KNOWING pathway (D3.5) | mitigation, supply and land-use levers, KSG GHG targets (hard) and backcast, land-use sink as context target, climate members and band (ISIMIP3b) with the IESopt weather years, IESopt weather-year range 2050 |
| Naples | BAU (MAED-City, PI = 0) | KNOWING pathway (D3.4) | mitigation and supply levers, flood measures (SFINCS of D3.4 with the KNOWING flooding submodel), microclimate of the PAESC greening (PALM-4U of D3.4), PAESC CO2 targets (hard) and backcast; climate driver and band (ISIMIP3b) |

## Layout
```
knowing_dash/      generic package: adapter, configuration schema, climate driver tools, runners
cities/<city>/     city.yaml, strategy and targets, data, results, docs, data-gap register
tests/             schema and per-city regression tests
docs/              decisions, design
```

## Licence
Code: Apache 2.0 (`LICENSE`). Data and documentation: CC BY 4.0 (`LICENSE-DATA.md`). Copyright 2026 Martin Zach.

## Running a city dashboard
```
git clone https://github.com/martnzach-wq/knowing-city-dashboards.git
git clone https://github.com/martnzach-wq/KNOWING-integrated-SD-model.git knowing-integrated-sd-model
cd knowing-city-dashboards
pip install -r requirements.txt          # then the two --no-deps lines given in requirements.txt
python -m knowing_dash.app cities/tallinn/dashboard.yaml     # http://127.0.0.1:8050
```
On Windows, with the repositories side by side and the Python environment `.venv` in their common folder (set up
by `knowing-sd-vienna\dashboard\setup_windows.ps1`), start a city with `start_city.bat tallinn`.

Backcast of a city (lever multiples that meet the hard targets): `python -m knowing_dash.backcast cities/<city>/dashboard.yaml deviation|effort`.

Server (Docker, reverse proxy): `docs/deployment.md`.

Tests: `python -m pytest tests` (the city tests need the SD model next to this repository or `KNOWING_SD_MODEL`).
Targets and open questions: `cities/<city>/docs/targets_and_discrepancies.md`.
Climate information, accuracy without local downscaling and the role of regsim: `docs/climate.md`.
