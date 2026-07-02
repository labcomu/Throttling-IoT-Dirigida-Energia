import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

CSV_PATH = "resultadosObtidos.csv"
OUT_PATH = "figures/fig_disponibilidade_geral.svg"

DEVICES  = ["DISP1", "DISP2", "DISP3", "DISP4"]

# Grayscale + hatch — legível em P&B e para daltônicos
FILLS   = ["#ffffff", "#cccccc", "#888888", "#333333"]
HATCHES = ["",        "///",     "...",     "xxx"    ]
MCOLORS = ["#000000", "#000000", "#ffffff", "#ffffff"]

REFS = [25, 50, 75]  # linhas de referência em %

df = pd.read_csv(CSV_PATH)

# Largura de uma coluna IEEEtran ≈ 3.5 pol; altura compacta
fig, axes = plt.subplots(1, 2, figsize=(3.5, 2.8), sharey=True)

metrics = [
    ("allowed_rate",  "Taxa de Atendimento (TA)"),
    ("response_rate", "Taxa de Resposta (TR)"),
]

for ax, (col, title) in zip(axes, metrics):
    data = [df.loc[df["node"] == d, col].values * 100 for d in DEVICES]

    bp = ax.boxplot(
        data,
        tick_labels=DEVICES,
        patch_artist=True,
        medianprops=dict(linewidth=1.5),
        whiskerprops=dict(linewidth=0.9),
        capprops=dict(linewidth=0.9),
        flierprops=dict(marker="o", markersize=2, linestyle="none",
                        markeredgewidth=0.6, alpha=0.5),
        widths=0.5,
    )

    for patch, fill, hatch, mc in zip(bp["boxes"], FILLS, HATCHES, MCOLORS):
        patch.set_facecolor(fill)
        patch.set_hatch(hatch)
        patch.set_linewidth(0.8)

    for median, mc in zip(bp["medians"], MCOLORS):
        median.set_color(mc)

    # Linhas de referência nos marcos 25 / 50 / 75 %
    for ref in REFS:
        ax.axhline(ref, color="#555555", linewidth=0.6,
                   linestyle="--", zorder=0)

    ax.set_title(title, fontsize=7.5, pad=4, wrap=True)
    ax.set_ylim(-2, 105)
    ax.yaxis.set_major_locator(mticker.MultipleLocator(25))
    ax.yaxis.set_major_formatter(mticker.FormatStrFormatter("%g%%"))
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(axis="both", labelsize=7)

axes[0].set_ylabel("")
axes[1].set_ylabel("")

fig.tight_layout(pad=0.8, w_pad=0.4)
fig.savefig(OUT_PATH, format="svg", bbox_inches="tight")
print(f"Figura salva em {OUT_PATH}")
