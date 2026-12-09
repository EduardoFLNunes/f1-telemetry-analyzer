"""Pedido 55, Parte D e estudo da consistencia: as duas figuras da monografia.

Le o JSON de `historico_55_analise.py` (o do repositorio, sem os tempos retidos) e
grava, em PNG de 300 dpi, Times New Roman, em portugues, virgula decimal e sem
titulo dentro da figura:

* `<prefixo>_evolucao.png`: a melhor volta e a mediana de cada sessao, ao longo do
  tempo, com o equipamento e a chegada de cada ferramenta ao jogo marcados no eixo
  do tempo e a volta do modelo (1:24,552) como referencia;
* `<prefixo>_consistencia.png`: a taxa de voltas limpas e as voltas na faixa por
  sessao, com as sessoes do engenheiro separadas das de antes.

Uso:
  python -I historico_55_figuras.py <json> <pasta das imagens> <prefixo>
"""
from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402

VOLTA_DO_MODELO_S = 84.551581
LINHA_128_S = 88.0
# A paleta categorica validada (dataviz, validate_palette.js: PASS; contraste com o branco
# abaixo de 3:1, por isso cada grupo tem tambem um marcador proprio e a legenda).
GRUPOS = {
    "sem ferramenta no jogo": ("#257de0", "o", "Sem ferramenta no jogo"),
    "rádio, sem engenheiro": ("#f47230", "s", "Rádio e mapas, sem o engenheiro"),
    "engenheiro": ("#00b894", "^", "Engenheiro ligado"),
    "não confirmado": ("#7a7a7a", "D", "Ferramentas não confirmadas"),
    "linha de base 1 (sem retorno)": ("#4d4d4d", "D", "Linha de base 1, sem retorno"),
}
# As sessoes do comeco de outubro cuja origem vem da anotacao do piloto, e nao do
# `isAIControlled` (decisao do Eduardo, 03/12 14h49): a mesma cor do grupo, com um
# marcador proprio na evolucao e hachura na consistencia.
ANOTADA = ("h", "Sem ferramenta, origem pela anotação do piloto")
TEXTO = "#222222"
GRADE = "#d9d9d9"

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman"], "font.size": 10,
    "axes.edgecolor": "#555555", "axes.linewidth": 0.6, "xtick.color": TEXTO, "ytick.color": TEXTO,
    "axes.labelcolor": TEXTO, "savefig.dpi": 300,
})


