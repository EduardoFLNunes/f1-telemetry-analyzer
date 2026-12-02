"""Pedido 53, Parte F: as tres figuras da monografia (PNG, 300 dpi, fonte serifada, sem titulo) e o _numeros.json."""

import json
import sys
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BACKEND))
import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from sklearn.decomposition import PCA  # noqa: E402

from matplotlib.ticker import FuncFormatter  # noqa: E402

from ml.modelo2 import agrupamento as ag  # noqa: E402

VIRGULA = FuncFormatter(lambda x, _pos: (f"{x:g}").replace(".", ",").replace("-", "−"))


def _virgula_nos_eixos(ax):
    ax.xaxis.set_major_formatter(VIRGULA)
    ax.yaxis.set_major_formatter(VIRGULA)

REPO = BACKEND.parent
OUT = REPO / "data" / "ml" / "biblioteca_estilos"
IMG = REPO / "docs" / "monografia" / "imagens"
NUM = REPO / "docs" / "handoff" / "2026-11-28_53_biblioteca-de-estilos_numeros.json"

plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"], "font.size": 9,
                     "axes.titlesize": 9, "axes.labelsize": 9, "legend.fontsize": 8, "savefig.dpi": 300})
NL = chr(10)
ROTULO = {"lenta|r50-150": "lenta," + NL + "raio de 50 a 150 m", "lenta|r<50": "lenta," + NL + "raio abaixo de 50 m",
          "media|r50-150": "média," + NL + "raio de 50 a 150 m", "media|r>150": "média," + NL + "raio acima de 150 m",
          "media|r<50": "média," + NL + "raio abaixo de 50 m", "rapida|r50-150": "rápida," + NL + "raio de 50 a 150 m"}
NIVEL_COR = {"profissional": "#1b9e77", "especialista": "#7570b3", "casual": "#d95f02", "iniciante": "#e7298a"}
GRUPO_COR = ["#4477aa", "#ee6677", "#228833", "#ccbb44", "#66ccee", "#aa3377"]


def virgula(x, casas=2):
    return f"{x:.{casas}f}".replace(".", ",")


