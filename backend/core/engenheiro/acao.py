"""A acao do piloto com a intensidade (ADR 0033, decisoes de 02/12 a tarde, itens 7 a 12).

* **A intensidade do freio** (emenda de 10/12, pedido 58) e a fracao da velocidade que a curva manda tirar, da
  frenagem a minima, so pela velocidade (nenhum pedal da IA; ADR 0032, item 5): forte a partir de 40 %, medio de
  30 % a 40 %, leve de 15 % a 30 %, so um toque abaixo disso. Sem velocidade, nao ha classe (nunca "forte" por
  padrao). O pico de desaceleracao fica so como medida: ele satura em toda freada e nao separava as curvas.
* **Aliviar:** se a referencia ainda tem o freio apertado 10 m ou mais depois da entrada, "soltando aos poucos".
* **A marcha:** "reduza para a <marcha>" quando a menor marcha da referencia, da frenagem ao apice, e mais baixa que
  a marcha no comeco da frenagem.
"""
from __future__ import annotations

from typing import Any, Dict, Optional, Sequence

import numpy as np

from . import regras as R

G = 9.81
MEDIA_MOVEL_M = 10.0
FORTE, MEDIO, LEVE = 0.40, 0.30, 0.15     # a fracao da velocidade que a curva manda tirar
SOLTA_DEPOIS_DA_ENTRADA_M = 10.0
TOQUE = "toque"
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


def classe(v_na_freada: Optional[float], v_minima: Optional[float]) -> Optional[str]:
    """forte, médio, leve ou toque, pela fracao da velocidade que a curva tira. None sem as velocidades."""
    try:
        v0, v1 = float(v_na_freada), float(v_minima)
    except (TypeError, ValueError):
        return None
    if not (np.isfinite(v0) and np.isfinite(v1)) or v0 <= 0:
        return None
    r = (v0 - v1) / v0
    return "forte" if r >= FORTE else ("médio" if r >= MEDIO else ("leve" if r >= LEVE else TOQUE))


def um_abaixo(classe_: Optional[str]) -> Optional[str]:
    """A classe seguinte para baixo (a cautela depois de um erro repetido)."""
    return {"forte": "médio", "médio": "leve", "leve": "leve", TOQUE: TOQUE}.get(classe_ or "", classe_)


def velocidades(grade: Dict[str, np.ndarray], track, s_freada: float, s_ate: float) -> tuple:
    """(a velocidade no ponto de frenagem, a minima dali ate `s_ate`) em km/h."""
    v = np.asarray(grade["velocidade"], float)
    idx = _janela(track, float(s_freada), float(s_ate))
    if not len(idx) or not np.isfinite(v[idx]).any():
        return None, None
    return float(v[int(track.index_of(float(s_freada)))]), float(np.nanmin(v[idx]))


def solta_depois_da_entrada(grade: Dict[str, np.ndarray], track, trecho, s_freada: float) -> bool:
    """A referencia ainda tem o freio apertado 10 m ou mais depois da entrada da curva."""
    L = float(track.length)
    freio = np.nan_to_num(np.asarray(grade["freio"], float))
    idx = _janela(track, float(s_freada), float(trecho.apice_s))
    pisado = idx[freio[idx] >= R.FREIO_DA_FREADA] if len(idx) else idx
    if not len(pisado):
        return False
    d = (float(track.s[pisado[-1]]) - float(trecho.entrada_s) + L / 2) % L - L / 2
    return bool(d >= SOLTA_DEPOIS_DA_ENTRADA_M)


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
    """A intensidade (a classe), o alivio e a marcha da curva `k`, na grade `grade` (a referencia do trecho)."""
    dec = desaceleracao(grade, track) if dec is None else dec
    pv = pico_da_volta(dec, track, trechos) if pico_volta is None else float(pico_volta)
    p = pico_na_curva(dec, track, trechos, k)
    t = trechos[k]
    v0 = v1 = None
    solta = False
    if s_freada is not None:
        v0, v1 = velocidades(grade, track, float(s_freada), float(t.saida_s))
        solta = solta_depois_da_entrada(grade, track, t, float(s_freada))
    return {"picoG": round(p, 2), "picoDaVoltaG": round(pv, 2), "classe": classe(v0, v1), "solta": solta,
            "marcha": marcha_para_reduzir(grade, track, s_freada, float(trechos[k].apice_s))}


def freie(classe_: Optional[str]) -> str:
    if classe_ == TOQUE:
        return "dê só um toque no freio"
    return f"freie {classe_}" if classe_ else "freie"


SOLTANDO = "soltando aos poucos ao virar"


def reduza(marcha: Optional[int]) -> Optional[str]:
    return f"reduza para a {ORDINAIS.get(int(marcha), str(marcha))}" if marcha else None
