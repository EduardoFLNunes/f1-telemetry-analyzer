"""Pedido 59, Parte B: a obediencia ao engenheiro e a queda da perda por curva (ADR 0037, item 2).

So le: os registros `*.engenheiro.jsonl` de `data/radio` e o cache de leitura das gravacoes do pedido 55
(a pasta de trabalho). Nada e gravado em `data/recordings`.

Uso:
  python -I efeito_59_obediencia.py <pasta de trabalho> <json de saida>
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import historico_55_analise as H  # noqa: E402  (aponta o config para a pasta principal)

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

SEMENTE, N = 59, 10_000
MIN_CASOS, MIN_CONTROLE, TOL_S = 5, 3, 0.05
SESSOES = ["2026-11-20_19-06-14", "2026-11-21_18-10-46", "2026-11-22_21-42-31", "2026-11-22_22-16-02",
           "2026-11-26_21-49-14", "2026-12-03_22-32-32", "2026-12-10_18-30-00", "2026-12-10_19-07-20"]
SUF = "_vhe_interlagos"
BOX_DECLARADO = {("2026-12-03_22-32-32" + SUF, 5)}      # a entrada nos boxes que o 55 declarou (ADR 0037, 2.3)


def num(x, c=3):
    return None if x is None or not np.isfinite(x) else round(float(x), c)


def tipo_do_texto(t: str) -> str:
    t = (t or "").lower()
    if "mantenha o p" in t:
        return "tirar o pé"
    if "freie" in t or "freou" in t:
        return "frear"
    return "outro"


def tipo_da_conferencia(e: dict) -> str:
    c = (e.get("causa") or "").lower()
    if c:
        if "frenagem" in c:
            return "frear"
        if "nima" in c:
            return "tirar o pé"
        if "ado" in c and "tra" in c:
            return "traçado"
        return "outro"
    return {"freie": "frear", "vire": "vire", "acelere": "acelerar"}.get(e.get("acao"), "outro")


def ler_registro(sid: str):
    ev = [json.loads(l) for l in (H.RADIO / f"{sid}.engenheiro.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    casos, nulos, discord = {}, 0, 0
    # o escopo em vigor em cada evento: o ultimo `escopo` visto no registro (config ou plano); sem ele, "uma"
    # (as versoes de 22/11 e 26/11 so tinham a curva em foco). ADR 0037, 2.4: com "inteira" nao ha controle.
    atual, escopos = "uma", []
    for e in ev:
        if e.get("escopo"):
            atual = e["escopo"]
        escopos.append(atual)
    for e, esc in zip(ev, escopos):
        e["_escopo"] = esc
    for e in ev:
        if e["tipo"] == "conferencia" and e.get("volta") is not None:
            if e.get("aplicada") is None:
                nulos += 1
                continue
            casos[(int(e["volta"]), e["trecho"])] = {"aplicada": bool(e["aplicada"]), "tipo": tipo_da_conferencia(e), "fonte": "conferencia", "escopo": e["_escopo"]}
    for e in ev:
        if e["tipo"] == "retorno" and "aplicada" in e and e.get("volta") is not None:
            if e["aplicada"] is None:
                nulos += 1
                continue
            k = (int(e["volta"]), e["trecho"])
            if k in casos and casos[k]["aplicada"] != bool(e["aplicada"]):
                discord += 1
            casos[k] = {"aplicada": bool(e["aplicada"]), "tipo": tipo_do_texto(e.get("texto")), "fonte": "retorno", "escopo": e["_escopo"]}
    voltas = [(int(e["volta"]), float(e["tempoS"])) for e in ev if e["tipo"] == "volta" and e.get("volta") is not None]
    return casos, voltas, nulos, discord, Counter(e["tipo"] for e in ev)


def main():
    trabalho, saida = Path(sys.argv[1]), Path(sys.argv[2])
    if H.acs_aberto():
        raise SystemExit("PARADO: o acs.exe esta aberto; rode de novo quando ele fechar")
    inv, _g, _f = H.carregar(trabalho)
    inv["origem_hist"], inv["origem_fonte_hist"] = H.origem_historico(inv)
    v = H.classificar(inv, "origem_hist")
    curvas = json.loads(next((trabalho / "cache").glob("2026-12-10_18-30-00*.json")).read_text(encoding="utf-8"))["segmentos"]
    nomes = [c[:3] for c in curvas]
    ok = v["perdas"].apply(lambda p: isinstance(p, list) and len(p) == len(curvas))
    for sid, seq in BOX_DECLARADO:
        v.loc[(v["session_id"] == sid) & (v["sequence"] == seq), "completa"] = False
    v["boa"] = v["completa"] & ~v["rodada"].astype(bool) & ok          # completa, sem rodada, com perdas
    v["boa_limpa"] = v["limpa"] & ok

    sessoes, linhas = {}, []
    for s in SESSOES:
        sid = s + SUF
        casos, voltas, nulos, discord, tipos = ler_registro(sid)
        g = v[v["session_id"] == sid].set_index("sequence")
        info = {"eventos": dict(tipos), "casos_com_aplicada": len(casos), "aplicada_nula": nulos,
                "retorno_e_conferencia_discordam": discord, "voltas_no_registro": len(voltas)}
        if not casos:
            info["motivo"] = "sem dados: nenhuma conferência com aplicada por curva"
            sessoes[sid] = info
            continue
        # a regra sequence = volta - 1, conferida pelo tempoS dos eventos volta (ADR 0037, 2.2)
        dif = []
        for n, t in voltas:
            if (n - 1) in g.index:
                dif.append(abs(float(g.loc[n - 1, "lap_time_s"]) - t))
            else:
                dif.append(np.inf)
        info["conferencia_do_deslocamento"] = {"voltas_conferidas": len(voltas), "maior_diferenca_s": num(max(dif)) if dif else None}
        if not voltas or max(dif) > TOL_S:
            info["motivo"] = "o deslocamento volta = sequence + 1 não bateu: a sessão perde todos os casos"
            sessoes[sid] = info
            continue
        voltas_n = sorted({n for n, _ in casos})
        if any(b < a for a, b in zip(voltas_n, voltas_n[1:])):
            pass
        for (n, trecho), c in sorted(casos.items()):
            if trecho not in nomes:
                continue
            k = nomes.index(trecho)
            seq, ant, seg = n - 1, n - 2, n
            def perda(q, boa):
                if q in g.index and bool(g.loc[q, boa]):
                    return float(g.loc[q, "perdas"][k])
                return None
            linhas.append({"sessao": sid, "volta": n, "trecho": trecho, "curva": k, **c,
                           "perda_N": perda(seq, "boa"), "perda_ant": perda(ant, "boa"), "perda_seg": perda(seg, "boa"),
                           "perda_N_l": perda(seq, "boa_limpa"), "perda_ant_l": perda(ant, "boa_limpa"),
                           "perda_seg_l": perda(seg, "boa_limpa")})
        sessoes[sid] = info
    d = pd.DataFrame(linhas)
    d["par"] = d["sessao"] + "|" + d["volta"].astype(str)
    # o controle: as curvas sem caso na mesma volta N, com perda medida nas duas voltas
    ctrl = {}
    for par, gp in d.groupby("par"):
        sid, n = par.split("|")[0], int(par.split("|")[1])
        gg = v[v["session_id"] == sid].set_index("sequence")
        if (n - 1) in gg.index and (n - 2) in gg.index and bool(gg.loc[n - 1, "boa"]) and bool(gg.loc[n - 2, "boa"]):
            if (gp["escopo"] == "inteira").any():
                ctrl[par] = None          # ADR 0037, 2.4: com o escopo "inteira" todas as curvas sao instruidas
                continue
            inst = set(gp["curva"])
            dl = [float(gg.loc[n - 1, "perdas"][k]) - float(gg.loc[n - 2, "perdas"][k]) for k in range(len(nomes)) if k not in inst]
            ctrl[par] = float(np.median(dl)) if len(dl) >= MIN_CONTROLE else None
        else:
            ctrl[par] = None
    d["delta"] = d["perda_N"] - d["perda_ant"]
    d["delta_l"] = d["perda_N_l"] - d["perda_ant_l"]
    d["delta_seg"] = d["perda_seg"] - d["perda_N"]
    d["controle"] = d["par"].map(ctrl)
    res_escopo = d.groupby("sessao")["escopo"].agg(lambda x: sorted(set(x))).to_dict()
    d["excesso"] = d["delta"] - d["controle"]

    def comparar(sub: pd.DataFrame, col: str, bootstrap=True) -> dict:
        s = sub.dropna(subset=[col])
        a, n_ = s[s["aplicada"]], s[~s["aplicada"]]
        out = {"casos": {"aplicada": int(len(a)), "nao_aplicada": int(len(n_))},
               "pares": int(s["par"].nunique()),
               "mediana_aplicada_s": num(a[col].median()) if len(a) else None,
               "mediana_nao_aplicada_s": num(n_[col].median()) if len(n_) else None}
        if len(a) < MIN_CASOS or len(n_) < MIN_CASOS:
            out["veredito"] = "não conclusivo (menos de 5 casos em alguma condição)"
            return out
        out["D_s"] = num(n_[col].median() - a[col].median())
        if not bootstrap:
            return out
        rng = np.random.default_rng(SEMENTE)
        pares = {p: (gp[gp["aplicada"]][col].to_numpy(float), gp[~gp["aplicada"]][col].to_numpy(float)) for p, gp in s.groupby("par")}
        chaves = list(pares)
        ds, desc = [], 0
        for idx in rng.integers(0, len(chaves), size=(N, len(chaves))):
            aa = np.concatenate([pares[chaves[i]][0] for i in idx])
            nn = np.concatenate([pares[chaves[i]][1] for i in idx])
            if aa.size == 0 or nn.size == 0:
                desc += 1
                continue
            ds.append(np.median(nn) - np.median(aa))
        out["descartadas"] = desc
        if desc > 0.01 * N:
            out["veredito"] = "não estimável (mais de 1% de reamostragens sem uma das condições)"
            return out
        lo, hi = np.percentile(ds, [2.5, 97.5])
        ds_a = np.round(np.asarray(ds), 6)
        out["diagnostico"] = {"valores_distintos_de_D": int(np.unique(ds_a).size),
                              "fracao_das_reamostragens_com_D_igual_ao_limite_superior": num(float((ds_a == round(float(hi), 6)).mean()), 4),
                              "pares": len(chaves)}
        out["ic95_s"] = [num(lo), num(hi)]
        out["veredito"] = ("a perda caiu mais nas aplicadas (associação, não efeito)" if lo > 0 else
                           "a perda caiu mais nas não aplicadas" if hi < 0 else "não confirmado (o intervalo contém o zero)")
        return out

    res = {"principal_delta": comparar(d, "delta"),
           "excesso_sobre_o_controle": comparar(d, "excesso"),
           "so_limpas": comparar(d, "delta_l"),
           "volta_seguinte": comparar(d, "delta_seg")}
    res["volta_seguinte"].pop("veredito", None) if False else None
    if "veredito" in res["excesso_sobre_o_controle"] and res["excesso_sobre_o_controle"]["veredito"].startswith("não conclusivo"):
        res["excesso_sobre_o_controle"]["veredito"] = "não conclusivo (sem controle: as sessões com o engenheiro novo têm o escopo inteira)"
    res["por_tipo"] = {t: comparar(d[d["tipo"] == t], "delta") for t in sorted(d["tipo"].unique())}
    for t in res["por_tipo"].values():          # descritiva: sem veredito nos tipos
        if str(t.get("veredito", "")).startswith(("a perda", "não confirmado")):
            t["veredito"] = "descritivo (sem veredito por tipo): " + t["veredito"]
    for k in ("volta_seguinte", "so_limpas"):      # ADR 0037, 2.6: so descricao, sem veredito
        if "veredito" in res[k] and not res[k]["veredito"].startswith("descritivo"):
            res[k]["veredito"] = "descritivo (sem veredito): " + res[k]["veredito"]
    res["por_sessao"] = {s: comparar(g, "delta", bootstrap=False) for s, g in d.groupby("sessao")}
    motivo = []
    for r in d.itertuples():
        if r.delta == r.delta:
            motivo.append("usado")
        elif r.perda_N is None or r.perda_N != r.perda_N:
            motivo.append("a volta N não é completa sem rodada" if r.perda_ant is not None and r.perda_ant == r.perda_ant else "nem N nem N-1 valem")
        else:
            motivo.append("a volta N-1 não é completa sem rodada")
    res["motivos_dos_casos_perdidos"] = dict(Counter(motivo))
    res["casos_totais"] = {"com_aplicada": int(len(d)),
                           "com_perda_nas_duas_voltas": int(d["delta"].notna().sum()),
                           "sem_a_volta_valida": int(d["delta"].isna().sum()),
                           "com_controle": int(d["controle"].notna().sum()), "escopo_por_sessao": res_escopo,
                           "por_tipo": d["tipo"].value_counts().to_dict(),
                           "aplicada_ou_nao": d["aplicada"].value_counts().to_dict()}
    saida.write_text(json.dumps({"pedido": "59, Parte B: a obediência (ADR 0037, item 2)",
                                 "gerado_em": datetime.now().isoformat(timespec="seconds"),
                                 "semente": SEMENTE, "reamostragens": N, "curvas": curvas,
                                 "sessoes": sessoes, **res,
                                 "casos": d.drop(columns=["perda_N_l", "perda_ant_l", "perda_seg_l"]).to_dict("records")},
                                ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("casos_totais", "principal_delta", "excesso_sobre_o_controle", "so_limpas",
                                          "volta_seguinte", "por_tipo")}, ensure_ascii=False, indent=1))
    print(json.dumps(sessoes, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
