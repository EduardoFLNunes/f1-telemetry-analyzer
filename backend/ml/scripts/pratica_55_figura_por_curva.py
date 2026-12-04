"""Pedido 55: a figura da monografia com a diferenca por curva, a sessao com o sistema menos a sem retorno.

Para cada uma das 14 curvas, a mediana da perda contra a volta do modelo na pratica menos a
da linha de base 1 (negativo = ganho na pratica), com o intervalo de 95% do bootstrap
(semente 55, 10.000 reamostragens). As curvas instruidas pelo engenheiro (ADR 0035, item 6)
e as de controle tem cores diferentes; a Juncao, a curva de foco, fica destacada. Os
intervalos que passam da escala terminam numa seta, com o valor escrito.

No estilo das figuras do historico: PNG de 300 dpi, Times New Roman, em portugues, virgula
decimal e sem titulo.

Uso:
  python -I pratica_55_figura_por_curva.py <pratica.json> <nomes_das_curvas.json> <png de saida>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402

INSTRUIDA, CONTROLE = "#00b894", "#257de0"      # o verde do engenheiro e o azul de "sem ferramenta"
TEXTO, GRADE = "#222222", "#d9d9d9"
LIMITE = 1.6                                    # a escala do eixo X, em segundos, para cada lado

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman"], "font.size": 10,
    "axes.edgecolor": "#555555", "axes.linewidth": 0.6, "xtick.color": TEXTO, "ytick.color": TEXTO,
    "axes.labelcolor": TEXTO, "savefig.dpi": 300,
})


def virgula(v, casas=1):
    return f"{v:+.{casas}f}".replace(".", ",").replace("-", "−")


def main():
    dados = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    nomes = {c["trecho"]: c["nome"] for c in json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))["curvas"]}
    curvas = dados["principal_toda_a_pratica"]["por_curva"]
    fig, ax = plt.subplots(figsize=(16 / 2.54, 12 / 2.54))
    ys = list(range(len(curvas)))[::-1]          # C01 em cima
    rotulos = []
    for y, c in zip(ys, curvas):
        cod = c["curva"][:3]
        foco = cod == "C12"
        cor = INSTRUIDA if c["instruida"] else CONTROLE
        dif = -c["diferenca_s"]                  # pratica menos linha de base: negativo = ganho
        lo, hi = -c["ic95_s"][1], -c["ic95_s"][0]
        if foco:
            ax.axhspan(y - 0.5, y + 0.5, color="#f1f1f1", zorder=0)
        ax.barh(y, dif, height=0.62, color=cor, edgecolor="#222222" if foco else "white",
                linewidth=1.4 if foco else 0.8, zorder=2)
        a, b = max(lo, -LIMITE), min(hi, LIMITE)
        ax.plot([a, b], [y, y], color="#444444", lw=0.9, zorder=3)
        for valor, cortado, lado in ((lo, lo < -LIMITE, -1), (hi, hi > LIMITE, 1)):
            if cortado:
                ax.annotate("", xy=(lado * LIMITE, y), xytext=(lado * (LIMITE - 0.18), y),
                            arrowprops=dict(arrowstyle="->", color="#444444", lw=0.9), zorder=3)
                ax.text(lado * (LIMITE - 0.02), y + 0.22, virgula(valor), ha="right" if lado > 0 else "left",
                        va="bottom", fontsize=6.5, color="#555555")
            else:
                ax.plot([valor, valor], [y - 0.13, y + 0.13], color="#444444", lw=0.9, zorder=3)
        nome = nomes.get(cod) or "sem nome"
        rotulos.append(f"{cod} {nome}" + (" (foco)" if foco else ""))
    ax.axvline(0, color="#555555", lw=0.8, zorder=1)
    ax.set_yticks(ys)
    ax.set_yticklabels(rotulos, fontsize=8.5)
    for t, c in zip(ax.get_yticklabels(), curvas):
        if c["curva"].startswith("C12"):
            t.set_fontweight("bold")
    ax.set_xlim(-LIMITE, LIMITE)
    ax.set_ylim(-0.6, len(curvas) - 0.4)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _p: f"{v:.1f}".replace(".", ",").replace("-", "−")))
    ax.set_xlabel("Com o sistema menos sem o retorno, mediana da perda na curva (s)\nnegativo = mais rápido com o sistema")
    ax.grid(axis="x", color=GRADE, lw=0.5)
    ax.set_axisbelow(True)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    alcas = [Patch(facecolor=INSTRUIDA, label="Curva instruída pelo engenheiro (fala ou bipe)"),
             Patch(facecolor=CONTROLE, label="Curva de controle (sem instrução)"),
             Patch(facecolor=INSTRUIDA, edgecolor="#222222", linewidth=1.4, label="Junção, a curva de foco"),
             plt.Line2D([], [], color="#444444", lw=0.9, label="Intervalo de 95% (bootstrap)")]
    fig.legend(handles=alcas, loc="lower center", ncol=2, frameon=False, fontsize=8, bbox_to_anchor=(0.5, 0.0))
    fig.tight_layout(rect=(0, 0.1, 1, 1))
    fig.savefig(sys.argv[3], dpi=300)
    print("figura gravada em", sys.argv[3])


if __name__ == "__main__":
    main()
