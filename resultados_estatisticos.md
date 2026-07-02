# C5 — Inferência estatística (n=729 cenários, k=4 dispositivos, fatorial 3^6)

## Descritivas por dispositivo (mediana [IQR], média)
| Métrica | Dispositivo | Mediana | IQR (Q1–Q3) | Média |
|---|---|---|---|---|
| TA (allowed_rate) | DISP1 | 41.2% | 21.4–83.9% | 49.6% |
| TA (allowed_rate) | DISP2 | 40.0% | 21.4–50.0% | 34.6% |
| TA (allowed_rate) | DISP3 | 15.7% | 3.1–68.0% | 34.2% |
| TA (allowed_rate) | DISP4 | 33.4% | 13.6–69.6% | 42.7% |
| TR (response_rate) | DISP1 | 41.2% | 21.4–83.9% | 49.6% |
| TR (response_rate) | DISP2 | 55.6% | 28.0–100.0% | 60.1% |
| TR (response_rate) | DISP3 | 82.8% | 43.1–100.0% | 71.9% |
| TR (response_rate) | DISP4 | 61.3% | 32.1–100.0% | 62.3% |

## Friedman — TA (allowed_rate)
- χ²(3) = 880.3, p = 1.67e-190, **Kendall's W = 0.403** (n=729)
- Ranking médio (1=melhor): DISP1 1.47, DISP2 2.58, DISP3 3.37, DISP4 2.58

**Post-hoc TA (allowed_rate)** (Δmediana = linha − coluna; r = rank-biserial pareado)
| Par | Δmediana | r (efeito) | Wilcoxon p (Holm) | Nemenyi p |
|---|---|---|---|---|
| DISP1 vs DISP2 | +1.2 pp | +0.638 | 7.49e-50 | 0.000 |
| DISP1 vs DISP3 | +25.5 pp | +0.999 | 3.97e-102 | 0.000 |
| DISP1 vs DISP4 | +7.8 pp | +0.888 | 6.65e-81 | 0.000 |
| DISP2 vs DISP3 | +24.3 pp | +0.123 | 4.10e-03 | 0.000 |
| DISP2 vs DISP4 | +6.6 pp | -0.207 | 2.54e-06 | 1.000 |
| DISP3 vs DISP4 | -17.7 pp | -1.000 | 6.85e-65 | 0.000 |

## Friedman — TR (response_rate)
- χ²(3) = 1407.8, p = 5.88e-305, **Kendall's W = 0.644** (n=729)
- Ranking médio (1=melhor): DISP1 3.70, DISP2 2.40, DISP3 1.55, DISP4 2.35

**Post-hoc TR (response_rate)** (Δmediana = linha − coluna; r = rank-biserial pareado)
| Par | Δmediana | r (efeito) | Wilcoxon p (Holm) | Nemenyi p |
|---|---|---|---|---|
| DISP1 vs DISP2 | -14.3 pp | -1.000 | 2.14e-96 | 0.000 |
| DISP1 vs DISP3 | -41.5 pp | -1.000 | 2.14e-96 | 0.000 |
| DISP1 vs DISP4 | -20.0 pp | -1.000 | 2.14e-96 | 0.000 |
| DISP2 vs DISP3 | -27.2 pp | -0.986 | 7.64e-79 | 0.000 |
| DISP2 vs DISP4 | -5.7 pp | -0.286 | 2.70e-08 | 0.901 |
| DISP3 vs DISP4 | +21.5 pp | +1.000 | 6.65e-63 | 0.000 |

## Spearman TA (allowed_rate) — fator × disponibilidade (ρ [IC95% bootstrap], p, magnitude)
| Fator | DISP1 | DISP2 | DISP3 | DISP4 |
|---|---|---|---|---|
| harvest_value | +0.49 [+0.43,+0.54]*** moderado | +0.49 [+0.44,+0.55]*** moderado | +0.34 [+0.27,+0.40]*** moderado | +0.59 [+0.54,+0.64]*** forte |
| buffer_size | +0.28 [+0.21,+0.35]*** fraco | +0.15 [+0.08,+0.22]*** fraco | +0.42 [+0.35,+0.49]*** moderado | +0.24 [+0.17,+0.31]*** fraco |
| node_idle_cost | -0.18 [-0.25,-0.11]*** fraco | -0.20 [-0.27,-0.13]*** fraco | -0.23 [-0.30,-0.16]*** fraco | -0.22 [-0.29,-0.15]*** fraco |
| node_active_cost | -0.20 [-0.27,-0.12]*** fraco | -0.15 [-0.22,-0.08]*** fraco | -0.14 [-0.21,-0.06]*** fraco | -0.23 [-0.30,-0.17]*** fraco |
| transmission_cost | -0.37 [-0.44,-0.31]*** moderado | -0.39 [-0.46,-0.33]*** moderado | -0.38 [-0.44,-0.31]*** moderado | -0.36 [-0.43,-0.30]*** moderado |
| request_interval | +0.60 [+0.55,+0.65]*** forte | +0.60 [+0.55,+0.65]*** forte | +0.56 [+0.51,+0.61]*** forte | +0.48 [+0.42,+0.54]*** moderado |

## Spearman TR (response_rate) — fator × disponibilidade (ρ [IC95% bootstrap], p, magnitude)
| Fator | DISP1 | DISP2 | DISP3 | DISP4 |
|---|---|---|---|---|
| harvest_value | +0.49 [+0.43,+0.54]*** moderado | +0.44 [+0.37,+0.49]*** moderado | +0.49 [+0.43,+0.54]*** moderado | +0.35 [+0.29,+0.42]*** moderado |
| buffer_size | +0.28 [+0.21,+0.34]*** fraco | +0.28 [+0.21,+0.34]*** fraco | +0.13 [+0.06,+0.20]*** fraco | +0.22 [+0.15,+0.29]*** fraco |
| node_idle_cost | -0.18 [-0.25,-0.11]*** fraco | -0.20 [-0.27,-0.13]*** fraco | -0.29 [-0.35,-0.22]*** fraco | -0.20 [-0.27,-0.13]*** fraco |
| node_active_cost | -0.20 [-0.27,-0.13]*** fraco | -0.14 [-0.21,-0.07]*** fraco | -0.02 [-0.09,+0.05] desprezível | -0.06 [-0.13,+0.01] desprezível |
| transmission_cost | -0.37 [-0.44,-0.31]*** moderado | -0.37 [-0.43,-0.31]*** moderado | -0.37 [-0.44,-0.31]*** moderado | -0.41 [-0.47,-0.35]*** moderado |
| request_interval | +0.60 [+0.55,+0.65]*** forte | +0.62 [+0.57,+0.67]*** forte | +0.57 [+0.52,+0.62]*** forte | +0.68 [+0.64,+0.72]*** forte |

Significância: * p<.05  ** p<.01  *** p<.001 (sem estrela: n.s.). IC bootstrap 5000 reamostragens.
Spearman aqui = **análise de sensibilidade sobre a grade fatorial 3^6**, não inferência populacional.