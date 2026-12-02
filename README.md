# knowing-city-dashboards

Strategy dashboards for cities modelled with the [KNOWING integrated SD model](https://github.com/martnzach-wq/KNOWING-integrated-SD-model):
the levers of a city's pathway as multiples of their planned level, live model runs, targets and margins, response
and climate bands, lever contributions, scenario comparison and the assumptions behind each lever.

The dashboard core is the regsim strategy dashboard (`regsim.app`); this repository adds a generic adapter for the
SD model and one configuration per city.

| City | Reference | Strategy | Status |
|---|---|---|---|
| Tallinn | BAU (MAED-City, PI = 0) | KNOWING core pathway (D3.3 Fig. 77, Tables 31–34) | in preparation |

## Layout
```
knowing_dash/      generic package: adapter, configuration schema, climate driver tools, runners
cities/<city>/     city.yaml, strategy and targets, data, results, docs, data-gap register
tests/             schema and per-city regression tests
docs/              decisions, design
```

## Licence
Code: Apache 2.0 (`LICENSE`). Data and documentation: CC BY 4.0 (`LICENSE-DATA.md`). Copyright 2026 Martin Zach.
