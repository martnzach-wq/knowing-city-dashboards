# CLAUDE.md: conventions for knowing-city-dashboards

Strategy dashboards for cities modelled with the KNOWING integrated SD model. One generic package
(`knowing_dash/`), one folder per city (`cities/<city>/`) with configuration and data only.

## Rules
- **One code base for all cities.** City-specific behaviour is configuration (YAML) or a city hook module named in
  the configuration; no `if city == ...` in the package.
- **New features are generic and off by default.** A city switches them on in its configuration. With a feature
  off, every city's results stay bit-identical (regression tests in `tests/`).
- **Configurations are validated** by the pydantic schema in `knowing_dash/schema.py`; each file carries
  `schema_version`.
- **Pinned dependencies:** `requirements.txt` names the commits of the SD model and regsim the tests ran against.
- **Public repository:** only public data. Private cities (Vienna) live in their own repositories and use this
  package.
- **Writing:** British English, state choices and results directly, no emoji. Decisions go to `docs/decisions.md`.
- **Evidence tags** on every parameter and target: D = city data, L = literature or official source, T = taken over
  from another city or KNOWING, A = assumption.
- Figures and charts follow the regsim dashboard core (`regsim.app.strategy_dash`).