def m_ss(s, casas=1):
    m = int(s // 60)
    resto = s - 60 * m
    if casas == 0:
        return f"{m}:{resto:02.0f}"
    return f"{m}:{resto:0{3 + casas}.{casas}f}".replace(".", ",")


def virgula(x, _pos=None):
    return f"{x:.0f}" if abs(x - round(x)) < 1e-9 else f"{x:.1f}".replace(".", ",")


def data_da_sessao(nome, sessao):
    return datetime.fromisoformat(sessao["inicio"])


def grupo_principal(sessao):
    g = sessao["grupo"]
    if g.startswith("linha de base"):
        return g
    if "engenheiro" in g and "sem engenheiro" not in g:
        return "engenheiro"
    for chave in ("rádio, sem engenheiro", "sem ferramenta no jogo"):
        if chave in g:
            return chave
    return "não confirmado"


def anotada(sessao):
    """A maior parte das voltas que contam vem da anotacao do piloto."""
    contam = sessao.get("minhas_que_contam_no_store") or 0
    return contam > 0 and 2 * (sessao.get("que_contam_pela_anotacao") or 0) > contam


def tempo(v):
    return v if isinstance(v, (int, float)) else None


def figura_evolucao(dados, destino: Path):
    fig, ax = plt.subplots(figsize=(16 / 2.54, 11 / 2.54))
    vistos = set()
    for nome, s in sorted(dados["sessoes"].items()):
        x = data_da_sessao(nome, s)
        g = grupo_principal(s)
        cor, marcador, rotulo = GRUPOS[g]
        if anotada(s):
            g, (marcador, rotulo) = "anotada", ANOTADA
        melhor, mediana = tempo(s["melhor_store_s"]), tempo(s["mediana_store_s"])
        if melhor is not None:
            ax.plot([x, x], [melhor, mediana], color=cor, lw=1.0, alpha=0.6, zorder=2)
            ax.plot(x, mediana, marker=marcador, ms=6.5, mfc="white", mec=cor, mew=1.6, ls="none", zorder=3)
            ax.plot(x, melhor, marker=marcador, ms=6.5, color=cor, mec="white", mew=0.8, ls="none", zorder=4,
                    label=rotulo if g not in vistos else None)
            vistos.add(g)
        dm, dmed = tempo(s.get("desconhecidas_melhor_s")), tempo(s.get("desconhecidas_mediana_s"))
        if melhor is None and dm is not None:
            ax.plot([x, x], [dm, dmed], color="#9a9a9a", lw=1.0, alpha=0.6, zorder=2)
            ax.plot(x, dmed, marker="o", ms=5.5, mfc="white", mec="#9a9a9a", mew=1.3, ls="none", zorder=3)
            ax.plot(x, dm, marker="o", ms=5.5, color="#9a9a9a", mec="white", mew=0.8, ls="none", zorder=3,
                    label="Sem o sinal de origem (anotadas, fora da conta)" if "desc" not in vistos else None)
            vistos.add("desc")
    ax.axhline(VOLTA_DO_MODELO_S, color="#555555", lw=1.0, ls="--", zorder=1)
    x0, x1 = datetime(2026, 10, 2), datetime(2026, 12, 4)
    ax.text(x1, VOLTA_DO_MODELO_S - 0.25, "Volta do modelo, 1:24,552", ha="right", va="top", fontsize=8.5, color=TEXTO)
    # a marca de 1:28,000 (as voltas abaixo dela estao contadas no texto da Parte D)
    ax.axhline(LINHA_128_S, color="#8a8a8a", lw=0.6, ls="-", zorder=1)
    ax.text(x1, LINHA_128_S + 0.12, "1:28,000", ha="right", va="bottom", fontsize=8, color=TEXTO)
    marcas = [("2026-10-18 09:34", "Rádio, início do sistema no jogo"), ("2026-10-21 10:24", "Minimapa"),
              ("2026-10-22 09:18", "Freada no minimapa"), ("2026-11-20 19:06", "Engenheiro e marca no asfalto")]
    for i, (d, r) in enumerate(marcas):
        xd = datetime.fromisoformat(d)
        ax.axvline(xd, color="#8a8a8a", lw=0.7, ls=":", zorder=1)
        ax.text(xd, 1.01 + 0.065 * (i % 3 if i < 3 else 0), r, transform=ax.get_xaxis_transform(), rotation=0, ha="left",
                va="bottom", fontsize=8, color=TEXTO)
    ax.set_xlim(x0, x1)
    ax.set_ylim(83.5, 95.5)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _p: m_ss(v, 0)))
    ax.xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=mdates.MO))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m"))
    ax.grid(axis="y", color=GRADE, lw=0.5)
    ax.set_ylabel("Tempo de volta (M:SS)")
    ax.set_xlabel("Data da sessão (2026), com volante e pedais novos desde 01/10")
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    from matplotlib.lines import Line2D
    alcas, rotulos = ax.get_legend_handles_labels()
    alcas += [Line2D([], [], marker="o", ls="none", color="#555555", ms=6), Line2D([], [], marker="o", ls="none", mfc="white", mec="#555555", ms=6)]
    rotulos += ["Melhor volta (marcador cheio)", "Mediana (marcador vazado)"]
    fig.legend(alcas, rotulos, loc="lower center", fontsize=7.8, frameon=False, ncol=2, bbox_to_anchor=(0.5, 0.0))
    fig.tight_layout(rect=(0, 0.13, 1, 1))
    fig.savefig(destino, dpi=300)
    plt.close(fig)


