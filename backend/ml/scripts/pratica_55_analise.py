"""Pedido 55, a pergunta do desempenho com o engenheiro ligado: a linha de base contra a pratica.

A emenda de 03/12, 14h20 do ADR 0035, item 2: a linha de base 1 (sem retorno) contra a
pratica (engenheiro ligado), com o bootstrap do item 8 (semente 55, 10.000 reamostragens,
voltas sorteadas por fase, percentis).

* **a medida principal:** a mediana do tempo das voltas completas (com ou sem rodada),
  linha de base menos pratica (positiva: a pratica mais rapida);
* **as medidas de apoio:** a taxa de voltas limpas; o desvio padrao e a amplitude
  interquartil das limpas; as voltas na faixa (completas a ate 1,500 s da mediana das
  limpas da propria fase); a melhor volta limpa (so descricao);
* **por curva:** a perda de cada uma das 14 curvas contra a volta do modelo (o trecho do
  radio, `corner_segments`), linha de base menos pratica, com o ruido (o desvio padrao da
  linha de base) e o ganho relativo do grupo instruido contra o do controle (item 9).

As regras das voltas sao as de `historico_55_analise.py` (completa, limpa, rodada), com a
origem so pelo `isAIControlled` (as duas sessoes tem o sinal).

Uso:
  python -I pratica_55_analise.py <pasta de trabalho> <json de saida> <id da linha de base> <id da pratica> [sequencias fora] [sequencias fora da linha de base]

`sequencias fora`: as voltas da pratica que o piloto declarou na hora como entrada nos boxes
(ADR 0035, item 12), pela `sequence` da gravacao, separadas por virgula.
`sequencias fora da linha de base`: as voltas da linha de base com ida aos boxes que o
`ai_detector.pit_lap` nao marcou (pedido 57, item E.4). Elas deixam de ser completas. Sem este
argumento, a conta e a de 03/12.
"""
from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import historico_55_analise as H  # noqa: E402  (aponta o config para a pasta principal)

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

SEMENTE, N = H.SEMENTE, H.REAMOSTRAGENS


def num(v, casas=3):
    return None if v is None or not np.isfinite(v) else round(float(v), casas)


def ic(dif):
    lo, hi = np.percentile(dif, [2.5, 97.5])
    return [num(lo), num(hi)]


def veredito(lo, hi, positivo="a prática melhor", negativo="a prática pior"):
    return positivo if lo > 0 else (negativo if hi < 0 else "sem diferença (o intervalo contém o zero)")


def iqr(x, eixo=None):
    q75, q25 = np.percentile(x, [75, 25], axis=eixo)
    return q75 - q25


def instruidas_pelo_registro(arq: Path) -> dict:
    """ADR 0035, item 6: as curvas que receberam alguma fala tocada (lembrete com voz, retorno falado) ou
    bipe planejado. O bipe tocado de fato fica no log do CSP; aqui vale o plano (ver o relatorio)."""
    falas, bipes, mudancas = {}, {}, []
    for linha in arq.read_text(encoding="utf-8").splitlines():
        try:
            m = json.loads(linha)
        except json.JSONDecodeError:
            continue
        t = m.get("tipo")
        if t == "lembrete" and m.get("voz"):
            falas.setdefault(m["trecho"], []).append(m["em"])
        elif t == "retorno" and m.get("fala"):
            falas.setdefault(m["trecho"], []).append(m["em"])
        elif t == "retorno na linha":
            falas.setdefault(m["trecho"], []).append(m["em"])
        elif t == "plano":
            for nome, pl in (m.get("curvas") or {}).items():
                if pl.get("sBipes"):
                    bipes.setdefault(nome, []).append(m["em"])
        elif t == "config":
            mudancas.append({k: m.get(k) for k in ("em", "nivel", "escopo")})
    return {"falas": {k: len(v) for k, v in sorted(falas.items())},
            "primeira_fala": {k: min(v) for k, v in sorted(falas.items())},
            "bipes_planejados": {k: len(v) for k, v in sorted(bipes.items())},
            "mudancas_das_chaves": mudancas}


