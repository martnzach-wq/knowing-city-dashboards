# Decisions

| ID | Date | Decision | By |
|---|---|---|---|
| K1 | 2026-12-01 | A separate public repository for city dashboards, general for all cities of the KNOWING SD model (demonstrators and followers); Tallinn first. Owner Martin Zach; code Apache 2.0, data CC BY 4.0. The dashboard core stays in regsim (public); Vienna stays private and uses this package. | M. Zach |
| K2 | 2026-12-01 | No discrepancies between city versions: one code base, cities as configuration, schema with version, new features off by default, regression tests for every city, pinned dependencies. | M. Zach |
| K3 | 2026-12-01 | Tallinn: reference BAU (MAED-City BAU, PI = 0); strategy the KNOWING core pathway (D3.3 Fig. 77, Tables 31–34), levers as multiples m of the pathway level, aligned with D2.4 Tables 14/15; refinements are asked for. | M. Zach |
| K4 | 2026-12-01 | Tallinn targets from D3.3 Table 4, completed with public documents (SECAP 2030 and its 2007 baseline inventory); open questions and discrepancies are reported; targets live in `targets.yaml` and can be changed or added without code. Hard targets only after the baseline and boundary are aligned; climate neutrality 2050 read as a residual of the model sectors, derived as for Vienna (R1). | M. Zach |
| K5 | 2026-12-01 | Tallinn adaptation: option A first (hazard indicators and the microclimate effect of the measures); no heat-mortality target (D3.3 5.7: flat exposure-response curve from monthly data). The health module gets a generic cold-mortality extension, off by default. | M. Zach |
| K6 | 2026-12-01 | Tallinn energy levers refined: households/services volume (refurbishment, efficiency) and carrier mix (heating switch), industry volume and mix (electrification); supply levers as size and tempo per technology group (as Vienna). | M. Zach |
| K7 | 2026-12-01 | Tallinn climate: central member MPI-ESM1-2-HR, SSP5-8.5 (the GCM and scenario of the KNOWING WRF runs, D3.3 5.1); heating degree days with base 15.5 °C relative to the MAED-City trend (3,800 in 2019 to 3,400 in 2050, D3.3 Fig. 6, Table 7), so that the warming is not counted twice. | M. Zach |
| K8 | 2026-12-01 | Language of the public dashboards: English first; texts are per language in the configuration. | M. Zach |
