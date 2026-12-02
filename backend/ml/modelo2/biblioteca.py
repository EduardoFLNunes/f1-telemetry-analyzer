"""A biblioteca de estilos, Parte C: as passagens e as 10 medidas (pedido 53, ADR 0034).

A mesma funcao (`medir`) mede as passagens dos dois lados, com os marcos do pedido 38
(`detectores.corner_window`): a janela vai do apice da curva anterior ate 100 m
depois do fim da curva, numa grade de 2 m pela distancia ao longo da pista.

* **Nosso lado:** as 14 curvas de Interlagos com as fases do pedido 38; as voltas do
  store v2 (o filtro da evolucao e as da IA) e as de fora do store que o pedido 38
  leu; a referencia e a volta do modelo (ADR 0032).
* **A base:** as voltas completas dos `.ld`, na grade de 2 m pela posicao
  normalizada no tracado x o comprimento da pista; as curvas pela curvatura da
  trajetoria da volta de referencia (a regra do `detect_corners`).

Tudo o que vem da pasta principal e so lido.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from types import SimpleNamespace
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

import numpy as np
import pandas as pd
from scipy.signal import savgol_filter

from ..track.corners import detect_corners
from . import base_externa as be
from .dados import Volta
from .detectores import BRAKE_MIN_PEAK, FULL, MERGE_M, PEDAL_EPS, PICKUP, TURN_IN_SHARE, Lap, _seg, _sum_dt, corner_window, merged_runs, runs
from .fases import CornerPhases

STEP_M = 2.0
CURVATURE_SMOOTHING_M = 12.0          # o da geometria oficial (config.CURVATURE_SMOOTHING_M)
MEDIDAS = ("m01_posicao_minima", "m02_minima_entrada", "m03_perto_da_minima", "m04_retomada",
           "m05_apice_ao_pleno", "m06_aceitacao_acelerador", "m07_tempo_ate_pico", "m08_fim_da_soltura",
           "m09_sobreposicao", "m10_sem_pedal")
NOMES = {"m01_posicao_minima": "posição da mínima", "m02_minima_entrada": "mínima ÷ entrada",
         "m03_perto_da_minima": "fração perto da mínima", "m04_retomada": "retomada relativa",
         "m05_apice_ao_pleno": "do ápice ao pleno", "m06_aceitacao_acelerador": "aceitação do acelerador",
         "m07_tempo_ate_pico": "tempo até o pico do freio", "m08_fim_da_soltura": "fim da soltura",
         "m09_sobreposicao": "sobreposição freio e volante", "m10_sem_pedal": "fração sem pedal"}
VALID_COVERAGE = 0.98
VALID_GAP_M = 20.0
VALID_RATIO = 1.20
BRAKE_MARGIN_M = 10.0
A_CODES = ("A_12_123", "A_12_312", "A_21_231")   # emenda de 28/11: um piloto so, "A"
DUPLICADOS: List[str] = []                       # preenchido por ler_voltas_base


def faixa_velocidade(v_kmh: float) -> str:
    return "lenta" if v_kmh < 120.0 else ("media" if v_kmh <= 180.0 else "rapida")


def faixa_raio(r_m: float) -> str:
    return "r<50" if r_m < 50.0 else ("r50-150" if r_m <= 150.0 else "r>150")


def tipo_de_curva(v_kmh: float, r_m: float) -> str:
    return f"{faixa_velocidade(v_kmh)}|{faixa_raio(r_m)}"


def piloto_da_base(codigo: str) -> str:
    return "A" if codigo in A_CODES else codigo


# ------------------------------------------------------------ a medida ---

def medir(lap: Lap, track, cp, previous) -> Dict[str, object]:
    """As 10 medidas de uma passagem (ADR 0034, item 3) e os extras relatados a parte."""
    w = corner_window(lap, track, cp, previous)
    o, t, step = w.offsets, w.t, track.step
    brake = np.nan_to_num(_seg(lap.a("brake"), w))
    throttle = np.nan_to_num(_seg(lap.a("throttle"), w))
    speed = _seg(lap.a("speed_kmh"), w)
    steer = _seg(lap.a("steer"), w)
    lat = _seg(lap.a("lateral_g"), w)
    lon = _seg(lap.a("longitudinal_g"), w)
    a, e, apex = o["a"], o["e"], o["apice"]
    out: Dict[str, object] = {m: None for m in MEDIDAS}
    if speed is None or e <= a:
        return out
    # a frenagem: o trecho com freio >= 0,05 que contem o pico antes do apice (pedido 38)
    zone = brake[:apex + 1]
    ib = ie = itpk = None
    b_pk = float(zone.max()) if zone.size else 0.0
    if b_pk >= BRAKE_MIN_PEAK:
        peak = int(np.argmax(zone))
        for lo, hi in merged_runs(zone >= PEDAL_EPS, int(round(MERGE_M / step))):
            if lo <= peak < hi:
                ib, ie = lo, hi
        if ib is not None:
            b_pk = float(brake[ib:ie].max())
            itpk = ib + int(np.flatnonzero(brake[ib:ie] >= 0.9 * b_pk)[0])
    out["freia"] = ib is not None
    out["s_inicio_frenagem"] = None if ib is None else float(track.s[w.idx[ib]])
    ivmin = a + int(np.nanargmin(speed[a:e + 1]))
    vmin = float(speed[ivmin])
    out["v_min"] = vmin
    t_curva = float(t[e] - t[a])
    # a entrada do volante: o trecho com |volante| >= 15% do pico que contem o apice
    d_pk = float(np.nanmax(np.abs(steer[a:e + 1]))) if steer is not None else float("nan")
    iti = None
    if steer is not None and np.isfinite(d_pk) and d_pk > 0:
        for lo, hi in runs(np.abs(steer) >= TURN_IN_SHARE * d_pk):
            if lo <= apex < hi:
                iti = lo
    after = max([x for x in (ie, iti) if x is not None] or [a])
    ipu = ifull = None
    cand = np.flatnonzero(throttle[after:o["e50"] + 1] >= PICKUP)
    if cand.size:
        ipu = after + int(cand[0])
        full = np.flatnonzero(throttle[ipu:] >= FULL)
        ifull = ipu + int(full[0]) if full.size else None

    # 1, 2, 3
    out["m01_posicao_minima"] = float((ivmin - a) / max(e - a, 1))
    v_ref = speed[ib] if ib is not None else speed[o["b"]]
    out["m02_minima_entrada"] = float(vmin / v_ref) if np.isfinite(v_ref) and v_ref > 0 else None
    if t_curva > 0:
        out["m03_perto_da_minima"] = _sum_dt(speed[a:e + 1] <= 1.03 * vmin, t[a:e + 1]) / t_curva
        # 4, 5, 6
        if ipu is not None:
            out["m04_retomada"] = float((t[ipu] - t[ivmin]) / t_curva)
            if ifull is not None:
                out["m05_apice_ao_pleno"] = float((t[ifull] - t[ivmin]) / t_curva)
                if lat is not None:
                    peak_lat = float(np.nanmax(np.abs(lat[a:e + 1])))
                    out["m06_aceitacao_acelerador"] = float(abs(lat[ifull]) / peak_lat) if peak_lat > 0 else None
        # 10
        coast = (throttle < PEDAL_EPS) & (brake < PEDAL_EPS) & (speed > 18.0)
        part = np.zeros_like(coast)
        part[a:e + 1] = True
        total = 0.0
        for lo, hi in runs(coast & part):
            d = float(t[min(hi, t.size - 1)] - t[lo])
            total += d if d >= 0.1 else 0.0
        out["m10_sem_pedal"] = total / t_curva
    # 7, 8
    if ib is not None:
        end_t = t[min(ie, t.size - 1)]
        dur = float(end_t - t[ib])
        if dur >= 0.6:
            out["m07_tempo_ate_pico"] = float((t[itpk] - t[ib]) / dur)
        if dur > 0:
            out["m08_fim_da_soltura"] = float((end_t - t[ivmin]) / dur)
    # 9
    if steer is not None and np.isfinite(d_pk) and d_pk > 0 and ivmin > a:
        both = (brake >= PEDAL_EPS) & (np.abs(steer) >= TURN_IN_SHARE * d_pk)
        span = float(t[ivmin] - t[a])
        if span > 0:
            out["m09_sobreposicao"] = _sum_dt(both[a:ivmin + 1], t[a:ivmin + 1]) / span
    # fora do vetor: o uso da aderencia (p95 de |a| entre b e e)
    if lat is not None and lon is not None:
        comb = np.hypot(lat, lon)[o["b"]:e + 1]
        out["aderencia_p95_g"] = float(np.nanpercentile(comb, 95)) if np.isfinite(comb).any() else None
    # as do pedido 38, para a conferencia (mesmas definicoes)
    out["c38_vmin_posicao"] = out["m01_posicao_minima"]
    out["c38_vmin_sobre_ventrada"] = out["m02_minima_entrada"]
    out["c38_pico_fracao"] = out["m07_tempo_ate_pico"]
    return out


# ------------------------------------------------------------ a base ---

@dataclass(eq=False)
class PistaBase:
    """A grade de uma pista da base, com o que o `corner_window` e o `detect_corners` leem."""

    name: str
    length: float
    size: int
    step: float
    s: np.ndarray
    curvature: Optional[np.ndarray] = None

    @classmethod
    def de(cls, name: str, length: float) -> "PistaBase":
        size = int(np.floor(length / STEP_M))
        step = length / size
        return cls(name=name, length=length, size=size, step=step, s=np.arange(size) * step)

    def index_of(self, s_values) -> np.ndarray:
        wrapped = np.mod(np.asarray(s_values, dtype=float), self.length)
        return np.clip((wrapped / self.step).astype(int), 0, self.size - 1)


@dataclass(eq=False)
class VoltaBase:
    pista: str
    carro: str
    pasta: str
    codigo: str
    piloto: str
    arquivo: str
    inicio: int
    tempo_jogo_s: float
    bruta: Dict[str, np.ndarray]
    cobertura: float = 0.0
    maior_buraco_m: float = float("inf")
    box: bool = False
    tempo_s: float = float("nan")
    grade: Optional[pd.DataFrame] = None

    @property
    def lap_id(self) -> str:
        return f"{self.pasta}/{self.arquivo}#{self.inicio}"


CANAIS = {"Throttle Pos": "throttle", "Brake Pos": "brake", "Steering Angle": "steer_angle",
          "Ground Speed": "speed_kmh", "CG Accel Lateral": "lateral_g", "CG Accel Longitudinal": "longitudinal_g",
          "Car Pos Norm": "pos", "Car Coord X": "x", "Car Coord Y": "y", "In Pit": "in_pit"}


def ler_voltas_base(raiz: Optional[Path] = None, progress=print) -> List[VoltaBase]:
    """As voltas completas de todos os `.ld` humanos (Parte B), com os canais crus por volta."""
    base = Path(raiz or be.raiz()) / "data_sets"
    out: List[VoltaBase] = []
    files = [ld for ld in sorted(base.glob("*/*/*/laps/*.ld"))
             if ld.parts[-5] not in be.PASTAS_FORA and not be.POLITICA.search(ld.parts[-3])]
    # o mesmo arquivo (mesmo sha256) em pastas de pilotos diferentes: nao se sabe de quem e; fica fora
    hashes: Dict[str, List[Path]] = {}
    for ld in files:
        hashes.setdefault(be.sha256(ld), []).append(ld)
    DUPLICADOS.clear()
    DUPLICADOS.extend(sorted(str(p.relative_to(base)) for group in hashes.values() if len(group) > 1 for p in group))
    skip = {p for group in hashes.values() if len(group) > 1 for p in group}
    for ld in files:
        if ld in skip:
            continue
        pista, carro, pasta = ld.parts[-5], ld.parts[-4], ld.parts[-3]
        c = be.canais_ld(ld)
        if any(k not in c for k in CANAIS) or "Session Lap Count" not in c:
            continue
        freq = float(c["Throttle Pos"]["freq"])
        codigo = be.codigo_do_piloto(pasta)
        for a, b, t_game in be.voltas_completas(c):
            raw = {v: np.asarray(c[k]["valores"][a:b], dtype=float) for k, v in CANAIS.items()}
            raw["t"] = np.arange(b - a) / freq
            out.append(VoltaBase(pista=pista, carro=carro, pasta=pasta, codigo=codigo, piloto=piloto_da_base(codigo),
                                 arquivo=ld.name, inicio=a, tempo_jogo_s=t_game, bruta=raw))
    progress(f"  base: {len(out)} voltas completas lidas")
    return out


def _desenrolar(pos: np.ndarray) -> np.ndarray:
    """A posicao normalizada de uma volta, sem o salto da linha de chegada nas pontas."""
    p = pos.copy()
    n = p.size
    head = np.arange(n) < max(int(0.05 * n), 1)
    tail = np.arange(n) >= n - max(int(0.05 * n), 1)
    p[head & (p > 0.5)] -= 1.0
    p[tail & (p < 0.5)] += 1.0
    return p


def comprimento_da_pista(voltas: Sequence[VoltaBase]) -> float:
    """A mediana da distancia percorrida (integral da velocidade) nas voltas da pista."""
    dist = [float(np.trapz(v.bruta["speed_kmh"] / 3.6, v.bruta["t"])) for v in voltas]
    return float(np.median(dist))


def para_grade(v: VoltaBase, pista: PistaBase) -> None:
    """Leva a volta a grade de 2 m pela posicao normalizada x o comprimento (ADR 0034, item 2)."""
    s = _desenrolar(v.bruta["pos"]) * pista.length
    keep = np.concatenate([[True], np.diff(np.maximum.accumulate(s)) > 0])
    keep &= s >= np.maximum.accumulate(s)
    s_k = s[keep]
    if s_k.size < 10:
        v.cobertura = 0.0
        return
    v.cobertura = float(min(s_k[-1], pista.length) - max(s_k[0], 0.0)) / pista.length
    v.maior_buraco_m = float(np.max(np.diff(np.concatenate([[0.0], s_k, [pista.length]]))))
    v.box = bool(np.nanmax(v.bruta["in_pit"]) > 0)
    grid = {"grid_index": np.arange(pista.size)}
    for name in ("t", "speed_kmh", "throttle", "brake", "steer_angle", "lateral_g", "longitudinal_g", "x", "y"):
        grid[name] = np.interp(pista.s, s_k, v.bruta[name][keep])
    grid["throttle"] = grid["throttle"] / 100.0
    grid["brake"] = grid["brake"] / 100.0
    grid["elapsed_s"] = grid.pop("t")
    v.tempo_s = float(v.bruta["t"][-1] + (v.bruta["t"][1] - v.bruta["t"][0]))
    v.grade = pd.DataFrame(grid)


def curvatura(x: np.ndarray, y: np.ndarray, step: float, smoothing_m: float = CURVATURE_SMOOTHING_M) -> np.ndarray:
    """Curvatura de uma trajetoria fechada na grade, pelo Savitzky-Golay (janela de 12 m)."""
    window = int(round(smoothing_m / step))
    window += 1 - (window % 2)
    window = max(window, 5)
    dx = savgol_filter(x, window, 3, deriv=1, delta=step, mode="wrap")
    dy = savgol_filter(y, window, 3, deriv=1, delta=step, mode="wrap")
    ddx = savgol_filter(x, window, 3, deriv=2, delta=step, mode="wrap")
    ddy = savgol_filter(y, window, 3, deriv=2, delta=step, mode="wrap")
    return (dx * ddy - dy * ddx) / np.power(dx * dx + dy * dy, 1.5)


def _meio(curv: np.ndarray, idx: np.ndarray) -> Tuple[int, int]:
    local = np.abs(curv[idx])
    peak = int(np.argmax(local))
    mask = local >= 0.6 * local[peak]
    lo = hi = peak
    while lo > 0 and mask[lo - 1]:
        lo -= 1
    while hi < idx.size - 1 and mask[hi + 1]:
        hi += 1
    return int(idx[lo]), int(idx[hi])


def curvas_da_base(pista: PistaBase, ref: VoltaBase) -> List[Dict[str, object]]:
    """As curvas pela curvatura da volta de referencia, com a regra do `detect_corners`."""
    g = ref.grade
    pista.curvature = curvatura(g["x"].to_numpy(float), g["y"].to_numpy(float), pista.step)
    corners = detect_corners(SimpleNamespace(curvature=pista.curvature, size=pista.size, step=pista.step, s=pista.s))
    out = []
    speed = g["speed_kmh"].to_numpy(float)
    for c in corners:
        idx = np.arange(int(pista.index_of(c.start_s)), int(pista.index_of(c.start_s)) + int(round(c.length_m / pista.step))) % pista.size
        m1, m2 = _meio(pista.curvature, idx)
        out.append({"k": c.index, "curva": c.label, "direcao": c.direction, "a": c.start_s, "apice": c.apex_s,
                    "e": c.end_s, "m1": float(pista.s[m1]), "m2": float(pista.s[m2]),
                    "raio_min_m": c.min_radius_m, "v_min_ref_kmh": float(np.min(speed[idx]))})
    return out


def fases_base(curvas: List[Dict[str, object]], onsets: Dict[int, List[float]], length: float) -> List[CornerPhases]:
    """b = p10 do comeco da frenagem - 10 m, limitado ao fim da curva anterior (pedido 38)."""
    phases = []
    n = len(curvas)
    for i, c in enumerate(curvas):
        prev = curvas[i - 1]
        lo = float(prev["e"])
        room = float(np.mod(c["a"] - lo, length))
        b = lo
        vals = [np.mod(c["a"] - s, length) for s in onsets.get(c["k"], []) if s is not None]
        vals = [d for d in vals if d <= room]
        if vals:
            back = min(float(np.percentile(vals, 90)) + BRAKE_MARGIN_M, room)
            b = float(np.mod(c["a"] - back, length))
        tipo = tipo_de_curva(c["v_min_ref_kmh"], c["raio_min_m"])
        phases.append(CornerPhases(k=c["k"], curva=c["curva"], direcao=c["direcao"], a=c["a"], apice=c["apice"],
                                   e=c["e"], m1=c["m1"], m2=c["m2"], b=b, b_seguinte=0.0, trecho=(lo, c["e"]),
                                   tipo=tipo, minima_ia_kmh=c["v_min_ref_kmh"], reta_m=0.0, peso=0.0,
                                   sem_frenagem=not vals))
    return phases


def lap_de(volta_id: str, grade: pd.DataFrame, tempo_s: float, origem: str, sessao: Optional[str], gravacao: str) -> Lap:
    v = Volta(lap_id=volta_id, gravacao=gravacao, origem=origem, tempo_s=float(tempo_s), grid=grade.reset_index(drop=True),
              sessao=sessao)
    return Lap.build(v)


def medir_volta(lap: Lap, track, phases: Sequence) -> List[Dict[str, object]]:
    rows = []
    for k, cp in enumerate(phases):
        row = medir(lap, track, cp, phases[k - 1])
        row.update({"lap_id": lap.volta.lap_id, "curva": cp.curva, "k": k})
        rows.append(row)
    return rows


@dataclass
class LadoBase:
    voltas: List[VoltaBase]
    pistas: Dict[str, PistaBase]
    referencias: Dict[Tuple[str, str], VoltaBase]
    curvas: Dict[Tuple[str, str], List[Dict[str, object]]]
    fases: Dict[Tuple[str, str], List[CornerPhases]]
    passagens: pd.DataFrame
    resumo_voltas: pd.DataFrame


def montar_base(raiz: Optional[Path] = None, progress=print) -> LadoBase:
    voltas = ler_voltas_base(raiz, progress)
    pistas: Dict[str, PistaBase] = {}
    for name in sorted({v.pista for v in voltas}):
        pistas[name] = PistaBase.de(name, comprimento_da_pista([v for v in voltas if v.pista == name]))
    for v in voltas:
        para_grade(v, pistas[v.pista])
    # a referencia: a mais rapida das voltas com cobertura, sem buraco e fora do box
    refs: Dict[Tuple[str, str], VoltaBase] = {}
    for v in voltas:
        if v.grade is None or v.cobertura < VALID_COVERAGE or v.maior_buraco_m > VALID_GAP_M or v.box:
            continue
        key = (v.carro, v.pista)
        if key not in refs or v.tempo_s < refs[key].tempo_s:
            refs[key] = v
    resumo, curvas, fases, rows = [], {}, {}, []
    for key, ref in sorted(refs.items()):
        car, track_name = key
        pista = pistas[track_name]
        curvas[key] = curvas_da_base(pista, ref)
        group = [v for v in voltas if (v.carro, v.pista) == key]
        valid = [v for v in group if v.grade is not None and v.cobertura >= VALID_COVERAGE
                 and v.maior_buraco_m <= VALID_GAP_M and not v.box and v.tempo_s <= VALID_RATIO * ref.tempo_s]
        valid_ids = {id(v) for v in valid}
        for v in group:
            resumo.append({"lap_id": v.lap_id, "carro": car, "pista": track_name, "piloto": v.piloto, "codigo": v.codigo,
                           "pasta": v.pasta, "tempo_s": v.tempo_s, "tempo_jogo_s": v.tempo_jogo_s, "cobertura": v.cobertura,
                           "maior_buraco_m": v.maior_buraco_m, "box": v.box, "valida": id(v) in valid_ids,
                           "referencia": v is ref})
        laps = {v.lap_id: lap_de(v.lap_id, v.grade, v.tempo_s, "base", v.pasta, v.pasta) for v in valid}
        # 1a passada: o comeco da frenagem com b provisorio no fim da curva anterior
        provisional = fases_base(curvas[key], {}, pista.length)
        onsets: Dict[int, List[float]] = {}
        for lap in laps.values():
            for row in medir_volta(lap, pista, provisional):
                onsets.setdefault(int(curvas[key][row["k"]]["k"]), []).append(row.get("s_inicio_frenagem"))
        fases[key] = fases_base(curvas[key], onsets, pista.length)
        ref_lap = laps[ref.lap_id]
        ref_rows = {r["k"]: r for r in medir_volta(ref_lap, pista, fases[key])}
        for v in valid:
            for row in medir_volta(laps[v.lap_id], pista, fases[key]):
                cp = fases[key][row["k"]]
                rr = ref_rows[row["k"]]
                row.update({"lado": "base", "carro": car, "pista": track_name, "piloto": v.piloto, "codigo": v.codigo,
                            "sessao": v.pasta, "origem": "humano", "forma_grupos": True, "tipo": cp.tipo,
                            "curva_id": f"{car}|{track_name}|{cp.curva}", "raio_min_m": curvas[key][row["k"]]["raio_min_m"],
                            "v_min_ref_kmh": cp.minima_ia_kmh, "referencia": v is ref})
                for m in MEDIDAS:
                    row[f"ref_{m}"] = rr.get(m)
                row["ref_aderencia_p95_g"] = rr.get("aderencia_p95_g")
                rows.append(row)
        progress(f"  base {car} / {track_name}: {len(valid)} voltas validas de {len(group)}, {len(curvas[key])} curvas, "
                 f"referencia {ref.tempo_s:.3f} s ({ref.piloto})")
    return LadoBase(voltas=voltas, pistas=pistas, referencias=refs, curvas=curvas, fases=fases,
                    passagens=pd.DataFrame(rows), resumo_voltas=pd.DataFrame(resumo))


# ------------------------------------------------------------ o nivel ---

NIVEIS = ("profissional", "especialista", "casual", "iniciante")


def nivel_pelo_tempo(resumo: pd.DataFrame) -> pd.DataFrame:
    """Emenda de 28/11: o nivel inferido pelo tempo relativo (mediana de melhor / referencia)."""
    valid = resumo[resumo["valida"]]
    ref = valid[valid["referencia"]].set_index(["carro", "pista"])["tempo_s"]
    best = valid.groupby(["piloto", "carro", "pista"])["tempo_s"].min().reset_index()
    best["r"] = best.apply(lambda r: r["tempo_s"] / ref[(r["carro"], r["pista"])], axis=1)
    per = best.groupby("piloto")["r"].agg(["median", "mean", "count"]).reset_index()
    per = per.sort_values(["median", "mean", "piloto"]).reset_index(drop=True)
    labels = []
    for i in range(len(per)):
        labels.append("profissional" if i == 0 else "especialista" if i <= 4 else "casual" if i <= 9 else "iniciante")
    per["nivel"] = labels
    per["ordem"] = np.arange(1, len(per) + 1)
    return per.rename(columns={"median": "tempo_relativo_mediana", "mean": "tempo_relativo_media",
                               "count": "carros_pistas"})


# ------------------------------------------------------------ o nosso lado ---

PRINCIPAL = Path(r"C:\Users\Dokas\Desktop\f1-telemetry-analyzer")


@dataclass
class LadoNosso:
    track: object
    fases: List[CornerPhases]
    raios: Dict[str, float]
    referencia: Lap
    referencia_info: Dict[str, object]
    passagens: pd.DataFrame
    voltas: pd.DataFrame
    lidos: List[str] = field(default_factory=list)


def _volta_do_modelo(principal: Path, track) -> Tuple[pd.DataFrame, Dict[str, object]]:
    """A grade do arquivo da volta do modelo, com o volante e as aceleracoes da gravacao original."""
    from ..data.recordings import iter_laps
    from ..pista_teste.etapas import sessoes_da_copia
    from ..preprocessing.alignment import align_lap
    from ..preprocessing.cleaning import clean_lap
    from ..preprocessing.resampling import resample_lap

    path = principal / "data" / "reference_models" / "vhe_interlagos.volta_do_modelo.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    g = data["grade"]
    grid = pd.DataFrame({k: g[k] for k in ("elapsed_s", "lateral", "x", "z", "speed_kmh", "gear", "throttle", "brake")})
    grid["grid_index"] = np.arange(len(grid))
    info = {"arquivo": str(path), "lap_id": data["lap_id"], "tempo_s": data["tempo_s"], "tempo": data["tempo"],
            "canais_da_gravacao": False}
    # a gravacao fica na copia da pista (pasta do app instalado): so o modulo do pedido 47 pede as
    # sessoes da copia (ADR 0029; `test_so_o_resultado_do_pedido_47_pede_as_sessoes_da_copia`)
    sid, seq = data["origem"]["sessao"], int(data["origem"]["sequencia"])
    sessions = {s.session_id: s for s in sessoes_da_copia()}
    if sid in sessions:
        for lap in iter_laps(sessions[sid]):
            if lap.sequence != seq:
                continue
            cleaned, _ = clean_lap(lap.frame)
            aligned, _ = align_lap(cleaned, track)
            raw = resample_lap(aligned, track, line_clock=True).reset_index(drop=True)
            same = len(raw) == len(grid)
            d_t = float(np.nanmax(np.abs(raw["elapsed_s"].to_numpy(float) - grid["elapsed_s"].to_numpy(float)))) if same else None
            d_v = float(np.nanmax(np.abs(raw["speed_kmh"].to_numpy(float) - grid["speed_kmh"].to_numpy(float)))) if same else None
            info.update({"gravacao": str(sessions[sid].player_stream), "mesma_grade": same, "dif_max_tempo_s": d_t,
                         "dif_max_velocidade_kmh": d_v})
            if same and d_t is not None and d_t < 0.01 and d_v < 0.5:
                for c in ("steer_angle", "steering", "lateral_g", "longitudinal_g"):
                    if c in raw:
                        grid[c] = raw[c].to_numpy(float)
                info["canais_da_gravacao"] = True
    return grid, info


def fases_exatas(track, corners, curvas_json: Sequence[Dict[str, object]]) -> List[CornerPhases]:
    """As fases do pedido 38 com as posicoes exatas da grade (correcao de 02/12).

    O `fases.json` guarda as posicoes com 5 casas. Os limites e o apice caem sobre pontos
    da grade, e o `index_of` arredonda para baixo: um valor arredondado um pouco abaixo
    desloca a janela da passagem em um ponto (em cerca de 12% das passagens do pedido 38).
    Aqui, a, apice e e vem do `detect_corners`, m1 e m2 do `fases.middle`, e b, b_seguinte
    e o trecho sao levados ao ponto da grade quando estao a menos de 0,02 mm dele (o
    arredondamento de 5 casas). Cada
    posicao exata tem de ficar a menos de 0,0001 m da gravada no `fases.json`.
    """
    from .fases import middle

    if [c.label for c in corners] != [c["curva"] for c in curvas_json]:
        raise SystemExit("PARADO: as curvas da geometria nao sao as 14 do pedido 38.")

    def snap(x: float) -> float:
        i = int(np.argmin(np.abs(track.s - x)))
        return float(track.s[i]) if abs(track.s[i] - x) < 2e-5 else float(x)

    out = []
    for c, k in zip(curvas_json, corners):
        m1, m2 = middle(track, k)
        exact = {"a": float(k.start_s), "apice": float(k.apex_s), "e": float(k.end_s), "m1": float(m1), "m2": float(m2),
                 "b": snap(c["b"]), "b_seguinte": snap(c["b_seguinte"])}
        for name, value in exact.items():
            if abs(value - float(c[name])) > 1e-4:
                raise SystemExit(f"PARADO: a fase {name} da {c['curva']} nao bate com o fases.json do pedido 38.")
        out.append(CornerPhases(**{**c, **exact, "trecho": tuple(snap(v) for v in c["trecho"])}))
    return out


def montar_nosso(principal: Path = PRINCIPAL, progress=print) -> LadoNosso:
    from ..comparison.evolution import group_sessions
    from ..data.store_v2 import load_store_v2, store_v2_meta
    from ..track.geometry import load_geometry
    from .dados import recording_period, store_selection

    track = load_geometry(principal / "data" / "cache" / "tracks" / "vhe_interlagos_gp_kn5_surface_interval_geometry.json")
    fases_json = json.loads((Path(__file__).resolve().parents[3] / "docs" / "handoff" /
                             "2026-10-24_38_modelo2-erro-tecnica-e-estilo_fases.json").read_text(encoding="utf-8"))
    corners = detect_corners(track)
    raios = {c.label: c.min_radius_m for c in corners}
    phases = fases_exatas(track, corners, fases_json["curvas"])
    root = principal / "data" / "ml"
    meta = store_v2_meta(root)
    if not meta.get("aprovado"):
        raise SystemExit("PARADO: store v2 nao aprovado.")
    store = load_store_v2(root=root, track=track)
    selected = store_selection(store.laps)
    lidos = [str(root / "laps_grid_v2.parquet"), str(root / "laps_grid_v2_meta.json")]
    frame = store.frame[store.frame["lap_id"].isin(selected["lap_id"])]
    grids = {k: g.sort_values("grid_index").reset_index(drop=True) for k, g in frame.groupby("lap_id")}
    laps_info = []
    for _, row in selected.iterrows():
        laps_info.append({"lap_id": row["lap_id"], "gravacao": row["session_id"], "origem": row["origem"],
                          "tempo_s": float(row["lap_time_s"]), "fonte": "store v2"})
    # as de fora do store do pedido 38 (o cache do pedido 38, so lido), se nao estiverem no store
    m2 = root / "modelo2"
    out_meta = json.loads((m2 / "fora_do_store.json").read_text(encoding="utf-8"))
    out_frame = pd.read_parquet(m2 / "fora_do_store.parquet")
    lidos += [str(m2 / "fora_do_store.json"), str(m2 / "fora_do_store.parquet")]
    in_store = set(grids)
    for entry in out_meta["voltas"]:
        if entry["lap_id"] in in_store:
            continue
        g = out_frame[out_frame["lap_id"] == entry["lap_id"]].drop(columns="lap_id").reset_index(drop=True)
        grids[entry["lap_id"]] = g
        laps_info.append({"lap_id": entry["lap_id"], "gravacao": entry["gravacao"], "origem": entry["origem"],
                          "tempo_s": float(entry["tempo_s"]), "fonte": "fora do store (pedido 38)"})
    periods = dict(meta.get("periodos_das_gravacoes") or {})
    for e in laps_info:
        periods.setdefault(e["gravacao"], recording_period(e["gravacao"], pd.DataFrame()))
    sessions_of = group_sessions({e["gravacao"]: periods[e["gravacao"]] for e in laps_info})
    for e in laps_info:
        e["sessao"] = sessions_of[e["gravacao"]]

    ref_grid, ref_info = _volta_do_modelo(principal, track)
    ref_lap = lap_de(ref_info["lap_id"], ref_grid, ref_info["tempo_s"], "ia", "volta do modelo", "volta do modelo")
    ref_rows = {r["k"]: r for r in medir_volta(ref_lap, track, phases)}
    rows = []
    for e in laps_info:
        lap = lap_de(e["lap_id"], grids[e["lap_id"]], e["tempo_s"], e["origem"], e["sessao"], e["gravacao"])
        for row in medir_volta(lap, track, phases):
            cp = phases[row["k"]]
            rr = ref_rows[row["k"]]
            v_ref = float(rr["v_min"]) if rr.get("v_min") is not None else float("nan")
            human = e["origem"] == "humano"
            row.update({"lado": "nosso", "carro": "rss_formula_rss_3_v6_2026", "pista": "vhe_interlagos",
                        "piloto": "Eduardo" if human else "IA do jogo", "codigo": "Eduardo" if human else "IA",
                        "sessao": e["sessao"], "origem": e["origem"], "forma_grupos": human,
                        "tipo": tipo_de_curva(v_ref, raios[cp.curva]), "tipo_38": cp.tipo,
                        "curva_id": f"rss|vhe_interlagos|{cp.curva}", "raio_min_m": raios[cp.curva],
                        "v_min_ref_kmh": v_ref, "referencia": False, "fonte": e["fonte"]})
            for m in MEDIDAS:
                row[f"ref_{m}"] = rr.get(m)
            row["ref_aderencia_p95_g"] = rr.get("aderencia_p95_g")
            rows.append(row)
    # a volta do modelo, so posicionada (Delta = 0 por construcao)
    for k, rr in ref_rows.items():
        cp = phases[k]
        v_ref = float(rr["v_min"])
        row = dict(rr)
        row.update({"lado": "nosso", "carro": "rss_formula_rss_3_v6_2026", "pista": "vhe_interlagos",
                    "piloto": "volta do modelo", "codigo": "modelo", "sessao": "volta do modelo", "origem": "ia",
                    "forma_grupos": False, "tipo": tipo_de_curva(v_ref, raios[cp.curva]), "tipo_38": cp.tipo,
                    "curva_id": f"rss|vhe_interlagos|{cp.curva}", "raio_min_m": raios[cp.curva], "v_min_ref_kmh": v_ref,
                    "referencia": True, "fonte": "volta do modelo (ADR 0032)", "lap_id": ref_info["lap_id"], "curva": cp.curva, "k": k})
        for m in MEDIDAS:
            row[f"ref_{m}"] = rr.get(m)
        row["ref_aderencia_p95_g"] = rr.get("aderencia_p95_g")
        rows.append(row)
    progress(f"  nosso lado: {len(laps_info)} voltas ({sum(e['origem'] == 'humano' for e in laps_info)} minhas)")
    return LadoNosso(track=track, fases=phases, raios=raios, referencia=ref_lap, referencia_info=ref_info,
                     passagens=pd.DataFrame(rows), voltas=pd.DataFrame(laps_info), lidos=lidos)


# ------------------------------------------------------------ Delta e z ---

def normalizar(passagens: pd.DataFrame) -> Tuple[pd.DataFrame, Dict[str, Dict[str, object]]]:
    """Delta = x - x_ref, o vetor de cada tipo (>= 80% definidas) e o escore-z (ADR 0034, item 4)."""
    p = passagens.copy()
    for m in MEDIDAS:
        x = pd.to_numeric(p[m], errors="coerce")
        r = pd.to_numeric(p[f"ref_{m}"], errors="coerce")
        p[f"d_{m}"] = x - r
        p[f"z_{m}"] = np.nan
    vetores: Dict[str, Dict[str, object]] = {}
    p["no_vetor"] = False
    for tipo, g in p.groupby("tipo"):
        forming = g[g["forma_grupos"]]
        share = {m: float(forming[f"d_{m}"].notna().mean()) if len(forming) else 0.0 for m in MEDIDAS}
        vec = [m for m in MEDIDAS if share[m] >= 0.80]
        params = {}
        for m in vec:
            mu = float(forming[f"d_{m}"].mean())
            sd = float(forming[f"d_{m}"].std(ddof=0))
            params[m] = (mu, sd)
            p.loc[g.index, f"z_{m}"] = (g[f"d_{m}"] - mu) / sd if sd > 0 else np.nan
        complete = p.loc[g.index, [f"z_{m}" for m in vec]].notna().all(axis=1) if vec else pd.Series(False, index=g.index)
        p.loc[g.index, "no_vetor"] = complete
        vetores[tipo] = {"medidas": vec, "fracao_definida": share, "media_desvio": params,
                         "passagens_formam": int(len(forming)), "completas_formam": int(complete[forming.index].sum()),
                         "pilotos_formam": int(forming.loc[complete[forming.index], "piloto"].nunique()) if len(forming) else 0}
    return p, vetores