def main():
    IMG.mkdir(parents=True, exist_ok=True)
    R = [t for t in json.loads((OUT / "agrupamentos.json").read_text(encoding="utf-8")) if t["situacao"] == "agrupado"]
    E = json.loads((OUT / "parte_e.json").read_text(encoding="utf-8"))
    pz = pd.read_parquet(OUT / "passagens_z.parquet")
    vec = json.loads((OUT / "vetores.json").read_text())
    numeros = {"fig_4_estilo_silhueta": {}, "fig_4_estilo_grupos": {}, "fig_4_estilo_perfil": {}}

    # 1. a silhueta por k e por metodo
    fig, axes = plt.subplots(1, len(R), figsize=(7.0, 2.9), sharey=True)
    for ax, t in zip(axes, R):
        km = {r["k"]: r["silhueta"] for r in t["resultados"] if r["metodo"] == "kmeans"}
        full = {g["k"]: g["silhueta"] for g in t["gmm_todas"] if g["covariancia"] == "full"}
        diag = {g["k"]: g["silhueta"] for g in t["gmm_todas"] if g["covariancia"] == "diag"}
        acc = [(r["k"], r["silhueta"]) for r in t["resultados"] if r["veredito"] == "aceito"]
        for data, lab, mk in ((km, "k-means", "o"), (full, "mistura (completa)", "s"), (diag, "mistura (diagonal)", "^")):
            ks = sorted(data)
            ax.plot(ks, [data[k] if data[k] is not None else np.nan for k in ks], marker=mk, ms=3.5, lw=1, label=lab)
        if acc:
            ax.scatter([a[0] for a in acc], [a[1] for a in acc], s=60, facecolors="none", edgecolors="k", lw=1, zorder=5,
                       label="aceito (todos os critérios)")
        ax.axhline(0.25, color="k", lw=0.8, ls="--")
        ax.set_xticks(ag.KS)
        ax.set_xlabel("k")
        ax.set_title(ROTULO[t["tipo"]], fontsize=8)
        ax.grid(alpha=0.3, lw=0.5)
        _virgula_nos_eixos(ax)
        ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _p: f"{int(x)}"))
        numeros["fig_4_estilo_silhueta"][t["tipo"]] = {"kmeans": km, "mistura_completa": full, "mistura_diagonal": diag,
                                                       "aceitos": acc, "linha": 0.25}
    axes[0].set_ylabel("silhueta média")
    handles, labels = axes[-1].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=4, frameon=False, fontsize=7.5)
    fig.tight_layout(rect=(0, 0.09, 1, 1))
    fig.savefig(IMG / "fig_4_estilo_silhueta.png")
    plt.close(fig)

    # 2. as passagens em duas dimensoes (componentes principais)
    fig, axes = plt.subplots(2, 3, figsize=(7.0, 5.2))
    axes = axes.ravel()
    for ax, t in zip(axes, R):
        tipo = t["tipo"]
        meds = vec[tipo]["medidas"]
        cols = [f"z_{m}" for m in meds]
        typed = pz[(pz.tipo == tipo) & pz.no_vetor].reset_index(drop=True)
        lib = typed[typed.forma_grupos].reset_index(drop=True)
        pca = PCA(n_components=2, random_state=ag.SEED).fit(lib[cols].to_numpy(float))
        base = lib[lib.lado == "base"]
        num = {"variancia_explicada": [float(v) for v in pca.explained_variance_ratio_], "colorido_por": None}
        if t.get("escolhido"):
            y = ag.rotulos_escolhidos(lib, meds, t["escolhido"])
            yb = y[(lib.lado == "base").to_numpy()]
            xy = pca.transform(base[cols].to_numpy(float))
            for g in sorted(set(y)):
                m = yb == g
                ax.scatter(xy[m, 0], xy[m, 1], s=3, alpha=0.5, color=GRUPO_COR[g], label=f"grupo {g}", lw=0)
            num["colorido_por"] = "grupo aceito"
            num["grupos_base"] = {str(g): int((yb == g).sum()) for g in sorted(set(y))}
        else:
            xy = pca.transform(base[cols].to_numpy(float))
            for lvl, cor in NIVEL_COR.items():
                m = (base.nivel == lvl).to_numpy()
                ax.scatter(xy[m, 0], xy[m, 1], s=3, alpha=0.5, color=cor, label=lvl, lw=0)
            num["colorido_por"] = "nível inferido pelo tempo"
            num["niveis_base"] = base.nivel.value_counts().to_dict()
        for quem, mk, cor, s in (("Eduardo", "x", "k", 8), ("IA do jogo", "^", "#cc0000", 14), ("volta do modelo", "*", "#cc0000", 60)):
            q = typed[typed.quem == quem]
            if q.empty:
                continue
            qxy = pca.transform(q[cols].to_numpy(float))
            ax.scatter(qxy[:, 0], qxy[:, 1], s=s, marker=mk, color=cor, lw=0.6, label=quem, alpha=0.6 if quem == "Eduardo" else 1)
            num[quem] = {"passagens": int(len(q)), "centro_pc": [float(v) for v in qxy.mean(axis=0)]}
        ax.set_title(ROTULO[tipo], fontsize=8)
        ax.set_xlabel(f"CP1 ({virgula(100 * pca.explained_variance_ratio_[0], 0)}%)")
        ax.set_ylabel(f"CP2 ({virgula(100 * pca.explained_variance_ratio_[1], 0)}%)")
        ax.tick_params(labelsize=7)
        _virgula_nos_eixos(ax)
        numeros["fig_4_estilo_grupos"][tipo] = num
    from matplotlib.lines import Line2D
    legenda = [Line2D([], [], ls="", marker="o", ms=4, color=GRUPO_COR[g], label=f"grupo {g} (base)") for g in range(3)]
    legenda += [Line2D([], [], ls="", marker="o", ms=4, color=c, label=f"{n} (base)") for n, c in NIVEL_COR.items()]
    legenda += [Line2D([], [], ls="", marker="x", ms=5, color="k", label="minhas passagens"),
                Line2D([], [], ls="", marker="^", ms=5, color="#cc0000", label="IA do jogo"),
                Line2D([], [], ls="", marker="*", ms=9, color="#cc0000", label="volta do modelo")]
    for ax in axes[len(R):]:
        ax.axis("off")
        ax.legend(handles=legenda, loc="upper left", bbox_to_anchor=(0.0, 1.12), frameon=False, fontsize=6.5, labelspacing=0.35)
        ax.text(0.0, -0.12, "Cor por grupo nos tipos com agrupamento\naceito; pelo nível inferido pelo tempo\nnos demais. IA e volta do modelo: pedais\ndo controlador da IA, só posicionadas.",
                fontsize=6.5, va="bottom", transform=ax.transAxes)
    fig.tight_layout()
    fig.savefig(IMG / "fig_4_estilo_grupos.png")
    plt.close(fig)

    # 3. o meu perfil (as curvas rapidas, a C14), com a IA e a volta do modelo
    tipo = "rapida|r50-150"
    e = E["biblioteca"][tipo]
    mp = e["meu_perfil"]
    grupos = [str(g) for g in e["grupos"]]
    barras = [("minhas\n(todas)", mp["todas"], mp["passagens"] - mp["nao_conclusivas"])]
    for s, prof in mp["por_sessao"].items():
        barras.append((f"sessão\n{s}", {g: prof[g] for g in grupos}, prof["passagens"]))
    for quem in ("IA do jogo", "volta do modelo"):
        barras.append((quem.replace(" do ", "\ndo "), e[quem]["todas"], e[quem]["passagens"] - e[quem]["nao_conclusivas"]))
    fig, ax = plt.subplots(figsize=(5.2, 2.6))
    bottom = np.zeros(len(barras))
    for g in grupos:
        vals = np.array([b[1].get(g, 0.0) for b in barras])
        ax.bar(range(len(barras)), vals, bottom=bottom, color=GRUPO_COR[int(g)], label=f"grupo {g}", width=0.6)
        bottom += vals
    for i, b in enumerate(barras):
        ax.text(i, 1.02, f"n = {b[2]}", ha="center", fontsize=7)
    ax.set_xticks(range(len(barras)))
    ax.set_xticklabels([b[0] for b in barras], fontsize=7)
    ax.set_ylim(0, 1.12)
    ax.set_ylabel("proporção das passagens")
    ax.yaxis.set_major_formatter(VIRGULA)
    ax.legend(loc="upper left", bbox_to_anchor=(1.0, 1.0), frameon=False)
    fig.tight_layout()
    fig.savefig(IMG / "fig_4_estilo_perfil.png")
    plt.close(fig)
    numeros["fig_4_estilo_perfil"] = {"tipo": tipo, "barras": [{"rotulo": b[0].replace("\n", " "), "proporcoes": b[1], "n": b[2]} for b in barras],
                                      "estabilidade": mp["estabilidade"], "fracao_nao_conclusiva_minha": mp["fracao_nao_conclusiva"]}
    NUM.write_text(json.dumps({"figuras": numeros}, indent=1, ensure_ascii=False, default=float), encoding="utf-8")
    print("figuras ok")


if __name__ == "__main__":
    main()
