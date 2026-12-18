# Granollers: targets, open questions and discrepancies

The table compares the targets with the SD model (`city_config.GRANOLLERS`) in two runs: the reference, with every
lever at its lowest setting, and the KNOWING pathway figure, with all levers at m = 1. The targets live in
`cities/granollers/strategy.yaml` (`outcomes`); change or add them there. Both targets are hard, and the backcast
solves for them (decision K39).

## Targets in the dashboard

| Target | Model quantity | Target | Reference | Pathway | Status (pathway) |
|---|---|---|---|---|---|
| PAESC 2030: CO2 −40 % | `emissions_total`, change against 2019 | −40.0 % (187.1 kt) | −18.4 % | −39.9 % (187.3 kt) | missed by 0.2 kt |
| Net zero 2050 (residual of the pathway) | `emissions_total` | 30.6 kt | 249.1 kt | 30.6 kt | met |

**Baseline.** The Covenant of Mayors commitment and the energy input of the SD model state −40 % by 2030. The PAES
inventory of 2005 (202.6 kt) leaves out industry, so the target is applied against the model's total CO2 of 2019
(311.9 kt: fuels, the local gas CHP and grid electricity with the PNIEC factor) (register GG1).

**Net zero 2050.** It is read as the residual of the model sectors under the pathway in 2050: 30.6 kt, of which
15.1 kt is transport fuel (register GG2). Before street greening entered the pathway (decision K56) it was 33.0 kt.

## Backcast

| Solution | Levers away from 1 | 2030 | 2050 |
|---|---|---|---|
| Closest to the pathway | every lever within 0.5 % of 1 (industrial switch tempo 1.004, fleet transformation tempo 1.003) | −40.0 % | 30.5 kt |
| Least effort | fleet size 1.15 (upper bound) and tempo 1.19, industrial switch tempo 1.43, industrial efficiency 0.24, gas CHP 0.99; freight and heat pumps at 1; mobility (street greening included), building efficiency, PV, de-sealing and flood levers 0 | −40.0 % | 30.6 kt |

## Comparison with the preliminary v8 results

See `comparison_v8_slides.md`. In short, buildings, industry, fleet and grid agree with the slides. The mode shift
of the slides (16 % car passenger-km in 2050) rests on street greening, now part of the pathway with the v8 effect
(47 % in the SD model, decision K56), and on car-occupancy measures that are not in the pathway figure. The PV target is 79.9 MWp, against 250 MWp on the slides.
