"""A biblioteca de estilos, Partes D e E: os agrupamentos, os criterios e o KNN (ADR 0034).

As regras estao no ADR 0034, itens 7 a 10, registradas antes das contas.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np
import pandas as pd
from scipy.stats import percentileofscore
from sklearn.cluster import KMeans
from sklearn.metrics import normalized_mutual_info_score, silhouette_score
from sklearn.mixture import GaussianMixture
from sklearn.neighbors import KNeighborsClassifier, NearestNeighbors

from .biblioteca import NOMES

SEED = 53
KS = (2, 3, 4, 5, 6)
RESAMPLES = 100
KEEP_SHARE = 0.80
SIL_MIN, SIL_RAZOAVEL = 0.25, 0.50
JACCARD_MIN = 0.60
SIZE_MIN, PILOTS_MIN = 20, 3
NMI_MAX = 0.50
TYPE_MIN_PASSAGES, TYPE_MIN_PILOTS = 40, 3
SIL_SAMPLE = 10000
KNN_KS = (3, 5, 7, 9, 11)
KNN_MARGIN = 0.10
BOOT = 1000


def ajustar(X: np.ndarray, metodo: str, k: int, cov: Optional[str] = None) -> Tuple[np.ndarray, Optional[float]]:
    if metodo == "kmeans":
        model = KMeans(n_clusters=k, n_init=20, random_state=SEED).fit(X)
        return model.labels_.astype(int), None
    model = GaussianMixture(n_components=k, covariance_type=cov, n_init=5, random_state=SEED).fit(X)
    return model.predict(X).astype(int), float(model.bic(X))


def silhueta(X: np.ndarray, labels: np.ndarray) -> Optional[float]:
    if len(np.unique(labels)) < 2:
        return None
    if len(X) > SIL_SAMPLE:
        return float(silhouette_score(X, labels, sample_size=SIL_SAMPLE, random_state=SEED))
    return float(silhouette_score(X, labels))


def jaccard_por_piloto(X: np.ndarray, pilots: np.ndarray, labels: np.ndarray, metodo: str, k: int,
                       cov: Optional[str]) -> Dict[int, Optional[float]]:
    """Hennig (2007) por subamostragem de pilotos inteiros: 100 x 80% dos pilotos, o mesmo metodo e o mesmo k."""
    rng = np.random.default_rng(SEED)
    names = np.unique(pilots)
    keep_n = max(int(round(KEEP_SHARE * len(names))), 1)
    scores: Dict[int, List[float]] = {int(c): [] for c in np.unique(labels)}
    for _ in range(RESAMPLES):
        kept = rng.choice(names, size=keep_n, replace=False)
        mask = np.isin(pilots, kept)
        if mask.sum() <= k:
            continue
        new, _ = ajustar(X[mask], metodo, k, cov)
        idx = np.flatnonzero(mask)
        new_sets = [set(idx[new == d]) for d in np.unique(new)]
        for c in scores:
            C = set(np.flatnonzero((labels == c) & mask))
            if not C:
                continue
            scores[c].append(max(len(C & D) / len(C | D) for D in new_sets))
    return {c: (float(np.mean(v)) if v else None) for c, v in scores.items()}


def frase(means: Dict[str, float]) -> str:
    """Uma frase tecnica: as duas medidas de maior |z| medio do grupo, com o sentido."""
    top = sorted(means.items(), key=lambda kv: -abs(kv[1]))[:2]
    parts = []
    for m, z in top:
        word = "acima" if z > 0 else "abaixo"
        parts.append(f"{NOMES.get(m, m)} {word} da média (z {z:+.2f})".replace(".", ","))
    return "; ".join(parts)


def _nmi(a: Sequence, b: Sequence) -> Optional[float]:
    a, b = np.asarray(a), np.asarray(b)
    if len(a) == 0 or len(np.unique(b)) < 2:
        return None
    return float(normalized_mutual_info_score(a, b, average_method="arithmetic"))


def avaliar(df: pd.DataFrame, medidas: Sequence[str], metodo: str, k: int, labels: np.ndarray,
            cov: Optional[str], bic: Optional[float], com_jaccard: bool = True) -> Dict[str, object]:
    X = df[[f"z_{m}" for m in medidas]].to_numpy(float)
    pilots = df["piloto"].to_numpy()
    sil = silhueta(X, labels)
    groups = []
    jac = jaccard_por_piloto(X, pilots, labels, metodo, k, cov) if com_jaccard else {}
    for c in sorted(np.unique(labels)):
        g = df[labels == c]
        means = {m: float(g[f"z_{m}"].mean()) for m in medidas}
        groups.append({"grupo": int(c), "passagens": int(len(g)), "pilotos": int(g["piloto"].nunique()),
                       "minhas": int((g["piloto"] == "Eduardo").sum()), "jaccard": jac.get(int(c)),
                       "media_z": {m: round(v, 3) for m, v in means.items()}, "frase": frase(means)})
    base = df["lado"].to_numpy() == "base"
    mine = df["piloto"].to_numpy() == "Eduardo"
    nmi = {"nivel": _nmi(labels[base], df.loc[base, "nivel"]),
           "carro": _nmi(labels[base], df.loc[base, "carro"]),
           "sessao": _nmi(labels[mine], df.loc[mine, "sessao"])}
    fails = []
    if sil is None or sil <= SIL_MIN:
        fails.append("silhueta")
    if com_jaccard and any(g["jaccard"] is None or g["jaccard"] < JACCARD_MIN for g in groups):
        fails.append("estabilidade")
    if any(g["passagens"] < SIZE_MIN or g["pilotos"] < PILOTS_MIN for g in groups) or len(groups) < k:
        fails.append("tamanho")
    if any(nmi[x] is not None and nmi[x] >= NMI_MAX for x in ("sessao", "carro")):
        fails.append("sessao ou carro")
    level = nmi["nivel"] is not None and nmi["nivel"] >= NMI_MAX
    if fails:
        verdict = "reprovado"
    elif level:
        verdict = "nível de desempenho"
    else:
        verdict = "aceito"
    estrutura = None if sil is None else ("razoável" if sil > SIL_RAZOAVEL else "fraca" if sil > SIL_MIN else "sem estrutura")
    return {"metodo": metodo, "k": k, "covariancia": cov, "bic": bic, "silhueta": sil, "estrutura": estrutura,
            "grupos": groups, "nmi": nmi, "nivel_falha": bool(level), "falhas": fails + (["nível"] if level else []),
            "veredito": verdict}


def agrupar_tipo(tipo: str, df: pd.DataFrame, medidas: Sequence[str]) -> Dict[str, object]:
    """Todos os metodos e todos os k de um tipo de curva (ADR 0034, itens 7 e 8)."""
    out = {"tipo": tipo, "medidas": list(medidas), "passagens": int(len(df)), "pilotos": int(df["piloto"].nunique()),
           "minhas": int((df["piloto"] == "Eduardo").sum()), "resultados": [], "gmm_todas": []}
    if len(df) < TYPE_MIN_PASSAGES or df["piloto"].nunique() < TYPE_MIN_PILOTS or not medidas:
        out["situacao"] = "amostra insuficiente"
        return out
    out["situacao"] = "agrupado"
    X = df[[f"z_{m}" for m in medidas]].to_numpy(float)
    for k in KS:
        labels, _ = ajustar(X, "kmeans", k)
        out["resultados"].append(avaliar(df, medidas, "kmeans", k, labels, None, None))
        fits = {}
        for cov in ("full", "diag"):
            lab, bic = ajustar(X, "gmm", k, cov)
            fits[cov] = (lab, bic)
            out["gmm_todas"].append({"k": k, "covariancia": cov, "bic": bic, "silhueta": silhueta(X, lab),
                                     "grupos_nao_vazios": int(len(np.unique(lab)))})
        cov = min(fits, key=lambda c: fits[c][1])
        out["resultados"].append(avaliar(df, medidas, "gmm", k, fits[cov][0], cov, fits[cov][1]))
    accepted = [r for r in out["resultados"] if r["veredito"] == "aceito"]
    if accepted:
        best = sorted(accepted, key=lambda r: (-r["silhueta"], r["k"], 0 if r["metodo"] == "kmeans" else 1))[0]
        out["escolhido"] = {"metodo": best["metodo"], "k": best["k"], "covariancia": best["covariancia"]}
    return out


def rotulos_escolhidos(df: pd.DataFrame, medidas: Sequence[str], escolhido: Dict[str, object]) -> np.ndarray:
    X = df[[f"z_{m}" for m in medidas]].to_numpy(float)
    labels, _ = ajustar(X, escolhido["metodo"], int(escolhido["k"]), escolhido.get("covariancia"))
    return labels


# ------------------------------------------------------------ o KNN ---

def _lopo(X: np.ndarray, y: np.ndarray, groups: np.ndarray, k: int) -> np.ndarray:
    pred = np.empty_like(y)
    for p in np.unique(groups):
        test = groups == p
        model = KNeighborsClassifier(n_neighbors=min(k, int((~test).sum()))).fit(X[~test], y[~test])
        pred[test] = model.predict(X[test])
    return pred


def escolher_k(X: np.ndarray, y: np.ndarray, groups: np.ndarray) -> int:
    accs = {k: float(np.mean(_lopo(X, y, groups, k) == y)) for k in KNN_KS}
    return sorted(accs, key=lambda k: (-accs[k], k))[0]


def validar_knn(X: np.ndarray, y: np.ndarray, groups: np.ndarray) -> Dict[str, object]:
    """Deixando um piloto de fora, com o k escolhido de novo dentro de cada rodada (ADR 0034, item 9)."""
    pred = np.empty_like(y)
    base = np.empty_like(y)
    chosen = {}
    for p in np.unique(groups):
        test = groups == p
        k = escolher_k(X[~test], y[~test], groups[~test])
        chosen[str(p)] = int(k)
        pred[test] = KNeighborsClassifier(n_neighbors=k).fit(X[~test], y[~test]).predict(X[test])
        values, counts = np.unique(y[~test], return_counts=True)
        base[test] = values[np.argmax(counts)]
    acc = float(np.mean(pred == y))
    acc_base = float(np.mean(base == y))
    rng = np.random.default_rng(SEED)
    names = np.unique(groups)
    boot = []
    for _ in range(BOOT):
        pick = rng.choice(names, size=len(names), replace=True)
        idx = np.concatenate([np.flatnonzero(groups == p) for p in pick])
        boot.append(float(np.mean(pred[idx] == y[idx])))
    lo, hi = np.percentile(boot, [5, 95])
    labels = np.unique(y)
    confusion = pd.crosstab(pd.Series(y, name="grupo"), pd.Series(pred, name="previsto")).reindex(index=labels, columns=labels, fill_value=0)
    ok = acc - acc_base >= KNN_MARGIN and lo > acc_base
    return {"acuracia": acc, "acuracia_classe_mais_frequente": acc_base, "intervalo_90": [float(lo), float(hi)],
            "k_por_piloto_de_fora": chosen, "aceito": bool(ok), "predito_lopo": pred,
            "matriz_de_confusao": {str(i): {str(j): int(confusion.loc[i, j]) for j in labels} for i in labels}}


def distancia_media(model_X: np.ndarray, query: np.ndarray, k: int, excluir_si: bool = False) -> np.ndarray:
    nn = NearestNeighbors(n_neighbors=k + (1 if excluir_si else 0)).fit(model_X)
    d, _ = nn.kneighbors(query)
    return d[:, 1:].mean(axis=1) if excluir_si else d.mean(axis=1)


def perfil(labels_pred: np.ndarray, sessions: np.ndarray, grupos: Sequence[int], min_por_sessao: int = 10) -> Dict[str, object]:
    total = pd.Series(labels_pred).value_counts(normalize=True).reindex(grupos, fill_value=0.0)
    per, tvd = {}, []
    for s in sorted(set(sessions)):
        m = sessions == s
        if m.sum() < min_por_sessao:
            continue
        prof = pd.Series(labels_pred[m]).value_counts(normalize=True).reindex(grupos, fill_value=0.0)
        per[str(s)] = {"passagens": int(m.sum()), **{str(g): round(float(prof[g]), 4) for g in grupos}}
        tvd.append(0.5 * float(np.abs(prof - total).sum()))
    return {"todas": {str(g): round(float(total[g]), 4) for g in grupos}, "por_sessao": per,
            "estabilidade": None if not tvd else round(1.0 - float(np.mean(tvd)), 4)}


# ------------------------------------------------------------ item 10 ---

def percentis(df: pd.DataFrame, medidas: Sequence[str], quem: str) -> Dict[str, object]:
    """A mediana do z de `quem` e o percentil dela entre as passagens de cada nivel da base."""
    base = df[df["lado"] == "base"]
    sel = df[df["quem"] == quem]
    out = {"passagens": int(len(sel)), "medidas": {}}
    for m in medidas:
        col = f"z_{m}"
        med = float(sel[col].median()) if len(sel) else None
        entry = {"mediana_z": None if med is None else round(med, 3), "percentil_por_nivel": {}}
        for lvl, g in base.groupby("nivel"):
            entry["percentil_por_nivel"][lvl] = None if med is None else round(float(percentileofscore(g[col].dropna(), med, kind="mean")), 1)
        out["medidas"][m] = entry
    return out
