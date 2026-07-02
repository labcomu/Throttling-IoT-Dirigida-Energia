import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import spearmanr

CSV_PATH = "resultadosObtidos.csv"
OUT_PATH = "figures/fig_correlacoes.svg"

df = pd.read_csv(CSV_PATH)

DEVICES = ["DISP1", "DISP2", "DISP3", "DISP4"]

# Ordem dos grupos: contexto energético | custos operacionais | intervalo
VARS = [
    ("harvest_value",     "harvest value"),
    ("buffer_size",       "buffer size"),
    ("node_idle_cost",    "idle cost"),
    ("node_active_cost",  "active cost"),
    ("transmission_cost", "transmission cost"),
    ("request_interval",  "request interval"),
]
GROUP_SEPS = [1.5, 4.5]   # linhas de separação entre grupos

def build_matrix(metric):
    mat = np.zeros((len(VARS), len(DEVICES)))
    for i, (col, _) in enumerate(VARS):
        for j, dev in enumerate(DEVICES):
            sub = df[df["node"] == dev]
            rs, _ = spearmanr(sub[col], sub[metric])
            mat[i, j] = rs
    return mat

ta_mat = build_matrix("allowed_rate")
tr_mat = build_matrix("response_rate")
ylabels = [label for _, label in VARS]

# Coluna única (LNCS): painéis lado a lado — largura ~6.4", altura ~3.0".
# Antes eram empilhados (2x1), o que deixava a figura alta demais para 1 coluna.
fig, axes = plt.subplots(1, 2, figsize=(6.4, 3.0))

panels = [
    (axes[0], ta_mat, "Taxa de Atendimento (TA)"),
    (axes[1], tr_mat, "Taxa de Resposta (TR)"),
]

for k, (ax, mat, title) in enumerate(panels):
    # Escala de cinza por magnitude |r_s|: branco=0, cinza escuro=forte
    im = ax.imshow(np.abs(mat), cmap="Greys", vmin=0, vmax=0.75, aspect="auto")

    # Anotações: sinal + valor; texto branco sobre fundo escuro
    for i in range(len(VARS)):
        for j in range(len(DEVICES)):
            val = mat[i, j]
            txt_color = "white" if abs(val) > 0.40 else "black"
            ax.text(j, i, f"{val:+.2f}", ha="center", va="center",
                    fontsize=7.5, color=txt_color)

    # Separadores de grupo em branco
    for sep in GROUP_SEPS:
        ax.axhline(sep, color="white", linewidth=2)

    ax.set_xticks(range(len(DEVICES)))
    ax.set_xticklabels(DEVICES, fontsize=8)
    ax.xaxis.set_ticks_position("bottom")
    ax.xaxis.set_label_position("bottom")
    # Rótulos das variáveis apenas no painel da esquerda (eixo y compartilhado)
    if k == 0:
        ax.set_yticks(range(len(VARS)))
        ax.set_yticklabels(ylabels, fontsize=8)
    else:
        ax.set_yticks([])
    ax.set_title(title, fontsize=8.5, pad=5)
    ax.tick_params(length=0)
    for spine in ax.spines.values():
        spine.set_visible(False)

fig.tight_layout(pad=0.6, w_pad=1.2)
fig.savefig(OUT_PATH, format="svg", bbox_inches="tight")
print(f"Figura salva em {OUT_PATH}")
