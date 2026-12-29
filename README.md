# Coordinating heterogeneous electric fleets on shared distribution feeders

Data, results and figure scripts for the paper

> J. Adan and A. K. Srivastava, "Coordinating Heterogeneous Electric Fleets on Shared Power Distribution Feeders Considering Economic and Resilience Value," submitted to *Discover Energy* (Revision 1, December 2026).

The paper schedules charging and vehicle-to-grid (V2G) export for different fleet operators that share several feeders under multiple substations. The case study includes transit buses, school buses and drayage trucks sharing five feeders on four substations in East Oakland, California, with a mixed-integer linear program on a three-phase network and a subscription tariff. It evaluates the economic value of coordination over a billing month and its resilience value on strained days.

**Code availability.** The model code (MILP, end-of-day energy method, fallback, rescue search, certificate, AC check) will be released in this repository on publication and archived on Zenodo with a DOI. Until then it is available to the editor and reviewers on request from the corresponding author.

## Contents

| Folder | What it holds |
|---|---|
| `data/cases/` | Case files of the eight day types (`case_<date>_d4-<n>.json`: network, loads, PV, fleets, trips, sites, tariff), their build reports, the reduced 119-bus network (`grid.json`, `grid_loads.npz`) and the transit blocks derived from AC Transit GTFS (`gtfs_blocks_<date>.json`). `d4-25` is the base fleet, `d4-50` the growth case. |
| `results/paper/` | Results of the submitted paper: one row per run (`summary_all_runs.csv`), the paper's tables and numbers, end-of-day energy bands and floors (`CYC/`), rescue searches (`RESCUE/`). |
| `results/revision/` | Results added in Revision 1, one folder per work package: `WP1_ac_validation` (OpenDSS AC power flow), `WP2_billing` (October 2018 month, benchmarks M1/M2, billing horizon), `WP3_forecast` (forecast-error replays), `WP4_sensitivity` (parameters, ramp limit, charging taper), `WP5_resilience` (rescue by export rating, two-day chains, N-1 floor), `WP6_allocation` (coalitions and Shapley split), `WP7_scaling` (scaling study and run times). |
| `figures/` | The figures of the revised manuscript (PDF). |
| `scripts/` | `make_rev1_figures.py`: redraws the figures and tables added in Revision 1 from `results/revision/` (Python 3.11, numpy, pandas, matplotlib). |

```
python scripts/make_rev1_figures.py          # all; or: month split rescue forecast
```
Outputs go to `figures_out/`.

## Data sources
See [`DATA_PROVENANCE.md`](DATA_PROVENANCE.md) for every input, its source and licence, and what was assumed.

## Licence
Scripts: MIT (`LICENSE`). Data and results produced in this work: CC BY 4.0 (`LICENSE-DATA`). Third-party inputs keep their own terms (see `DATA_PROVENANCE.md`).

## Citation
See `CITATION.cff`. Please cite the paper once published.

## Contact
Jannatul Adan (corresponding author), West Virginia University, jannatuladan0421@gmail.com
