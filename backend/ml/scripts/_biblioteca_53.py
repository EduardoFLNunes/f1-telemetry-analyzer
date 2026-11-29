"""Pedido 53, Parte E e os numeros: a biblioteca, o KNN, os perfis, as posicoes continuas e o que fica a parte.

Le `data/ml/biblioteca_estilos/` (as passagens e os agrupamentos) e grava `parte_e.json`.
"""

import json
import sys
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BACKEND))
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from ml.modelo2 import agrupamento as ag  # noqa: E402
from ml.modelo2.biblioteca import MEDIDAS  # noqa: E402

OUT = BACKEND.parent / "data" / "ml" / "biblioteca_estilos"
MARCA_IA = "pedais do controlador da IA (ADR 0032, item 5): posicionada, nunca usada para formar os grupos"


def _clean(v):
    if isinstance(v, dict):
        return {str(k): _clean(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [_clean(x) for x in v]
    if isinstance(v, np.floating):
        return None if not np.isfinite(v) else float(v)
    if isinstance(v, float):
        return None if not np.isfinite(v) else v
    if isinstance(v, np.integer):
        return int(v)
    if isinstance(v, np.ndarray):
        return _clean(v.tolist())
    return v


def main():
    pz = pd.read_parquet(OUT / "passagens_z.parquet")
    vec = json.loads((OUT / "vetores.json").read_text())
    R = {t["tipo"]: t for t in json.loads((OUT / "agrupamentos.json").read_text(encoding="utf-8"))}
    out = {"tipos_com_grupo_aceito": [], "biblioteca": {}, "percentis_informativos": {}, "a_parte": {}}
    for tipo, res in sorted(R.items()):
        meds = vec[tipo]["medidas"]
        cols = [f"z_{m}" for m in meds]
        typed = pz[(pz.tipo == tipo) & pz.no_vetor].reset_index(drop=True)
        lib = typed[typed.forma_grupos].reset_index(drop=True)
        if res.get("escolhido"):
            out["tipos_com_grupo_aceito"].append(tipo)
            esc = res["escolhido"]
            y = ag.rotulos_escolhidos(lib, meds, esc)
            X = lib[cols].to_numpy(float)
            groups = lib["piloto"].to_numpy()
            v = ag.validar_knn(X, y, groups)
            k_final = ag.escolher_k(X, y, groups)
            lib_d = ag.distancia_media(X, X, k_final, excluir_si=True)
            limiar = float(np.percentile(lib_d, 95))
            entry = {"escolhido": esc, "k_final": int(k_final), "limiar_p95": limiar,
                     "validacao": {k: x for k, x in v.items() if k != "predito_lopo"},
                     "nmi_grupo_lado": ag._nmi(y, lib["lado"].to_numpy()),
                     "grupos": sorted({int(g) for g in y})}
            grupos = entry["grupos"]
            # o meu perfil: a predicao do KNN treinado sem mim, contra a biblioteca sem mim
            mine = lib["piloto"].to_numpy() == "Eduardo"
            if mine.any():
                Xo, yo = X[~mine], y[~mine]
                k_me = ag.escolher_k(Xo, yo, groups[~mine])
                from sklearn.neighbors import KNeighborsClassifier
                model = KNeighborsClassifier(n_neighbors=k_me).fit(Xo, yo)
                pred = model.predict(X[mine])
                dist = ag.distancia_media(Xo, X[mine], k_me)
                lim_o = float(np.percentile(ag.distancia_media(Xo, Xo, k_me, excluir_si=True), 95))
                nc = dist > lim_o
                prof = ag.perfil(pred[~nc], lib.loc[mine, "sessao"].to_numpy()[~nc], grupos)
                entry["meu_perfil"] = {"k": int(k_me), "limiar_p95": lim_o, "passagens": int(mine.sum()),
                                       "nao_conclusivas": int(nc.sum()), "fracao_nao_conclusiva": float(nc.mean()),
                                       "grupo_do_agrupamento": {str(g): int((y[mine] == g).sum()) for g in grupos},
                                       **prof}
            # a IA do jogo e a volta do modelo: o KNN da biblioteca inteira
            from sklearn.neighbors import KNeighborsClassifier
            model = KNeighborsClassifier(n_neighbors=k_final).fit(X, y)
            for quem in ("IA do jogo", "volta do modelo"):
                q = typed[typed.quem == quem]
                if q.empty:
                    continue
                Xq = q[cols].to_numpy(float)
                pred = model.predict(Xq)
                dist = ag.distancia_media(X, Xq, k_final)
                nc = dist > limiar
                prof = ag.perfil(pred[~nc], q["sessao"].to_numpy()[~nc], grupos, min_por_sessao=1)
                entry[quem] = {"marca": MARCA_IA, "passagens": int(len(q)), "nao_conclusivas": int(nc.sum()),
                               "fracao_nao_conclusiva": float(nc.mean()), "previsto": [int(p) for p in pred],
                               "distancia_media": [float(d) for d in dist], **prof}
            out["biblioteca"][tipo] = entry
        # as posicoes continuas (item 10), informativas onde ha grupo aceito
        perc = {}
        for quem in ("Eduardo", "IA do jogo", "volta do modelo"):
            if (typed.quem == quem).any():
                perc[quem] = ag.percentis(typed, meds, quem)
                if quem != "Eduardo":
                    perc[quem]["marca"] = MARCA_IA
        if (typed.quem == "Eduardo").any():
            per_s = {}
            mine_df = typed[typed.quem == "Eduardo"]
            for s, g in mine_df.groupby("sessao"):
                sub = pd.concat([typed[typed.lado == "base"], g])
                per_s[str(s)] = ag.percentis(sub, meds, "Eduardo")
            perc["Eduardo_por_sessao"] = per_s
        out["percentis_informativos"][tipo] = perc
    # a parte: o tempo relativo, o uso relativo da aderencia e a consistencia, por nivel e para mim e a IA
    pz["aderencia_rel"] = pd.to_numeric(pz["aderencia_p95_g"], errors="coerce") / pd.to_numeric(pz["ref_aderencia_p95_g"], errors="coerce")
    quem_nivel = np.where(pz["lado"] == "base", pz["nivel"].astype(str), pz["quem"])
    pz["grupo_a_parte"] = quem_nivel
    adh = pz.groupby("grupo_a_parte")["aderencia_rel"].median().to_dict()
    cons = {}
    for g, d in pz[pz.quem != "volta do modelo"].groupby("grupo_a_parte"):
        sd = d.groupby(["piloto", "curva_id"])[list(MEDIDAS)].agg(lambda s: pd.to_numeric(s, errors="coerce").std(ddof=1))
        cons[g] = {m: (None if sd[m].dropna().empty else float(sd[m].dropna().median())) for m in MEDIDAS}
    vb = pd.read_parquet(OUT / "voltas_base.parquet")
    vb = vb[vb.valida]
    ref = vb[vb.referencia].set_index(["carro", "pista"])["tempo_s"]
    vb["r"] = [t / ref[(c, p)] for t, c, p in zip(vb.tempo_s, vb.carro, vb.pista)]
    lv = pz[pz.lado == "base"].drop_duplicates("piloto").set_index("piloto")["nivel"]
    vb["nivel"] = vb.piloto.map(lv)
    tempo = vb.groupby("nivel")["r"].median().to_dict()
    vn = pd.read_parquet(OUT / "voltas_nosso.parquet")
    ref_ours = 84.551581
    tempo["Eduardo"] = float((vn[vn.origem == "humano"].tempo_s / ref_ours).median())
    tempo["IA do jogo"] = float((vn[vn.origem == "ia"].tempo_s / ref_ours).median())
    out["a_parte"] = {"tempo_relativo_mediana": tempo, "aderencia_relativa_mediana": adh, "consistencia_mediana_dp": cons}
    (OUT / "parte_e.json").write_text(json.dumps(_clean(out), indent=1, ensure_ascii=False), encoding="utf-8")
    for tipo, e in out["biblioteca"].items():
        v = e["validacao"]
        print(tipo, "acc", round(v["acuracia"], 3), "base", round(v["acuracia_classe_mais_frequente"], 3), "ic", np.round(v["intervalo_90"], 3),
              "aceito", v["aceito"], "nmi_lado", e["nmi_grupo_lado"] and round(e["nmi_grupo_lado"], 3))
        if "meu_perfil" in e:
            mp = e["meu_perfil"]
            print("  meu perfil", mp["todas"], "estab", mp["estabilidade"], "nc", round(mp["fracao_nao_conclusiva"], 3), "sessoes", len(mp["por_sessao"]))
        for q in ("IA do jogo", "volta do modelo"):
            if q in e:
                print("  ", q, e[q]["todas"], "nc", e[q]["nao_conclusivas"], "/", e[q]["passagens"])
    print(json.dumps(_clean(out["a_parte"]["tempo_relativo_mediana"]), ensure_ascii=False))


if __name__ == "__main__":
    main()
