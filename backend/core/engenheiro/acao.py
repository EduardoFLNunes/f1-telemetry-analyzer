"""A acao do piloto com a intensidade (ADR 0033, decisoes de 02/12 a tarde, itens 7 a 12).

* **A intensidade do freio** sai da desaceleracao medida na volta de referencia, nunca da forma do pedal da IA
  (ADR 0032, item 5): `-v dv/ds / g` pela velocidade e pela distancia da grade, com media movel de 10 m; o pico vai
  da saida do trecho anterior ao apice da curva. Os limites sao relativos ao pico da volta inteira (o maior pico das
  curvas): forte a partir de 70 %, medio de 40 % a 70 %, leve abaixo de 40 %.
* **A marcha:** "reduza para a <marcha>" quando a menor marcha da referencia, da frenagem ao apice, e mais baixa que
  a marcha no comeco da frenagem.
"""
from __future__ import annotations

from typing import Any, Dict, Optional, Sequence

import numpy as np

from . import regras as R

G = 9.81
MEDIA_MOVEL_M = 10.0
FORTE, MEDIO = 0.70, 0.40
ORDINAIS = {1: "primeira", 2: "segunda", 3: "terceira", 4: "quarta", 5: "quinta", 6: "sexta", 7: "sétima",
            8: "oitava"}


def desaceleracao(grade: Dict[str, np.ndarray], track) -> np.ndarray:
    """A desaceleracao longitudinal em g, positiva quando o carro perde velocidade, em cada ponto da grade."""
    v = np.nan_to_num(np.asarray(grade["velocidade"], float)) / 3.6
    s = np.asarray(track.s, float)
    if v.size < 3 or v.size != s.size:
        return np.zeros(v.size)
    dvds = np.gradient(v, s)
    a = -(v * dvds) / G
    passo = float(np.median(np.diff(s))) if s.size > 1 else 1.0
    n = max(1, int(round(MEDIA_MOVEL_M / max(passo, 1e-6))))
    return np.convolve(a, np.ones(n) / n, mode="same")


def _janela(track, a: float, b: float) -> np.ndarray:
    s = np.asarray(track.s, float)
    L = float(track.length)
    a, b = float(a) % L, float(b) % L
    return np.flatnonzero((s >= a) & (s <= b)) if a <= b else np.flatnonzero((s >= a) | (s <= b))


def pico_na_curva(dec: np.ndarray, track, trechos: Sequence[Any], k: int) -> float:
    idx = _janela(track, R.inicio_da_busca_da_freada(trechos, k), float(trechos[k].apice_s))
    return float(np.max(dec[idx])) if len(idx) else 0.0


def pico_da_volta(dec: np.ndarray, track, trechos: Sequence[Any]) -> float:
    picos = [pico_na_curva(dec, track, trechos, k) for k, t in enumerate(trechos) if t.tem_curva]
    return max([p for p in picos if np.isfinite(p)] or [0.0])


def classe(pico: float, pico_volta: float) -> str:
    """forte, medio ou leve, pelo pico da curva contra o pico da volta."""
    if pico_volta <= 0:
        return "forte"
    r = float(pico) / float(pico_volta)
    return "forte" if r >= FORTE else ("médio" if r >= MEDIO else "leve")


def marcha_para_reduzir(grade: Dict[str, np.ndarray], track, s_freada: Optional[float], s_apice: float) -> Optional[int]:
    """A menor marcha da frenagem ao apice, se for mais baixa que a do comeco da frenagem; None sem marcha."""
    m = grade.get("marcha")
    if m is None or s_freada is None:
        return None
    m = np.asarray(m, float)
    idx = _janela(track, float(s_freada), float(s_apice))
    if not len(idx):
        return None
    vals = m[idx]
    vals = vals[np.isfinite(vals) & (vals > 0)]
    if not len(vals):
        return None
    inicio, menor = int(vals[0]), int(vals.min())
    return menor if menor < inicio else None


def da_curva(grade: Dict[str, np.ndarray], track, trechos: Sequence[Any], k: int, s_freada: Optional[float],
             dec: Optional[np.ndarray] = None, pico_volta: Optional[float] = None) -> Dict[str, Any]:
    """A intensidade (o pico e a classe) e a marcha da curva `k`, na grade `grade` (a referencia do trecho)."""
    dec = desaceleracao(grade, track) if dec is None else dec
    pv = pico_da_volta(dec, track, trechos) if pico_volta is None else float(pico_volta)
    p = pico_na_curva(dec, track, trechos, k)
    return {"picoG": round(p, 2), "picoDaVoltaG": round(pv, 2), "classe": classe(p, pv),
            "marcha": marcha_para_reduzir(grade, track, s_freada, float(trechos[k].apice_s))}


def freie(classe_: str) -> str:
    return f"freie {classe_}"


def reduza(marcha: Optional[int]) -> Optional[str]:
    return f"reduza para a {ORDINAIS.get(int(marcha), str(marcha))}" if marcha else None
