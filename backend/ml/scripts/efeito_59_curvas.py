"""Pedido 59, Parte C: as curvas instruidas contra as de controle, por tipo de curva e de instrucao (ADR 0037, item 3).

So descreve. Le os JSON do pedido 57 (voltas e perdas por curva da ABBA e da retencao) e os registros do engenheiro.
O tipo da curva vem da volta do modelo, pela regra fixa do ADR 0037 (delta V >= 80: forte; 30 a 80: leve; < 30: apoio).

Uso: python -I efeito_59_curvas.py <pasta de trabalho> <json 57 abba> <json 57 retencao> <json de saida>
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import historico_55_analise as H  # noqa: E402
import efeito_59_obediencia as O  # noqa: E402

import numpy as np  # noqa: E402

CORTE_FORTE, CORTE_LEVE = 80.0, 30.0
MIN = 5
DECLARADAS = {"Ferradura": "C06", "Junção": "C12", "S do Senna": "C01"}      # atrapalhou, atrapalhou, ajudou
DECLARACAO = {"Ferradura": "atrapalhou", "Junção": "atrapalhou", "S do Senna": "ajudou"}


def tipos_de_curva():
    import historico_55_ler as L
    geo = L.load_geometry()
    segs = L.corner_segments(geo, L.detect_corners(geo))
    m = json.loads(L.VOLTA_DO_MODELO.read_text(encoding="utf-8"))["grade"]
    v = np.asarray(m["speed_kmh"], float)
    passo = float(m["passo_m"])
    n = v.size
    out = {}
    for sg in segs:
        nome = sg.corner.label[:3]
        i0, i1 = int(round(sg.start_s / passo)) % n, int(round(sg.end_s / passo)) % n
        idx = np.arange(i0, i1 + 1) if i1 >= i0 else np.concatenate([np.arange(i0, n), np.arange(0, i1 + 1)])
        vs = v[idx]
        k = int(np.argmin(vs))
        dv = float(vs[:k + 1].max() - vs[k])
        out[nome] = {"dV_kmh": round(dv, 1), "v_min_kmh": round(float(vs[k]), 1),
                     "tipo": "frenagem forte" if dv >= CORTE_FORTE else ("frenagem leve" if dv >= CORTE_LEVE else "de apoio")}
    return out


def tipos_de_instrucao(sessoes):
    """Os tipos de instrucao recebidos por curva, pelos casos com aplicada (ADR 0037, 2.7) e pelas falas."""
    por = defaultdict(lambda: defaultdict(int))
    for sid in sessoes:
        casos, *_ = O.ler_registro(sid)
        for (_n, trecho), c in casos.items():
            por[trecho][c["tipo"]] += 1
    return {k: dict(v) for k, v in por.items()}


def ganhos(voltas, fase_a, fase_b, curvas, col):
    """Por curva: a mediana da perda na fase_a menos a da fase_b (positivo: fase_b menos perda)."""
    ga = [v["perdas"] for v in voltas if v["fase"] == fase_a and v[col]]
    gb = [v["perdas"] for v in voltas if v["fase"] == fase_b and v[col]]
    A, B = np.array(ga, float), np.array(gb, float)
    return {"voltas": [len(ga), len(gb)],
            "por_curva": {c[:3]: {"a_s": round(float(np.median(A[:, k])), 3), "b_s": round(float(np.median(B[:, k])), 3),
                                  "ganho_s": round(float(np.median(A[:, k]) - np.median(B[:, k])), 3)} for k, c in enumerate(curvas)}}


def agrupar(por_curva, curvas_do_grupo):
    xs = [por_curva[c]["ganho_s"] for c in curvas_do_grupo if c in por_curva]
    return {"curvas": list(curvas_do_grupo), "n": len(xs),
            "mediana_do_ganho_s": round(float(np.median(xs)), 3) if xs else None,
            "soma_do_ganho_s": round(float(np.sum(xs)), 3) if xs else None}


def main():
    trabalho, abba_json, ret_json, saida = (Path(x) for x in sys.argv[1:5])
    if H.acs_aberto():
        raise SystemExit("PARADO: o acs.exe esta aberto; rode de novo quando ele fechar")
    a = json.loads(abba_json.read_text(encoding="utf-8"))
    r = json.loads(ret_json.read_text(encoding="utf-8"))
    curvas = a["curvas"]
    tipo = tipos_de_curva()
    instr_b = tipos_de_instrucao([a["blocos_dados"]["B1"], a["blocos_dados"]["B2"]])
    instr_ret = tipos_de_instrucao(r["sessoes"]["INSTR"].split(","))
    for v in a["voltas"]:
        v["fase"] = "A" if v["bloco"].startswith("A") else "B"
    aa = {col: ganhos(a["voltas"], "A", "B", curvas, col) for col in ("completa_conta", "limpa_conta")}
    rr = {col: ganhos(r["voltas"], "A1", "retencao", curvas, col) for col in ("completa_conta", "limpa_conta")}
    ins_abba, ins_ret = set(a["instruidas"]), set(r["instruidas"])
    res = {"pedido": "59, Parte C (ADR 0037, item 3): só descrição", "gerado_em": datetime.now().isoformat(timespec="seconds"),
           "tipos_de_curva": tipo, "corte_dV_kmh": {"forte": CORTE_FORTE, "leve": CORTE_LEVE},
           "instruidas_abba": sorted(ins_abba), "instruidas_retencao": sorted(ins_ret),
           "tipos_de_instrucao_abba": instr_b, "tipos_de_instrucao_retencao": instr_ret,
           "abba": {}, "retencao": {}}
    for nome, bloco, ins, instr in (("abba", aa, ins_abba, instr_b), ("retencao", rr, ins_ret, instr_ret)):
        for col, g in bloco.items():
            pc = g["por_curva"]
            quadro = {"voltas_por_fase": g["voltas"], "por_curva": pc, "por_tipo_de_curva": {}, "por_tipo_de_instrucao": {}}
            for t in ("frenagem forte", "frenagem leve", "de apoio"):
                ci = [c for c in pc if tipo[c]["tipo"] == t and c in ins]
                cc = [c for c in pc if tipo[c]["tipo"] == t and c not in ins]
                quadro["por_tipo_de_curva"][t] = {"instruidas": agrupar(pc, ci), "controle": agrupar(pc, cc)}
            for ti in sorted({x for d in instr.values() for x in d}):
                quadro["por_tipo_de_instrucao"][ti] = agrupar(pc, [c for c, d in instr.items() if ti in d])
            quadro["menos_de_5_voltas"] = bool(min(g["voltas"]) < MIN)
            quadro["leitura"] = ("descritivo: alguma fase tem menos de 5 voltas" if quadro["menos_de_5_voltas"]
                                 else "descritivo (a Parte C não declara nada confirmado; os intervalos são os do pedido 57)")
            quadro["declaradas_pelo_eduardo"] = {n: {"curva": c, "disse": DECLARACAO[n], "tipo_de_curva": tipo[c]["tipo"],
                                                    "instruida": c in ins, "ganho": pc[c]} for n, c in DECLARADAS.items()}
            res[nome][col] = quadro
    saida.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"tipos": {k: (v["tipo"], v["dV_kmh"]) for k, v in tipo.items()},
                      "instr_abba": instr_b, "instr_ret": instr_ret}, ensure_ascii=False, indent=1))
    for nome in ("abba", "retencao"):
        q = res[nome]["completa_conta"]
        print(nome, q["voltas_por_fase"], json.dumps(q["por_tipo_de_curva"], ensure_ascii=False))
        print(json.dumps(q["por_tipo_de_instrucao"], ensure_ascii=False))
        print(json.dumps(q["declaradas_pelo_eduardo"], ensure_ascii=False))


if __name__ == "__main__":
    main()
