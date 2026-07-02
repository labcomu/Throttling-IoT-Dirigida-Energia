import pandas as pd
import matplotlib.pyplot as plt

CSV_PATH = "resultadosObtidos.csv"
OUT_PATH = "figures/fig_intervalo_cenarios.svg"

df = pd.read_csv(CSV_PATH)

H, B = 10.0, 1200.0  # fixacao intermediaria (ponto neutro)
INTERVALS = [0.05, 0.10, 0.20]

SCENARIOS = [
    ("Pessimista",  (1.2, 1.5, 1.4)),
    ("Equilibrado", (0.6, 0.9, 1.1)),
    ("Otimista",    (0.05, 0.15, 0.2)),
]

# estilo por sistema: amarrado a linha/marcador para acessibilidade
STYLE = {
    "DISP1": dict(color="black", ls="-",  marker="o", mfc="black"),
    "DISP2": dict(color="0.45",  ls="--", marker="s", mfc="0.45"),
    "DISP3": dict(color="black", ls=":",  marker="^", mfc="white"),
    "DISP4": dict(color="0.45",  ls="-.", marker="D", mfc="white"),
}
DEVICES = ["DISP1", "DISP2", "DISP3", "DISP4"]


def series(ic, ac, tc, dev, metric):
    base = df[(df.node_idle_cost == ic) & (df.node_active_cost == ac) &
              (df.transmission_cost == tc) & (df.harvest_value == H) &
              (df.buffer_size == B) & (df.node == dev)]
    return [base[base.request_interval == it].iloc[0][metric] * 100
            for it in INTERVALS]


# duas colunas no topo: 2 linhas (TA / TR) x 3 colunas (cenarios)
fig, axes = plt.subplots(2, 3, figsize=(7.0, 3.8), sharex=True, sharey=True)

xpos = range(len(INTERVALS))
xlabels = [f"{i:.2f}".replace(".", ",") for i in INTERVALS]
metrics = [("allowed_rate", "TA"), ("response_rate", "TR")]

for row, (mcol, mname) in enumerate(metrics):
    for col, (sname, (ic, ac, tc)) in enumerate(SCENARIOS):
        ax = axes[row, col]
        for dev in DEVICES:
            st = STYLE[dev]
            ax.plot(xpos, series(ic, ac, tc, dev, mcol), color=st["color"],
                    linestyle=st["ls"], marker=st["marker"], markerfacecolor=st["mfc"],
                    markeredgecolor=st["color"], markersize=5, linewidth=1.3, label=dev)
        ax.set_ylim(-5, 105)
        ax.set_yticks([0, 25, 50, 75, 100])
        ax.set_xticks(list(xpos))
        ax.set_xticklabels(xlabels, fontsize=8)
        ax.grid(True, axis="y", linestyle=":", linewidth=0.5, color="0.8")
        ax.tick_params(labelsize=8)
        if row == 0:
            ax.set_title(sname, fontsize=9.5)
        if col == 0:
            ax.set_ylabel(f"{mname} (\\%)", fontsize=9)
        if row == 1:
            ax.set_xlabel("request interval (s)", fontsize=8.5)

handles, labels = axes[0, 0].get_legend_handles_labels()
fig.legend(handles, labels, loc="lower center", ncol=4, fontsize=9,
           frameon=False, bbox_to_anchor=(0.5, -0.04))

fig.tight_layout(rect=[0, 0.04, 1, 1])
fig.savefig(OUT_PATH, format="svg", bbox_inches="tight")
print(f"Figura salva em {OUT_PATH}")
