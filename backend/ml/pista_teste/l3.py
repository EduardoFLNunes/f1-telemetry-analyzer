"""A L3 e o teste dela contra a L2 (pedido 60; ADR 0038).

* **a escolha:** em cada trecho, a linha do projeto ja testada no jogo que
  minimiza a soma das diferencas medidas contra a L2, mais uma penalidade por
  emenda; uma emenda so vale com as duas linhas a 1,0 m ou menos uma da outra
  no ponto dela (o ponto de `ml.optimization.montagem.montar`);
* **o veredito:** a mediana das voltas validas da L3 menos a das voltas dos dois
  blocos de L2 juntos, com o IC de 95% (semente 60).
"""

from __future__ import annotations

from typing import Dict, List, Mapping, Sequence

import numpy as np

from ..optimization import montagem as MO

BASE = "L2"
FONTES = ("L2", "C2", "C3", "C4", "L1")     # a ordem decide os empates
PENALIDADE_DA_EMENDA_S = 0.05
DISTANCIA_MAX_NA_EMENDA_M = 1.0
SEMENTE = 60
MINIMO_DE_VALIDAS = 5
ORDEM_DOS_BLOCOS = ("C0", "L2", "L3", "L2", "C0")


def diferencas_por_trecho(conta49: Mapping, resultado50: Mapping) -> Dict[str, List[float]]:
    """`d(X,k)` do item 1: a diferenca de cada linha testada contra os C0 do proprio teste."""
    out: Dict[str, List[float]] = {}
    for x in ("C2", "C3", "C4"):
        a = conta49["comparacoes"][f"{x} contra C0"]
        b = conta49["comparacoes"][f"{x} contra C0 final"]
        out[x] = [0.5 * (_dif(p) + _dif(q)) for p, q in zip(_linhas(a), _linhas(b))]
    for x in ("L1", "L2"):
        out[x] = [0.5 * (t["contra_c0_antes"]["diferenca_s"] + t["contra_c0_depois"]["diferenca_s"])
                  for t in resultado50["por_trecho"][x]]
    return out


def _linhas(comparacao) -> Sequence[Mapping]:
    if isinstance(comparacao, dict):
        return comparacao.get("por_trecho") or comparacao["trechos"]
    return comparacao


def _dif(item: Mapping) -> float:
    return float(item["diferenca_s"] if "diferenca_s" in item else item["diferenca_medianas_s"])


def distancias_nas_emendas(track_s, comprimento: float, trechos, laterais: Mapping[str, np.ndarray]) -> Dict[tuple, float]:
    """{(a, b, k): distancia entre as linhas a e b no ponto da emenda do trecho k para o seguinte}."""
    K = len(trechos)
    out: Dict[tuple, float] = {}
    for a in laterais:
        for b in laterais:
            if a == b:
                continue
            for k in range(K):
                escolha = [b] * K
                escolha[k] = a
                entre = f"{trechos[k].nome}/{trechos[(k + 1) % K].nome}"
                for e in MO.montar(track_s, comprimento, trechos, escolha, laterais)["emendas"]:
                    if e["entre"] == entre:
                        out[(a, b, k)] = float(e["distancia_entre_as_linhas_no_centro_m"])
    return out


def escolher(d: Mapping[str, Sequence[float]], distancias: Mapping[tuple, float],
             penalidade: float = PENALIDADE_DA_EMENDA_S, maximo_m: float = DISTANCIA_MAX_NA_EMENDA_M,
             fontes: Sequence[str] = FONTES, base: str = BASE) -> Dict[str, object]:
    """Programacao dinamica sobre a volta fechada. Empate: menos emendas e, depois, mais trechos da base."""
    fontes = [f for f in fontes if f in d]
    K = len(d[base])
    ganho = {f: [float(d[f][k]) - float(d[base][k]) for k in range(K)] for f in fontes}

    def passo(a: str, b: str, k: int):
        """O custo de ir de `a` (trecho k) para `b` (trecho k+1), ou None se a emenda nao pode."""
        if a == b:
            return 0.0, 0
        if distancias.get((a, b, k), np.inf) > maximo_m:
            return None
        return penalidade, 1

    melhor = None
    for primeiro in fontes:
        estado = {primeiro: ((ganho[primeiro][0], 0, int(primeiro != base)), [primeiro])}
        for k in range(1, K):
            novo = {}
            for b in fontes:
                for a, ((custo, emendas, fora), caminho) in estado.items():
                    p = passo(a, b, k - 1)
                    if p is None:
                        continue
                    chave = (round(custo + p[0] + ganho[b][k], 9), emendas + p[1], fora + int(b != base))
                    if b not in novo or chave < novo[b][0]:
                        novo[b] = (chave, caminho + [b])
            estado = novo
        for a, ((custo, emendas, fora), caminho) in estado.items():
            p = passo(a, primeiro, K - 1)
            if p is None:
                continue
            chave = (round(custo + p[0], 9), emendas + p[1], fora)
            if melhor is None or chave < melhor[0]:
                melhor = (chave, caminho)
    (custo, emendas, fora), caminho = melhor      # a propria base sempre fecha a volta
    return {"escolha": caminho, "custo_s": float(custo), "emendas": int(emendas), "trechos_trocados": int(fora),
            "soma_dos_ganhos_s": float(sum(ganho[f][k] for k, f in enumerate(caminho)))}


def veredito(l3: Sequence[float], l2_antes: Sequence[float], l2_depois: Sequence[float],
             troca_pegou: bool = True) -> Dict[str, object]:
    """ADR 0038, item 3. Cada lista: os tempos (s) das voltas validas entre as 7 que contam do bloco."""
    from .etapas import bootstrap_diferenca

    l3, a, d = (np.asarray(x, float) for x in (l3, l2_antes, l2_depois))
    out: Dict[str, object] = {"validas": {"l3": int(l3.size), "l2_antes": int(a.size), "l2_depois": int(d.size)}}
    if not troca_pegou:
        out["veredito"] = "fora do veredito: a troca nao pegou"
        return out
    if min(out["validas"].values()) < MINIMO_DE_VALIDAS:
        out["veredito"] = "nao conclusivo (voltas validas insuficientes)"
        return out
    dif = bootstrap_diferenca(l3, np.r_[a, d], semente=SEMENTE)
    m, ma, md = float(np.median(l3)), float(np.median(a)), float(np.median(d))
    out.update({"diferenca": dif, "mediana_s": {"l3": m, "l2_antes": ma, "l2_depois": md}})
    if dif["ic95_superior_s"] < 0 and m < ma and m < md:
        out["veredito"] = "a L3 e mais rapida que a L2"
    elif dif["ic95_inferior_s"] > 0 and m > ma and m > md:
        out["veredito"] = "a L3 e mais lenta"
    else:
        out["veredito"] = "nao confirmado"
    return out