def comparar_fases(lb: pd.DataFrame, pr: pd.DataFrame, curvas: list, instruidas: list) -> dict:
    rng = np.random.default_rng(SEMENTE)
    tl, tp = lb["tempo_s"].to_numpy(float), pr["tempo_s"].to_numpy(float)
    ll, lp = lb["limpa"].to_numpy(bool), pr["limpa"].to_numpy(bool)
    il = rng.integers(0, tl.size, size=(N, tl.size))
    ip = rng.integers(0, tp.size, size=(N, tp.size))
    out = {"voltas_completas": {"linha_de_base": int(tl.size), "pratica": int(tp.size)},
           "voltas_limpas": {"linha_de_base": int(ll.sum()), "pratica": int(lp.sum())}}

    # a medida principal: a mediana das completas
    d = np.median(tl[il], axis=1) - np.median(tp[ip], axis=1)
    lo, hi = ic(d)
    out["mediana_completas"] = {"linha_de_base_s": num(np.median(tl)), "pratica_s": num(np.median(tp)),
                                "diferenca_s": num(np.median(tl) - np.median(tp)), "ic95_s": [lo, hi],
                                "passa": bool(lo > 0), "veredito": veredito(lo, hi, "a prática mais rápida", "a prática mais lenta")}

    # a taxa de limpas (pratica menos linha de base)
    d = lp[ip].mean(axis=1) - ll[il].mean(axis=1)
    lo, hi = ic(d)
    out["taxa_limpas"] = {"linha_de_base": num(ll.mean(), 4), "pratica": num(lp.mean(), 4),
                          "diferenca": num(lp.mean() - ll.mean(), 4), "ic95": [lo, hi],
                          "veredito": veredito(lo, hi, "mais consistente", "menos consistente")}

    # a dispersao das limpas: cada fase sorteia so as suas limpas
    a, b = tl[ll], tp[lp]
    if a.size >= 2 and b.size >= 2:
        ia = rng.integers(0, a.size, size=(N, a.size))
        ib = rng.integers(0, b.size, size=(N, b.size))
        for nome, f in (("desvio_limpas", lambda x, e: np.std(x, ddof=1, axis=e)), ("iqr_limpas", iqr)):
            d = f(a[ia], 1) - f(b[ib], 1)
            lo, hi = ic(d)
            out[nome] = {"linha_de_base_s": num(f(a, None)), "pratica_s": num(f(b, None)),
                         "diferenca_s": num(f(a, None) - f(b, None)), "ic95_s": [lo, hi],
                         "veredito": veredito(lo, hi, "a prática menos espalhada", "a prática mais espalhada")}
        d = np.median(a[ia], axis=1) - np.median(b[ib], axis=1)
        lo, hi = ic(d)
        out["mediana_limpas"] = {"linha_de_base_s": num(np.median(a)), "pratica_s": num(np.median(b)),
                                 "diferenca_s": num(np.median(a) - np.median(b)), "ic95_s": [lo, hi],
                                 "veredito": veredito(lo, hi, "a prática mais rápida", "a prática mais lenta")}

    # as voltas na faixa: a marca de cada volta e a da propria fase, fixa
    fl = np.abs(tl - np.median(a)) <= H.FAIXA_S if a.size else np.zeros(tl.size, bool)
    fp = np.abs(tp - np.median(b)) <= H.FAIXA_S if b.size else np.zeros(tp.size, bool)
    d = fp[ip].mean(axis=1) - fl[il].mean(axis=1)
    lo, hi = ic(d)
    out["voltas_na_faixa"] = {"linha_de_base": num(fl.mean(), 4), "pratica": num(fp.mean(), 4),
                              "diferenca": num(fp.mean() - fl.mean(), 4), "ic95": [lo, hi],
                              "veredito": veredito(lo, hi, "mais voltas na faixa", "menos voltas na faixa")}
    out["melhor_limpa"] = {"linha_de_base_s": num(a.min()) if a.size else None, "pratica_s": num(b.min()) if b.size else None}

    # por curva (as perdas contra a volta do modelo), com as mesmas voltas sorteadas
    pl = np.vstack(lb["perdas"].to_numpy())
    pp = np.vstack(pr["perdas"].to_numpy())
    ruido = np.std(pl, ddof=1, axis=0)
    dif_c = np.median(pl[il], axis=1) - np.median(pp[ip], axis=1)          # (N, 14)
    por_curva = []
    for j, nome in enumerate(curvas):
        lo, hi = ic(dif_c[:, j])
        dj = float(np.median(pl[:, j]) - np.median(pp[:, j]))
        por_curva.append({"curva": nome, "instruida": nome[:3] in instruidas,
                          "linha_de_base_s": num(np.median(pl[:, j])), "pratica_s": num(np.median(pp[:, j])),
                          "diferenca_s": num(dj), "ruido_s": num(ruido[j]), "ic95_s": [lo, hi],
                          "passa": bool(dj > ruido[j] and lo > 0)})
    out["por_curva"] = por_curva

    grupos = {}
    mask_i = np.array([c[:3] in instruidas for c in curvas])
    for nome, mask in (("instruidas", mask_i), ("controle", ~mask_i)):
        if not mask.any():
            grupos[nome] = None
            continue
        sl, sp = pl[:, mask].sum(axis=1), pp[:, mask].sum(axis=1)
        base = np.median(sl)
        d = np.median(sl[il], axis=1) - np.median(sp[ip], axis=1)
        rel = d / np.median(sl[il], axis=1)
        lo, hi = ic(d)
        grupos[nome] = {"curvas": [c for c, m in zip(curvas, mask) if m],
                        "soma_linha_de_base_s": num(base), "soma_pratica_s": num(np.median(sp)),
                        "diferenca_s": num(base - np.median(sp)), "ic95_s": [lo, hi],
                        "ruido_da_soma_s": num(np.std(sl, ddof=1)),
                        "ganho_relativo": num((base - np.median(sp)) / base, 4), "ic95_relativo": ic(rel),
                        "_rel": rel}
    if grupos.get("instruidas") and grupos.get("controle"):
        d = grupos["instruidas"]["_rel"] - grupos["controle"]["_rel"]
        lo, hi = ic(d)
        gi, gc = grupos["instruidas"], grupos["controle"]
        efeito = (gi["ic95_s"][0] > 0 and gi["diferenca_s"] > gi["ruido_da_soma_s"] and lo > 0)
        familiar = (gi["ic95_relativo"][0] > 0 and gc["ic95_relativo"][0] > 0 and lo <= 0 <= hi)
        out["instruidas_contra_controle"] = {
            "diferenca_dos_ganhos_relativos": num(gi["ganho_relativo"] - gc["ganho_relativo"], 4), "ic95": [lo, hi],
            "veredito": "efeito do engenheiro" if efeito else ("familiaridade" if familiar else "não conclusivo")}
    for g in grupos.values():
        if g:
            g.pop("_rel")
    out["grupos"] = grupos
    return out


