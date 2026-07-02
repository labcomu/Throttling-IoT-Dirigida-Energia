"""
Reproduz as estatisticas da Secao 4.5 do artigo a partir do CSV de resultados:
  - descritivas por dispositivo (mediana, IQR, media);
  - teste de Friedman + W de Kendall;
  - comparacoes pareadas (Wilcoxon com correcao de Holm) + tamanho de efeito
    rank-biserial;
para TA (allowed_rate) e TR (response_rate).

Uso: python analysis_stats.py
Requisitos: pandas, numpy, scipy.
"""
import itertools
import numpy as np
import pandas as pd
from scipy.stats import friedmanchisquare, wilcoxon

CSV = "resultadosObtidos.csv"
DEVICES = ["DISP1", "DISP2", "DISP3", "DISP4"]
FACTORS = ["harvest_value", "buffer_size", "node_idle_cost",
           "node_active_cost", "transmission_cost", "request_interval"]
METRICS = [("allowed_rate", "TA"), ("response_rate", "TR")]

df = pd.read_csv(CSV)
df = df[df["node"].isin(DEVICES)].copy()


def paired_matrix(metric):
    """Cenario (6 fatores) nas linhas, dispositivos nas colunas."""
    wide = df.pivot_table(index=FACTORS, columns="node", values=metric)
    return wide.dropna()[DEVICES]


def holm(pvals):
    """Correcao de Holm-Bonferroni; devolve p ajustados na ordem original."""
    pvals = np.asarray(pvals, dtype=float)
    m = len(pvals)
    order = np.argsort(pvals)
    adj = np.empty(m)
    running = 0.0
    for rank, idx in enumerate(order):
        running = max(running, (m - rank) * pvals[idx])
        adj[idx] = min(running, 1.0)
    return adj


def rank_biserial(x, y):
    """r_rb pareado (Wilcoxon): (T+ - T-) / (T+ + T-), ignorando empates."""
    d = np.asarray(x) - np.asarray(y)
    d = d[d != 0]
    if d.size == 0:
        return 0.0
    ranks = pd.Series(np.abs(d)).rank().to_numpy()
    tpos = ranks[d > 0].sum()
    tneg = ranks[d < 0].sum()
    return (tpos - tneg) / (tpos + tneg)


for metric, mname in METRICS:
    print(f"\n================  {mname}  ({metric})  ================")

    print(f"\n{'Dispositivo':<11} {'Mediana':>8} {'Q1':>8} {'Q3':>8} {'Media':>8}")
    for d in DEVICES:
        s = df.loc[df.node == d, metric] * 100
        print(f"{d:<11} {s.median():8.1f} {s.quantile(.25):8.1f} "
              f"{s.quantile(.75):8.1f} {s.mean():8.1f}")

    wide = paired_matrix(metric)
    n, k = wide.shape
    chi2, p = friedmanchisquare(*[wide[d].to_numpy() for d in DEVICES])
    W = chi2 / (n * (k - 1))
    print(f"\nFriedman: chi2({k-1}) = {chi2:.1f}, p = {p:.2e}, "
          f"W de Kendall = {W:.3f}  (n = {n})")

    pairs = list(itertools.combinations(DEVICES, 2))
    raw_p, effects, dmed = [], [], []
    for a, b in pairs:
        x, y = wide[a].to_numpy(), wide[b].to_numpy()
        try:
            _, pw = wilcoxon(x, y)
        except ValueError:      # todos os pares iguais
            pw = 1.0
        raw_p.append(pw)
        effects.append(rank_biserial(x, y))
        dmed.append((np.median(x) - np.median(y)) * 100)
    adj_p = holm(raw_p)

    print(f"\n{'Par':<16} {'d_mediana':>10} {'r (rb)':>8} {'p (Holm)':>11}")
    for (a, b), dm, r, pa in zip(pairs, dmed, effects, adj_p):
        print(f"{a + ' vs ' + b:<16} {dm:>+10.1f} {r:>+8.3f} {pa:>11.2e}")