def figura_consistencia(dados, destino: Path):
    itens = [(n, s) for n, s in sorted(dados["sessoes"].items()) if s["completas"] >= 1]
    fig, eixos = plt.subplots(2, 1, figsize=(16 / 2.54, 12 / 2.54), sharex=True)
    xs = list(range(len(itens)))
    for ax, campo, rotulo in ((eixos[0], "taxa_limpas", "Taxa de voltas limpas (%)"),
                              (eixos[1], "fracao_na_faixa", "Voltas na faixa de 1,5 s (%)")):
        vistos = set()
        for x, (nome, s) in zip(xs, itens):
            g = grupo_principal(s)
            cor, marcador, legenda = GRUPOS[g]
            hachura = None
            if anotada(s):
                g, legenda, hachura = "anotada", ANOTADA[1], "////"
            v = s[campo]
            if not isinstance(v, (int, float)):
                ax.text(x, 3, "retido" if isinstance(v, str) else "s/ limpa", ha="center", va="bottom", rotation=90,
                        fontsize=7, color="#666666")
                continue
            if hachura:
                ax.bar(x, 100 * v, width=0.72, color="white", edgecolor=cor, hatch=hachura, linewidth=1.0,
                       label=legenda if g not in vistos else None)
            else:
                ax.bar(x, 100 * v, width=0.72, color=cor, edgecolor="white", linewidth=1.0,
                       label=legenda if g not in vistos else None)
            vistos.add(g)
            # a contagem em cima de cada barra, nos dois paineis
            conta = (f"{s['limpas']}/{s['completas']}" if campo == "taxa_limpas"
                     else f"{s['voltas_na_faixa']}/{s['completas']}")
            ax.text(x, 100 * v + 1.5, conta, ha="center", va="bottom", fontsize=6.5, color=TEXTO)
        ax.set_ylim(0, 112)
        ax.set_ylabel(rotulo)
        ax.grid(axis="y", color=GRADE, lw=0.5)
        ax.set_axisbelow(True)
        ax.yaxis.set_major_formatter(FuncFormatter(virgula))
        for lado in ("top", "right"):
            ax.spines[lado].set_visible(False)
    # O sistema no jogo conta a partir do primeiro teste do radio no jogo (18/10, ADR 0021);
    # o engenheiro, a partir de 20/11.
    cortes = [(next((x for x, (n, _s) in zip(xs, itens) if n >= "2026-10-18"), None), "Sistema no jogo"),
              (next((x for x, (_n, s) in zip(xs, itens) if grupo_principal(s) == "engenheiro"), None), "Engenheiro")]
    for corte, nome in cortes:
        if corte is None:
            continue
        for ax in eixos:
            ax.axvline(corte - 0.5, color="#555555", lw=0.8, ls="--")
        eixos[0].text(corte - 0.4, 103, nome, ha="left", va="bottom", fontsize=7.5, color=TEXTO)
    alcas, rotulos = eixos[0].get_legend_handles_labels()
    fig.legend(alcas, rotulos, loc="upper center", fontsize=7.5, frameon=False, ncol=2, bbox_to_anchor=(0.5, 1.0))
    eixos[1].set_xticks(xs)
    eixos[1].set_xticklabels([f"{n[8:10]}/{n[5:7]}" + (" (2)" if n.endswith("-2") else "") for n, _s in itens],
                             rotation=60, ha="right", fontsize=8)
    eixos[1].set_xlabel("Sessão (2026)")
    fig.tight_layout(rect=(0, 0, 1, 0.87))
    fig.savefig(destino, dpi=300)
    plt.close(fig)


def main():
    dados = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    pasta, prefixo = Path(sys.argv[2]), sys.argv[3]
    pasta.mkdir(parents=True, exist_ok=True)
    figura_evolucao(dados, pasta / f"{prefixo}_evolucao.png")
    figura_consistencia(dados, pasta / f"{prefixo}_consistencia.png")
    print("figuras gravadas em", pasta)


if __name__ == "__main__":
    main()
