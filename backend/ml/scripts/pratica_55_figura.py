"""Pedido 55: a figura da monografia com as duas sessoes de 03/12 (sem o retorno do sistema e com o sistema).

Cada volta completa e um ponto: as limpas cheias, as com rodada vazadas (as acima do eixo
ficam numa faixa no topo, com o tempo escrito). A linha de cada sessao e a mediana das
limpas. PNG de 300 dpi, Times New Roman, em portugues, virgula decimal e sem titulo.

Uso:
  python -I pratica_55_figura.py <pratica.json> <png de saida>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402

SEM, COM = "#257de0", "#00b894"      # as cores das figuras do historico (sem ferramenta, engenheiro)
TEXTO, GRADE = "#222222", "#d9d9d9"
TOPO = 101.0                          # acima disto, a volta vai para a faixa do topo

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman"], "font.size": 10,
    "axes.edgecolor": "#555555", "axes.linewidth": 0.6, "xtick.color": TEXTO, "ytick.color": TEXTO,
    "axes.labelcolor": TEXTO, "savefig.dpi": 300,
})


def m_ss(s, casas=3):
    m = int(s // 60)
    return f"{m}:{s - 60 * m:0{3 + casas}.{casas}f}".replace(".", ",")


def main():
    d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    fases = [
        ("Sem o retorno do sistema\n(só o jogo, garoa)", SEM,
         [v for v in d["voltas"]["linha_de_base"] if v["completa"]]),
        ("Com o sistema\n(rádio, minimapa e engenheiro, pista seca)", COM,
         [v for v in d["voltas"]["pratica"] if v["completa"] and not v.get("fora_pelo_piloto")]),
    ]
    fig, ax = plt.subplots(figsize=(16 / 2.54, 10 / 2.54))
    for x, (rotulo, cor, voltas) in enumerate(fases):
        limpas = [v["tempo_s"] for v in voltas if v["limpa"]]
        med = float(np.median(limpas))
        ax.plot([x - 0.28, x + 0.28], [med, med], color=cor, lw=2.0, zorder=2)
        ax.text(x + 0.31, med, f"mediana das limpas\n{m_ss(med)}", va="center", ha="left", fontsize=8, color=TEXTO)
        acima = 0
        for i, v in enumerate(sorted(voltas, key=lambda v: v["tempo_s"])):
            t = v["tempo_s"]
            dx = (-0.12, 0.0, 0.12, -0.06, 0.06)[i % 5]   # deslocamento fixo, para as voltas parecidas nao se cobrirem
            if t > TOPO:
                y = TOPO + 0.9 + 0.75 * acima
                acima += 1
                ax.plot(x + dx, y, marker="o", ms=6, mfc="white", mec=cor, mew=1.4, ls="none", zorder=3)
                ax.text(x + dx + 0.06, y, m_ss(t, 1), va="center", ha="left", fontsize=7, color="#555555")
            else:
                cheio = v["limpa"]
                ax.plot(x + dx, t, marker="o", ms=6.5, color=cor if cheio else "white", mec=cor if not cheio else "white",
                        mew=1.4 if not cheio else 0.8, ls="none", zorder=4)
        ax.text(x, 85.75, f"{len(limpas)} limpas de {len(voltas)} completas", ha="center", va="top", fontsize=8,
                color=TEXTO)
    ax.axhline(TOPO + 0.4, color="#9a9a9a", lw=0.6, ls=":")
    ax.text(-0.45, TOPO + 0.55, "acima de 1:41", fontsize=7, color="#555555", va="bottom")
    ax.set_xlim(-0.5, 1.75)
    ax.set_ylim(85.0, TOPO + 0.9 + 0.75 * 5)
    ax.set_xticks([0, 1])
    ax.set_xticklabels([f[0] for f in fases])
    yt = np.arange(86, TOPO + 0.1, 2)
    ax.set_yticks(yt)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _p: f"{int(v // 60)}:{int(round(v % 60)):02d}"))
    ax.set_ylabel("Tempo de volta (M:SS)")
    ax.grid(axis="y", color=GRADE, lw=0.5)
    ax.set_axisbelow(True)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    alcas = [Line2D([], [], marker="o", ls="none", color="#555555", mec="white", ms=6.5),
             Line2D([], [], marker="o", ls="none", mfc="white", mec="#555555", ms=6)]
    fig.legend(alcas, ["Volta limpa", "Volta com rodada"], loc="lower center", ncol=2, frameon=False, fontsize=8,
               bbox_to_anchor=(0.5, 0.0))
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    fig.savefig(sys.argv[2], dpi=300)
    print("figura gravada em", sys.argv[2])


if __name__ == "__main__":
    main()
