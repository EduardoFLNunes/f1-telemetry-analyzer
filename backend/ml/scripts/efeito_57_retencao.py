"""Pedido 57, Parte E: a retencao (ADR 0036, item 4).

* **a medida principal:** a mediana das voltas limpas de A1 menos a das limpas da retencao
  (positiva: mais rapido na retencao), com o bootstrap das voltas dentro de cada sessao,
  10.000 reamostragens, semente 57, percentis; confirmada com o intervalo todo acima de zero;
* **as voltas:** em A1, as 8 primeiras limpas; na retencao, as 10 primeiras limpas e as
  completas ate o fim da 10.a; com menos, a sessao entra como veio (ADR 0036, item 1);
* **o criterio do ADR 0035** (itens 8 e 9 e a emenda de 03/12), contra a linha de base 1: a
  funcao do pedido 55 (`pratica_55_analise.comparar_fases`, semente 55), com todas as completas
  (a conta principal) e so com as limpas (a secundaria), e a segunda linha do veredito, a
  consistencia. Nas saidas dessa funcao, "pratica" quer dizer a retencao.

Uso:
  python -I efeito_57_retencao.py <pasta de trabalho> <json de saida> <figura .png> A1=<id> RET=<id> LB1=<id>
         INSTR=<id da pratica>,<id de B1>,<id de B2>
"""
from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import historico_55_analise as H  # noqa: E402  (aponta o config para a pasta principal)
import pratica_55_analise as P  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

SEMENTE, N = 57, 10_000
LIMITE = {"A1": 8, "retencao": 10}


def escolher(v: pd.DataFrame, sid: str, limite: int | None, n_curvas: int) -> pd.DataFrame:
    """As voltas da sessao, com as primeiras `limite` limpas e as completas ate o fim da ultima delas."""
    g = v[v["session_id"] == sid].sort_values("sequence").copy()
    g["completa"], g["limpa"] = g["completa"].astype(bool), g["limpa"].astype(bool)
    g["perdas_ok"] = g["perdas"].apply(lambda p: isinstance(p, list) and len(p) == n_curvas)
    g["limpa_conta"], g["completa_conta"] = g["limpa"], g["completa"]
    if limite is not None and g["limpa"].sum() >= limite:
        g["limpa_conta"] = g["limpa"] & (g["limpa"].cumsum() <= limite)
        g["completa_conta"] = g["completa"] & (g["sequence"] <= g.loc[g["limpa_conta"], "sequence"].max())
    return g


def principal(a: np.ndarray, r: np.ndarray) -> dict:
    rng = np.random.default_rng(SEMENTE)
    ia = rng.integers(0, a.size, size=(N, a.size))
    ir = rng.integers(0, r.size, size=(N, r.size))
    lo, hi = np.percentile(np.median(a[ia], axis=1) - np.median(r[ir], axis=1), [2.5, 97.5])
    return {"a1_s": P.num(np.median(a)), "retencao_s": P.num(np.median(r)),
            "voltas_limpas": {"a1": int(a.size), "retencao": int(r.size)},
            "diferenca_s": P.num(np.median(a) - np.median(r)), "ic95_s": [P.num(lo), P.num(hi)],
            "veredito": ("confirmado (o intervalo todo acima de zero)" if lo > 0 else
                         "mais lento na retenção" if hi < 0 else "não confirmado (o intervalo contém o zero)")}


