# Companion Data — "Availability Beyond Execution: Response-Oriented Throttling in Energy-Driven IoT"

Experimental **results** and **statistical analysis** for the paper. The NS-3
simulation source is not included: the device dynamics are fully specified by the
formal model in the paper (Section ⟨X⟩), and the data below reproduce every
statistic and figure reported.

## Contents
- `resultadosObtidos.csv` — one row per (scenario, device); outcome metrics.
- `analysis_stats.py` — Friedman, Kendall's W, Wilcoxon (Holm), rank-biserial (paper Sec. 4.5).
- `spearman_check.py` — Spearman sensitivity table (Sec. 4.6).
- `gen_boxplot_disponibilidade.py` — Figure 1 (TA/TR distributions).
- `gen_heatmap_correlacoes.py` — Figure 2 (Spearman heatmap).
- `gen_intervalo_cenarios.py` — Figure 3 (availability vs. request interval).
- `figures/` — output directory for the generated figures.

## Experimental design
- 4 devices: DISP1 (no throttling, baseline), DISP2 (fixed threshold),
  DISP3 (adaptive, observes the reserve), DISP4 (adaptive, observes reserve + harvesting).
- 729 scenarios = full factorial 3^6 over 6 variables (3 levels each), deterministic:
  periodic arrivals over a fixed 600 s horizon (one reproducible result per scenario).

## Data dictionary (`resultadosObtidos.csv`)
| column | meaning | values |
|---|---|---|
| `harvest_value` | harvested energy per cycle (J) | 5 / 10 / 20 |
| `buffer_size` | storage capacity (J) | 300 / 1200 / 4800 |
| `node_idle_cost` | idle consumption per cycle (J) | 0.05 / 0.6 / 1.2 |
| `node_active_cost` | active (execution) consumption (J) | 0.15 / 0.9 / 1.5 |
| `transmission_cost` | cost per transmitted response/denial (J) | 0.2 / 1.1 / 1.4 |
| `request_interval` | spacing between requests (s) | 0.05 / 0.10 / 0.20 |
| `node` | device / strategy | DISP1…DISP4 |
| `requests_total` | total requests in the run (= 600 s / request_interval) | 3000 / 6000 / 12000 |
| `requests_allowed` | requests executed | integer |
| `requests_throttled` | requests denied **with** notification | integer |
| `requests_unavailable` | requests lost while Depleted (no response) | integer |
| `allowed_rate` (TA) | requests_allowed / requests_total | fraction 0–1 |
| `response_rate` (TR) | (requests_allowed + requests_throttled) / requests_total | fraction 0–1 |

Row-by-row identities:
`requests_total = requests_allowed + requests_throttled + requests_unavailable`.
Rates are fractions in [0, 1]; the paper reports them as percentages (×100).

## Reproducing
```
pip install pandas numpy scipy matplotlib

python analysis_stats.py                # Sec. 4.5 statistics
python spearman_check.py                # Sec. 4.6 correlations
python gen_boxplot_disponibilidade.py   # Figure 1  -> figures/
python gen_heatmap_correlacoes.py       # Figure 2  -> figures/
python gen_intervalo_cenarios.py        # Figure 3  -> figures/
```

## Scope
Analysis of the reported results is fully reproducible from this repository. The
simulator source is not part of this release; the paper's formal model specifies
the device dynamics.

## License
⟨CC BY 4.0 for data, MIT for scripts⟩
