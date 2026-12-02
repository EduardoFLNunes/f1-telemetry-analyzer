"""Pedido 53, Parte I: o valor de cada item do anexo A, nas saidas da origem (25/10) e nas da reconferencia."""
import json
import sys
from pathlib import Path

import pandas as pd

ORIGEM = Path(r"C:\Users\Dokas\Desktop\f1-telemetry-analyzer\data\ml\modelo2")
AGORA = Path(__file__).resolve().parents[3] / "data" / "ml" / "reconferencia_modelo2" / "rodada1_store_atual"


def itens(R: Path) -> dict:
    out = {}
    E = json.load(open(R / "erros_por_sessao.json", encoding="utf-8"))
    T = json.load(open(R / "tecnicas.json", encoding="utf-8"))
    S = json.load(open(R / "estilo.json", encoding="utf-8"))
    L = json.load(open(R / "modelo_leve.json", encoding="utf-8"))
    K = json.load(open(R / "rotulagem_gabarito.json", encoding="utf-8"))
    P = pd.read_parquet(R / "passagens.parquet")

    def explica(curva, det):
        r = []
        for s in E["sessoes"]:
            for it in s["itens_sem_peso_informativo"]:
                at = it.get("atribuicao") or {}
                ex = at.get("explica")
                exd = ex.get("detector") if isinstance(ex, dict) else ex
                if it["curva"] == curva and exd == det:
                    d = [c for c in at.get("conferidos", []) if c["detector"] == det]
                    r.append({"sessao": s["sessao"], "fase": it["fase_sintoma"], "diferenca": d[0]["diferenca"] if d else None,
                              "desvios": d[0]["diferenca_em_desvios"] if d else None})
        return r
    out["A1"] = explica("C04-esq", "F1")
    out["A2"] = explica("C10-dir", "M5")
    out["A3"] = explica("C01-esq", "E3")
    fr = pd.DataFrame(T["fracoes"])

    def frac(det, quem, curva):
        r = fr[(fr.detector == det) & (fr.quem == quem) & (fr.curva == curva)]
        return None if r.empty else float(r.fracao_aplica.iloc[0])
    out["A4"] = {c: {"freia_ia": round(float(P[(P.curva == c) & (P.origem == "ia")].freia.mean()), 3),
                     "freia_eu": round(float(P[(P.curva == c) & (P.origem == "humano")].freia.mean()), 3),
                     "F2_ia": frac("F2", "ia", c), "F2_eu": frac("F2", "piloto", c)} for c in ("C02-dir", "C06-dir", "C08-esq")}
    f2 = [x["curva"] for x in T["listas"] if x["lista"] == "ia_aplica_piloto_nao" and x["detector"] == "F2"]
    tp = P[P.curva.isin(f2)]
    out["A5"] = {"curvas": f2, "ia_mediana_s": round(float(tp[tp.origem == "ia"].t_pico.median()), 2),
                 "eu_mediana_s": round(float(tp[tp.origem == "humano"].t_pico.median()), 2)}
    m5 = [x["curva"] for x in T["listas"] if x["detector"] == "M5" and x["lista"] != "ia_aplica_piloto_nao"]
    out["A6"] = {"curvas": m5, "eu": {c: frac("M5", "piloto", c) for c in m5}, "ia": {c: frac("M5", "ia", c) for c in m5}}
    out["A7"] = T["verificacoes_da_ia"]["fracao_de_pedal_intermediario"]

    def dims(e):
        return {m: x for d in e["dimensoes"].values() for m, x in d.items()}
    tot = {(e["tipo"], e["quem"]): dims(e) for e in S["total"]}
    out["A8"] = {t: {m: (tot[(t, "ia")][m]["z"], tot[(t, "piloto")][m]["z"]) for m in ("apice_ao_pleno_s", "plato_s", "vmin_sobre_ventrada", "vmin_posicao")
                     if m in tot[(t, "ia")]} for t in ("lenta", "media")}
    cols = ("plato_s", "pico_fracao", "taxa_soltura", "acelerador_min_antes", "taxa_entrada", "apice_ao_pleno_s")
    zs = [dims(e)[m]["z"] for e in S["piloto_por_sessao"] if e["tipo"] == "lenta" for m in cols if dims(e).get(m) and dims(e)[m]["z"] is not None]
    out["A9"] = {"z_min": min(zs), "z_max": max(zs), "medidas": list(cols), "tipo": "lenta"}
    out["A10"] = {e["sessao"]: dims(e)["apice_ao_pleno_s"]["mediana"] for e in S["piloto_por_sessao"] if e["tipo"] == "lenta"}
    out["A11"] = {x["curva"]: x["r2_deixando_uma_sessao_de_fora"] for x in L}
    est = {}
    for x in L:
        for c in x["coeficientes"]:
            if c.get("sinal_estavel"):
                est.setdefault(c["entrada"], []).append((x["curva"], "+" if c["s_por_desvio"] > 0 else "-"))
    out["A12"] = {m: est.get(m) for m in ("sem_pedal_s", "uso_aderencia")}
    c01 = [x for x in L if x["curva"] == "C01-esq"][0]
    out["A13"] = [c for c in c01["coeficientes"] if c["entrada"] == "sobreposicao_s"]
    out["A14"] = len(K)
    return out


if __name__ == "__main__":
    o, n = itens(ORIGEM), itens(AGORA)
    for k in o:
        print(k, "igual" if o[k] == n[k] else "DIFERENTE", "|", json.dumps(n[k], ensure_ascii=False, default=str)[:400])
    (AGORA.parent / "itens_anexo_a.json").write_text(json.dumps({"origem": o, "agora": n}, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
