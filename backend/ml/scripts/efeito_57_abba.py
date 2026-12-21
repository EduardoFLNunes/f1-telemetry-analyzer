"""Pedido 57, Parte D: a sessao ABBA (ADR 0036, item 3).

Le a leitura das gravacoes da pasta de trabalho (o cache de `historico_55_ler.py`) e usa as
regras do pedido 55 sem reescrever: `historico_55_analise.classificar` com a origem so pelo
`isAIControlled` (as sessoes novas tem o sinal) e `pratica_55_analise.instruidas_pelo_registro`.

* **os blocos:** uma gravacao por bloco, dados na linha de comando (A1, B1, B2, A2); um bloco
  sem gravacao fica fora e o resultado diz isso (ADR 0036, item 1);
* **as voltas de cada bloco:** as 8 primeiras limpas; as completas que terminam ate o fim da
  8.a limpa; com menos de 8 limpas, todas as voltas do bloco; as voltas declaradas como entrada
  nos boxes ficam fora (ADR 0035, item 12);
* **a ordem:** quantas voltas minhas foram gravadas no dia antes da volta, em todos os blocos
  gravados, validas ou nao;
* **o bootstrap:** estratificado por bloco (as voltas sorteadas dentro de cada bloco, no tamanho
  do bloco), 10.000 reamostragens, semente 57, percentis 2,5 e 97,5;
* **as medidas:** a principal (mediana das limpas sem menos com o sistema), as completas, a
  taxa de limpas, os pares vizinhos, a regressao tempo = a + d B + e ordem e o tempo por curva
  (as instruidas contra as nao instruidas, a perda contra a volta do modelo).

Uso:
  python -I efeito_57_abba.py <pasta de trabalho> <json de saida> <figura .png> A1=<id> B1=<id> B2=<id> [A2=<id>]
         [fora=<bloco>:<seq>,<bloco>:<seq>]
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
LIMPAS_POR_BLOCO = 8
ORDEM = ("A1", "B1", "B2", "A2")


def num(v, casas=3):
    return None if v is None or not np.isfinite(v) else round(float(v), casas)


def ic(x):
    lo, hi = np.percentile(x, [2.5, 97.5])
    return [num(lo), num(hi)]


def veredito(lo, hi, acima, abaixo):
    return acima if lo > 0 else (abaixo if hi < 0 else "não confirmado (o intervalo contém o zero)")


def montar_blocos(v: pd.DataFrame, blocos: dict, fora: set, curvas: list):
    """As voltas de cada bloco, a ordem no dia e as selecoes do item 3.1."""
    partes, ordem = [], 0
    for nome in ORDEM:
        sid = blocos.get(nome)
        if not sid:
            continue
        g = v[v["session_id"] == sid].sort_values("sequence").copy()
        g["bloco"], g["condicao"] = nome, ("B" if nome.startswith("B") else "A")
        g["ordem"] = ordem + np.arange(len(g))
        ordem += len(g)
        g["fora_pelo_piloto"] = [(nome, int(s)) in fora for s in g["sequence"]]
        g["perdas_ok"] = g["perdas"].apply(lambda p: isinstance(p, list) and len(p) == len(curvas))
        conta = g["completa"] & ~g["fora_pelo_piloto"]
        limpa = conta & g["limpa"]
        g["limpa_conta"] = limpa & (limpa.cumsum() <= LIMPAS_POR_BLOCO)
        if limpa.sum() >= LIMPAS_POR_BLOCO:
            ultima = g.loc[g["limpa_conta"], "sequence"].max()
            g["completa_conta"] = conta & (g["sequence"] <= ultima)
        else:
            g["completa_conta"] = conta
        partes.append(g)
    return pd.concat(partes, ignore_index=True)


def sortear(d: pd.DataFrame, coluna: str, rng) -> dict:
    """Os indices sorteados de cada bloco (N x tamanho do bloco), sobre as voltas da coluna."""
    out = {}
    for b, g in d[d[coluna]].groupby("bloco"):
        idx = g.index.to_numpy()
        out[b] = idx[rng.integers(0, idx.size, size=(N, idx.size))]
    return out


def juntar(sorteio: dict, cond: str) -> np.ndarray:
    return np.hstack([m for b, m in sorted(sorteio.items()) if b.startswith(cond)])


def ols(y, x):
    if np.linalg.matrix_rank(x) < x.shape[1]:
        return None
    return np.linalg.lstsq(x, y, rcond=None)[0]


def calcular(d: pd.DataFrame, curvas: list, instruidas: list) -> dict:
    rng = np.random.default_rng(SEMENTE)
    t = d["tempo_s"].to_numpy(float)
    blocos = sorted(d["bloco"].unique(), key=ORDEM.index)
    tem_a2 = "A2" in blocos
    out = {"blocos": {}}
    for b in blocos:
        g = d[d["bloco"] == b]
        tl, tc = g.loc[g["limpa_conta"], "tempo_s"], g.loc[g["completa_conta"], "tempo_s"]
        out["blocos"][b] = {"sessao": g["session_id"].iloc[0], "voltas_gravadas": int(len(g)),
                            "completas": int(len(tc)), "limpas": int(len(tl)),
                            "completas_com_rodada": int(g.loc[g["completa_conta"], "rodada"].astype(bool).sum()),
                            "mediana_limpas_s": num(np.median(tl)) if len(tl) else None,
                            "melhor_limpa_s": num(tl.min()) if len(tl) else None,
                            "mediana_completas_s": num(np.median(tc)) if len(tc) else None,
                            "taxa_limpas": num(len(tl) / len(tc), 4) if len(tc) else None,
                            "menos_de_8_limpas": bool(len(tl) < LIMPAS_POR_BLOCO)}

    sl = sortear(d, "limpa_conta", rng)
    sc = sortear(d, "completa_conta", rng)
    lim = d["limpa_conta"].to_numpy(bool)
    comp = d["completa_conta"].to_numpy(bool)

    # 3.2 a medida principal: mediana das limpas sem (A) menos com (B)
    a, b = t[lim & (d["condicao"] == "A").to_numpy()], t[lim & (d["condicao"] == "B").to_numpy()]
    dif = np.median(t[juntar(sl, "A")], axis=1) - np.median(t[juntar(sl, "B")], axis=1)
    lo, hi = ic(dif)
    v_crit = veredito(lo, hi, "confirmado (o intervalo todo acima de zero)", "mais lento com o sistema")
    out["principal"] = {"sem_o_sistema_s": num(np.median(a)), "com_o_sistema_s": num(np.median(b)),
                        "voltas_limpas": {"sem": int(a.size), "com": int(b.size)},
                        "diferenca_s": num(np.median(a) - np.median(b)), "ic95_s": [lo, hi],
                        "pelo_criterio_do_item_3_2": v_crit,
                        "veredito": v_crit if tem_a2 else "não interpretável (ABBA incompleta, sem A2)"}

    # 3.3.1 todas as completas
    a, b = t[comp & (d["condicao"] == "A").to_numpy()], t[comp & (d["condicao"] == "B").to_numpy()]
    dif = np.median(t[juntar(sc, "A")], axis=1) - np.median(t[juntar(sc, "B")], axis=1)
    lo, hi = ic(dif)
    out["completas"] = {"sem_o_sistema_s": num(np.median(a)), "com_o_sistema_s": num(np.median(b)),
                        "voltas_completas": {"sem": int(a.size), "com": int(b.size)},
                        "diferenca_s": num(np.median(a) - np.median(b)), "ic95_s": [lo, hi],
                        "pelo_criterio": veredito(lo, hi, "mais rápido com o sistema", "mais lento com o sistema")}

    # 3.3.2 a taxa de limpas: com menos sem, as completas sorteadas dentro de cada bloco
    e_l = d["limpa_conta"].to_numpy(float)
    ta, tb = e_l[juntar(sc, "A")].mean(axis=1), e_l[juntar(sc, "B")].mean(axis=1)
    lo, hi = ic(tb - ta)
    ra = e_l[comp & (d["condicao"] == "A").to_numpy()].mean()
    rb = e_l[comp & (d["condicao"] == "B").to_numpy()].mean()
    out["taxa_limpas"] = {"sem_o_sistema": num(ra, 4), "com_o_sistema": num(rb, 4), "diferenca": num(rb - ra, 4),
                          "ic95": [lo, hi],
                          "pelo_criterio": veredito(lo, hi, "mais consistente com o sistema", "menos consistente com o sistema")}

    # 3.3.3 os pares vizinhos
    pares = {}
    for x, y in (("A1", "B1"), ("A2", "B2")):
        if x in sl and y in sl:
            dif = np.median(t[sl[x]], axis=1) - np.median(t[sl[y]], axis=1)
            lo, hi = ic(dif)
            pares[f"{x}-{y}"] = {"diferenca_s": num(np.median(t[lim & (d["bloco"] == x).to_numpy()])
                                                   - np.median(t[lim & (d["bloco"] == y).to_numpy()])),
                                 "ic95_s": [lo, hi]}
        else:
            pares[f"{x}-{y}"] = "não calculável (bloco sem gravação)"
    calc = [p["diferenca_s"] for p in pares.values() if isinstance(p, dict)]
    pares["mesmo_lado"] = (bool(np.sign(calc[0]) == np.sign(calc[1])) if len(calc) == 2
                           else "não calculável (só um par)")
    out["pares_vizinhos"] = pares

    # 3.3.4 a regressao das limpas: tempo = a + d B + e ordem
    xb = (d["condicao"] == "B").to_numpy(float)
    xo = d["ordem"].to_numpy(float)
    il = np.flatnonzero(lim)
    X = np.column_stack([np.ones(il.size), xb[il], xo[il]])
    coef = ols(t[il], X)
    todos = juntar(sl, "")
    bs, falhas = [], 0
    for k in range(N):
        i = todos[k]
        c = ols(t[i], np.column_stack([np.ones(i.size), xb[i], xo[i]]))
        if c is None:
            falhas += 1
        else:
            bs.append(c)
    bs = np.array(bs)
    out["regressao"] = {"voltas": int(il.size),
                        "a_s": num(coef[0]) if coef is not None else None,
                        "d_s": num(coef[1]) if coef is not None else None,
                        "e_s_por_volta": num(coef[2], 4) if coef is not None else None,
                        "ic95_d_s": ic(bs[:, 1]) if len(bs) else None,
                        "ic95_e_s": ic(bs[:, 2]) if len(bs) else None,
                        "reamostragens_que_falharam": falhas,
                        "correlacao_B_ordem": num(np.corrcoef(xb[il], xo[il])[0, 1], 4),
                        "nao_estimavel": bool(falhas > 0.01 * N)}

    # 3.3.5 por curva: a perda contra a volta do modelo, A menos B, instruidas contra controle
    mask_i = np.array([c[:3] in instruidas for c in curvas])
    por_conjunto = {}
    for nome, coluna, sorteio in (("completas", "completa_conta", sc), ("limpas", "limpa_conta", sl)):
        sel = (d[coluna] & d["perdas_ok"]).astype(bool)
        perdas = np.full((len(d), len(curvas)), np.nan)
        for i in np.flatnonzero(sel.to_numpy()):
            perdas[i] = d["perdas"].iloc[i]
        ia, ib = juntar(sorteio, "A"), juntar(sorteio, "B")
        pa_all = perdas[sel.to_numpy() & (d["condicao"] == "A").to_numpy()]
        pb_all = perdas[sel.to_numpy() & (d["condicao"] == "B").to_numpy()]
        cur = []
        for j, c in enumerate(curvas):
            dj = np.nanmedian(perdas[ia, j], axis=1) - np.nanmedian(perdas[ib, j], axis=1)
            cur.append({"curva": c, "instruida": bool(mask_i[j]),
                        "sem_o_sistema_s": num(np.median(pa_all[:, j])), "com_o_sistema_s": num(np.median(pb_all[:, j])),
                        "diferenca_s": num(np.median(pa_all[:, j]) - np.median(pb_all[:, j])), "ic95_s": ic(dj)})
        grupos, rel = {}, {}
        for g, m in (("instruidas", mask_i), ("controle", ~mask_i)):
            if not m.any():
                grupos[g] = None
                continue
            soma = perdas[:, m].sum(axis=1)                      # NaN nas voltas fora da selecao
            ma, mb = np.nanmedian(soma[ia], axis=1), np.nanmedian(soma[ib], axis=1)
            rel[g] = (ma - mb) / ma
            base, com = np.median(pa_all[:, m].sum(axis=1)), np.median(pb_all[:, m].sum(axis=1))
            grupos[g] = {"curvas": [c for c, k in zip(curvas, m) if k], "soma_sem_s": num(base), "soma_com_s": num(com),
                         "diferenca_s": num(base - com), "ic95_s": ic(ma - mb),
                         "ganho_relativo": num((base - com) / base, 4), "ic95_relativo": ic(rel[g])}
        if len(rel) == 2:
            lo, hi = ic(rel["instruidas"] - rel["controle"])
            grupos["instruidas_menos_controle"] = {
                "diferenca_dos_ganhos_relativos": num(grupos["instruidas"]["ganho_relativo"] - grupos["controle"]["ganho_relativo"], 4),
                "ic95": [lo, hi],
                "leitura": veredito(lo, hi, "as instruídas ganharam mais que o controle",
                                    "as instruídas ganharam menos que o controle")}
        else:
            grupos["instruidas_menos_controle"] = "sem controle"
        por_conjunto[nome] = {"voltas": {"sem": int(len(pa_all)), "com": int(len(pb_all))}, "por_curva": cur, "grupos": grupos}
    out["por_curva"] = por_conjunto
    return out


def desenhar(d: pd.DataFrame, res: dict, figura: Path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    cores = {"A1": "#4c6ef5", "B1": "#e8590c", "B2": "#c2255c", "A2": "#364fc7"}
    fig, ax = plt.subplots(figsize=(16, 9), dpi=100)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")
    teto = 96.0
    for b, g in d.groupby("bloco", sort=False):
        lc, cc = g[g["limpa_conta"]], g[g["completa_conta"] & ~g["limpa_conta"]]
        ax.scatter(lc["ordem"], lc["tempo_s"], s=70, color=cores[b], zorder=3,
                   label=f"{b}: limpas ({len(lc)})")
        ax.scatter(cc["ordem"], np.minimum(cc["tempo_s"], teto), s=70, facecolors="none", edgecolors=cores[b],
                   lw=1.8, zorder=3, label=f"{b}: completas com rodada ou não limpas ({len(cc)}), acima de {teto:.0f} s no teto")
        med = res["blocos"][b]["mediana_limpas_s"]
        if med:
            ax.hlines(med, g["ordem"].min(), g["ordem"].max(), color=cores[b], lw=2, ls="--")
            ax.text(g["ordem"].min(), med - 0.15, f"mediana {b}: {med:.3f} s".replace(".", ","), color=cores[b],
                    fontsize=11, va="top")
        ax.axvspan(g["ordem"].min() - 0.5, g["ordem"].max() + 0.5, color=cores[b], alpha=0.05)
    fim = d["ordem"].max()
    if "A2" in set(d["bloco"]):
        x = d.loc[d["bloco"] == "A2", "ordem"].min() - 0.5
        ax.text(x + 0.3, 92.5, "entre B2 e A2: o A2 perdido\n(19h23 a 19h40, sem gravação)", fontsize=10,
                color="#495057", va="top")
    else:
        ax.text(fim + 1.5, 92.5, "A2: não gravado\n(o jogo rodou de\n19h23 a 19h40)", fontsize=11, color="#495057",
                va="top")
    ax.set_xlim(-1, fim + 8)
    ax.set_ylim(86.5, teto + 0.5)
    ax.set_xlabel("ordem da volta no dia (todas as voltas gravadas, válidas ou não)", fontsize=12)
    ax.set_ylabel("tempo da volta (s)", fontsize=12)
    ax.set_title("Sessão ABBA de 10/12: o tempo das voltas por bloco (A sem o sistema, B com o sistema)", fontsize=14)
    ax.grid(True, color="#e9ecef")
    ax.legend(loc="upper right", bbox_to_anchor=(1, 0.93), fontsize=9)
    fig.tight_layout()
    fig.savefig(figura, dpi=100, facecolor="white")


def main():
    trabalho, saida, figura = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    blocos, fora = {}, set()
    for arg in sys.argv[4:]:
        k, val = arg.split("=", 1)
        if k == "fora":
            fora = {(x.split(":")[0], int(x.split(":")[1])) for x in val.split(",") if x}
        else:
            blocos[k] = val
    if H.acs_aberto():
        raise SystemExit("PARADO: o acs.exe esta aberto; rode de novo quando ele fechar")
    inv, _grav, _fora = H.carregar(trabalho)
    v = H.classificar(inv, "origem_ind")
    curvas = json.loads((trabalho / "cache" / f"{blocos['B1']}.json").read_text(encoding="utf-8"))["segmentos"]
    registros = {b: P.instruidas_pelo_registro(H.RADIO / f"{blocos[b]}.engenheiro.jsonl")
                 for b in ("B1", "B2") if b in blocos}
    instruidas = sorted({c for r in registros.values() for c in (*r["falas"], *r["bipes_planejados"])})
    d = montar_blocos(v, blocos, fora, curvas)
    res = calcular(d, curvas, instruidas)
    resultado = {
        "pedido": "57, Parte D: a sessão ABBA (ADR 0036, item 3)",
        "gerado_em": datetime.now().isoformat(timespec="seconds"),
        "blocos_dados": blocos,
        "blocos_sem_gravacao": [b for b in ORDEM if b not in blocos],
        "fora_pelo_piloto": sorted(f"{b}:{s}" for b, s in fora),
        "regras": {"origem": "isAIControlled", "completa_limpa_rodada": "historico_55_analise.classificar",
                   "por_bloco": "as 8 primeiras limpas; as completas até o fim da 8.ª limpa; com menos de 8, todas",
                   "bootstrap": f"estratificado por bloco, semente {SEMENTE}, {N} reamostragens, percentis"},
        "curvas": curvas, "instruidas": instruidas,
        "nao_instruidas": [c[:3] for c in curvas if c[:3] not in instruidas],
        "registros_do_engenheiro": registros,
        **res,
        "voltas": d[["bloco", "session_id", "sequence", "ordem", "lap_id", "origem_ind", "valid", "box", "completa",
                     "limpa", "rodada", "perda_max_s", "fora_pelo_piloto", "completa_conta", "limpa_conta", "tempo_s",
                     "perdas"]].to_dict("records"),
    }
    saida.write_text(json.dumps(resultado, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    desenhar(d, res, figura)
    print(json.dumps({k: res[k] for k in ("blocos", "principal", "completas", "taxa_limpas", "pares_vizinhos", "regressao")},
                     ensure_ascii=False, indent=1))
    for nome, pc in res["por_curva"].items():
        print(nome, json.dumps(pc["grupos"], ensure_ascii=False))


if __name__ == "__main__":
    main()