def desenhar(d: pd.DataFrame, res: dict, figura: Path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(16, 9), dpi=100)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")
    teto, x0 = 96.0, 0
    for fase, cor, nome in (("A1", "#4c6ef5", "A1, sem o sistema (10/12)"),
                            ("retencao", "#2b8a3e", "retenção, sem o sistema (11/12)")):
        g = d[d["fase"] == fase]
        x = x0 + g["sequence"].to_numpy()
        lc, cc = g["limpa_conta"].to_numpy(bool), (g["completa_conta"] & ~g["limpa_conta"]).to_numpy(bool)
        t = g["tempo_s"].to_numpy(float)
        ax.scatter(x[lc], t[lc], s=80, color=cor, zorder=3, label=f"{nome}: limpas ({lc.sum()})")
        if cc.any():
            ax.scatter(x[cc], np.minimum(t[cc], teto), s=80, facecolors="none", edgecolors=cor, lw=1.8, zorder=3,
                       label=f"{nome}: completas com rodada ({cc.sum()}), no teto de {teto:.0f} s")
        med = float(np.median(t[lc]))
        ax.hlines(med, x.min(), x.max(), color=cor, lw=2, ls="--")
        ax.text(x.max(), med + 0.12, f"mediana {med:.3f} s".replace(".", ","), color=cor, fontsize=12, ha="right")
        ax.axvspan(x.min() - 0.5, x.max() + 0.5, color=cor, alpha=0.05)
        x0 = x.max() + 2
    ax.set_ylim(86.5, teto + 0.5)
    ax.set_xticks([])
    ax.set_xlabel("as voltas de cada sessão, na ordem em que foram feitas", fontsize=12)
    ax.set_ylabel("tempo da volta (s)", fontsize=12)
    ax.set_title("Retenção: as voltas limpas do primeiro bloco sem o sistema contra as da sessão do dia seguinte",
                 fontsize=14)
    ax.grid(True, axis="y", color="#e9ecef")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 0.93), fontsize=10)
    fig.tight_layout()
    fig.savefig(figura, dpi=100, facecolor="white")


def main():
    trabalho, saida, figura = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    arg = dict(a.split("=", 1) for a in sys.argv[4:])
    if H.acs_aberto():
        raise SystemExit("PARADO: o acs.exe esta aberto; rode de novo quando ele fechar")
    inv, _grav, _fora = H.carregar(trabalho)
    v = H.classificar(inv, "origem_ind")
    curvas = json.loads((trabalho / "cache" / f"{arg['RET']}.json").read_text(encoding="utf-8"))["segmentos"]
    instruidas = set()
    for sid in arg["INSTR"].split(","):
        r = P.instruidas_pelo_registro(H.RADIO / f"{sid}.engenheiro.jsonl")
        instruidas |= set(r["falas"]) | set(r["bipes_planejados"])
    instruidas = sorted(instruidas)

    a1 = escolher(v, arg["A1"], LIMITE["A1"], len(curvas)).assign(fase="A1")
    ret = escolher(v, arg["RET"], LIMITE["retencao"], len(curvas)).assign(fase="retencao")
    lb = escolher(v, arg["LB1"], None, len(curvas)).assign(fase="linha_de_base_1")

    res = principal(a1.loc[a1["limpa_conta"], "tempo_s"].to_numpy(float),
                    ret.loc[ret["limpa_conta"], "tempo_s"].to_numpy(float))
    # o criterio do ADR 0035: a conta principal com as completas, a secundaria com as limpas
    conta = {}
    for nome, coluna in (("principal_completas", "completa_conta"), ("secundaria_limpas", "limpa_conta")):
        conta[nome] = P.comparar_fases(lb[lb[coluna] & lb["perdas_ok"]], ret[ret[coluna] & ret["perdas_ok"]],
                                       curvas, instruidas)
    d = pd.concat([a1, ret, lb], ignore_index=True)
    saida.write_text(json.dumps({
        "pedido": "57, Parte E: a retenção (ADR 0036, item 4)",
        "gerado_em": datetime.now().isoformat(timespec="seconds"),
        "sessoes": arg, "curvas": curvas, "instruidas": instruidas,
        "controle": [c[:3] for c in curvas if c[:3] not in instruidas],
        "regras": {"principal": f"A1 menos retenção, limpas; semente {SEMENTE}, {N} reamostragens, percentis",
                   "adr_0035": f"comparar_fases do pedido 55, semente {P.SEMENTE}; nas saídas, 'pratica' é a retenção"},
        "principal": res, "criterio_do_adr_0035": conta,
        "voltas": d[["fase", "session_id", "sequence", "lap_id", "origem_ind", "valid", "box", "completa", "limpa",
                     "rodada", "completa_conta", "limpa_conta", "tempo_s", "perda_max_s", "perdas"]].to_dict("records"),
    }, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    desenhar(d, res, figura)
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False))
    for nome, c in conta.items():
        print("==", nome)
        for k, x in c.items():
            if k != "por_curva":
                print("  ", k, json.dumps(x, ensure_ascii=False))
        for x in c["por_curva"]:
            print("     ", json.dumps(x, ensure_ascii=False))


if __name__ == "__main__":
    main()