def main():
    trabalho, saida, id_lb, id_pr = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4]
    fora = {int(x) for x in sys.argv[5].split(",")} if len(sys.argv) > 5 and sys.argv[5] else set()
    fora_lb = {int(x) for x in sys.argv[6].split(",")} if len(sys.argv) > 6 and sys.argv[6] else set()
    if H.acs_aberto():
        raise SystemExit("PARADO: o acs.exe esta aberto; rode de novo quando ele fechar")
    inv, gravacoes, _fora = H.carregar(trabalho)
    v = H.classificar(inv, "origem_ind")
    cache = json.loads((trabalho / "cache" / f"{id_pr}.json").read_text(encoding="utf-8"))
    curvas = cache["segmentos"]
    registro = instruidas_pelo_registro(H.RADIO / f"{id_pr}.engenheiro.jsonl")

    def fase(sid):
        g = v[(v["session_id"] == sid)].sort_values("sequence").copy()
        # o horario local de cada volta: o comeco da gravacao (o nome da pasta) mais o tempo desde a
        # primeira volta (o epoch do inventario nao esta no fuso local)
        ep = pd.to_numeric(g["inicio_epoch_s"], errors="coerce")
        g["inicio"] = pd.Timestamp(H.recording_start(sid)) + pd.to_timedelta(ep - ep.min(), unit="s")
        return g

    lb_todas, pr_todas = fase(id_lb), fase(id_pr)
    if fora_lb:
        boxes = lb_todas["sequence"].isin(fora_lb)
        lb_todas["completa"], lb_todas["limpa"] = lb_todas["completa"] & ~boxes, lb_todas["limpa"] & ~boxes
    lb = lb_todas[lb_todas["completa"] & lb_todas["perdas"].apply(lambda p: isinstance(p, list) and len(p) == len(curvas))]
    pr_todas["fora_pelo_piloto"] = pr_todas["sequence"].isin(fora)
    pr = pr_todas[pr_todas["completa"] & ~pr_todas["fora_pelo_piloto"] & pr_todas["perdas"].apply(lambda p: isinstance(p, list) and len(p) == len(curvas))]

    # as voltas da pratica antes e depois da troca das chaves (o escopo "inteira")
    troca = [m for m in registro["mudancas_das_chaves"] if m["escopo"] != "uma"]
    t_troca = datetime.fromisoformat(troca[0]["em"]) if troca else None
    pr = pr.assign(escopo=["uma" if (t_troca is None or i < t_troca) else "inteira" for i in pr["inicio"]])

    # as instruidas pelo item 6 (toda a pratica) e as do desenho original (so a curva de foco)
    instr_item6 = sorted(set(registro["falas"]) | set(registro["bipes_planejados"]))
    foco = ["C12"]
    resultado = {
        "pedido": "55, a pergunta do desempenho com o engenheiro ligado (emenda de 03/12, 14h20)",
        "gerado_em": datetime.now().isoformat(timespec="seconds"),
        "linha_de_base": id_lb, "pratica": id_pr,
        "regras": {"origem": "isAIControlled", "completa": "como em historico_55_analise.py",
                   "limpa": "completa, conta no store, sem rodada (5 s numa curva contra a volta do modelo)",
                   "bootstrap": f"semente {SEMENTE}, {N} reamostragens, voltas sorteadas por fase, percentis",
                   "curvas": "a perda de cada curva contra a volta do modelo, no trecho do rádio (corner_segments)"},
        "registro_do_engenheiro": registro,
        "troca_das_chaves": None if t_troca is None else t_troca.isoformat(),
        "voltas": {
            "linha_de_base": lb_todas[["lap_id", "sequence", "completa", "limpa", "rodada", "box", "tempo_s"]]
            .assign(inicio=lb_todas["inicio"].astype(str)).to_dict("records"),
            "pratica": pr_todas[["lap_id", "sequence", "completa", "limpa", "rodada", "box", "tempo_s", "fora_pelo_piloto"]]
            .assign(inicio=pr_todas["inicio"].astype(str),
                    escopo=["uma" if (t_troca is None or i < t_troca) else "inteira" for i in pr_todas["inicio"]])
            .to_dict("records"),
        },
        "principal_toda_a_pratica": comparar_fases(lb, pr, curvas, instr_item6),
        "so_a_curva_de_foco_como_instruida": comparar_fases(lb, pr, curvas, foco),
        "so_antes_da_troca_das_chaves": comparar_fases(lb, pr[pr["escopo"] == "uma"], curvas, foco)
        if (pr["escopo"] == "uma").sum() >= 2 else None,
        "so_depois_da_troca_das_chaves": comparar_fases(lb, pr[pr["escopo"] == "inteira"], curvas, instr_item6)
        if (pr["escopo"] == "inteira").sum() >= 2 else None,
    }
    if fora_lb:
        resultado["linha_de_base_fora_por_boxes"] = sorted(fora_lb)
    saida.write_text(json.dumps(resultado, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    p = resultado["principal_toda_a_pratica"]
    print("completas:", p["voltas_completas"], "| limpas:", p["voltas_limpas"])
    print("mediana das completas:", p["mediana_completas"])


if __name__ == "__main__":
    main()
