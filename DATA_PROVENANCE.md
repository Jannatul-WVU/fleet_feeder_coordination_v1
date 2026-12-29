# Data provenance

| Input | Source | Used for | Terms |
|---|---|---|---|
| Distribution network, customer loads, line ratings | NREL SMART-DS, San Francisco Bay Area (SFO) 2018, five feeders on substations p13uhs4, p13uhs5, p20uhs2, p20uhs3 | Reduced to a 119-bus three-phase model (`grid.json`); full network used for the AC check | NREL SMART-DS terms (public data; cite the dataset) |
| Solar profile | NREL NSRDB typical meteorological year, Oakland | PV availability | NSRDB terms (public; cite) |
| Transit timetables and blocks | AC Transit public GTFS feeds, 2024-25 seasons | Division 4 bus blocks (`gtfs_blocks_*.json`) and transit trips | AC Transit GTFS terms of use (check before redistribution) |
| Transit bus battery and energy use | AC Transit zero-emission bus reports | 466 kWh, 2.27 kWh/mi | public reports |
| School bus fleet, chargers, service, V2G allowance | Zum / Oakland Unified press releases and reports | 74 bidirectional buses, 2.7 MW, 50 kWh/day | public |
| Truck depot | WattEV Port of Oakland depot (opened Nov. 2026) | 25 x 240 kW | public |
| Public truck site | Forum Mobility (FM Coliseum, under construction) | 16 megawatt lanes, 7.5 MW | public |
| Tariff | PG&E BEV-2-P, effective 1 Mar 2026 | Energy prices, subscription and overage ($3.44/kW) | public tariff |
| **Assumed** | | | |
| School routes | two runs per day, 20-35 miles, SB 328 bell tiers | routes are not public | - |
| Truck duties and battery | two turns of 90-130 miles; 565 kWh, 2.1 kWh/mi | after NACFE Run on Less depot pattern | - |
| Division 4 charger power | 150 kW per bus | common depot DC rating | - |
| Operating rules | usual floor 15%, trip reserve 5%, critical floor 5%; fallback weights; V2G wear $0.05/kWh; charging wear $0.01/kWh; session fee $0.50; empty moves $1/mile + $45/h; unused PV $0.005/kWh | varied in the paper's sensitivity analysis | - |
| Cross-operator site access | transit buses at WattEV; trucks at FM Coliseum (F2, F3 only) | assumption of the F2/F3 cases | - |

Full references are in the paper's bibliography.
