"""Pedido 53: as medidas, o nivel pelo tempo, os criterios dos agrupamentos e o KNN, com dados sinteticos."""

from __future__ import annotations

from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

from ml.modelo2 import agrupamento as ag
from ml.modelo2 import biblioteca as bib


def test_a_curvatura_de_um_circulo_e_um_sobre_o_raio():
    r, step = 50.0, 2.0
    n = int(round(2 * np.pi * r / step))
    ang = np.arange(n) * step / r
    k = bib.curvatura(r * np.cos(ang), r * np.sin(ang), step)
    assert np.median(np.abs(k)) == pytest.approx(1 / r, rel=0.01)


def test_os_tipos_de_curva():
    assert bib.tipo_de_curva(119.9, 49.9) == "lenta|r<50"
    assert bib.tipo_de_curva(120.0, 50.0) == "media|r50-150"
    assert bib.tipo_de_curva(180.1, 150.1) == "rapida|r>150"
    assert bib.piloto_da_base("A_21_231") == "A" and bib.piloto_da_base("HC") == "HC"


def test_o_nivel_pelo_tempo_segue_a_ordem_e_as_contagens():
    rows = []
    for i in range(14):
        p = f"P{i:02d}"
        for car in ("c1", "c2"):
            rows.append({"piloto": p, "carro": car, "pista": "t", "tempo_s": 100.0 * (1 + 0.01 * i), "valida": True,
                         "referencia": i == 0})
    lv = bib.nivel_pelo_tempo(pd.DataFrame(rows))
    assert list(lv["piloto"]) == [f"P{i:02d}" for i in range(14)]
    assert list(lv["nivel"].value_counts().reindex(bib.NIVEIS)) == [1, 4, 5, 4]


def _volta(n, speed, brake, throttle, steer):
    grid = pd.DataFrame({"grid_index": np.arange(n), "elapsed_s": np.cumsum(np.r_[0, 2.0 / (np.asarray(speed[:-1]) / 3.6)]),
                         "speed_kmh": speed, "brake": brake, "throttle": throttle, "steer_angle": steer,
                         "lateral_g": np.abs(steer) * 2.0, "longitudinal_g": -brake})
    return bib.lap_de("v#1", grid, float(grid["elapsed_s"].iloc[-1] + 2.0 / (speed[-1] / 3.6)), "humano", "s", "g")


def test_as_medidas_de_uma_passagem_sintetica():
    n = 500
    track = bib.PistaBase.de("t", n * 2.0)
    s = track.s
    speed = np.full(n, 200.0)
    brake = np.zeros(n)
    throttle = np.ones(n)
    steer = np.zeros(n)
    # curva de 400 a 500 m (pontos 200 a 250), minima em 440 m; frenagem de 300 a 420 m
    a, e, vmin_i = 200, 250, 220
    speed[150:vmin_i + 1] = np.linspace(200, 100, vmin_i + 1 - 150)
    speed[vmin_i:300] = np.linspace(100, 200, 300 - vmin_i)
    brake[150:210] = np.r_[np.linspace(0.2, 1.0, 10), np.ones(50)]
    throttle[150:230] = 0.0
    steer[195:260] = 0.5
    lap = _volta(n, speed, brake, throttle, steer)
    cp = SimpleNamespace(curva="C", k=1, direcao=1, a=s[a], apice=s[235], e=s[e], m1=s[225], m2=s[240], b=s[140])
    prev = SimpleNamespace(curva="P", k=0, direcao=1, a=s[10], apice=s[20], e=s[30], m1=s[15], m2=s[25], b=s[0])
    m = bib.medir(lap, track, cp, prev)
    assert m["m01_posicao_minima"] == pytest.approx((vmin_i - a) / (e - a))
    assert m["m02_minima_entrada"] == pytest.approx(100.0 / 200.0)
    assert 0.3 < m["m10_sem_pedal"] < 0.6        # sem pedal de 420 a 460 m, depois do freio e antes do acelerador
    assert 0.0 < m["m07_tempo_ate_pico"] < 0.3
    assert m["m09_sobreposicao"] == pytest.approx(0.5, abs=0.06)   # freio e volante juntos de 400 a 420 m, de 400 a 440


def _dois_grupos(level_follows_group: bool):
    rng = np.random.default_rng(0)
    rows = []
    for pi in range(8):
        for i in range(30):
            g = i % 2
            rows.append({"z_x": rng.normal(4.0 * g, 0.3), "z_y": rng.normal(0.0, 0.3), "piloto": f"P{pi}",
                         "lado": "base", "carro": ["c1", "c2"][i % 3 == 0], "sessao": "s",
                         "nivel": (["a", "b"][g] if level_follows_group else ["a", "b"][pi % 2])})
    return pd.DataFrame(rows)


def test_dois_grupos_separados_sao_aceitos_e_viram_nivel_quando_coincidem():
    df = _dois_grupos(False)
    X = df[["z_x", "z_y"]].to_numpy()
    labels, _ = ag.ajustar(X, "kmeans", 2)
    r = ag.avaliar(df, ["x", "y"], "kmeans", 2, labels, None, None)
    assert r["silhueta"] > 0.5 and r["estrutura"] == "razoável"
    assert all(g["jaccard"] > 0.9 for g in r["grupos"])
    assert r["veredito"] == "aceito"
    df2 = _dois_grupos(True)
    labels2, _ = ag.ajustar(df2[["z_x", "z_y"]].to_numpy(), "kmeans", 2)
    r2 = ag.avaliar(df2, ["x", "y"], "kmeans", 2, labels2, None, None)
    assert r2["veredito"] == "nível de desempenho"


def test_ruido_sem_estrutura_e_reprovado_pela_silhueta():
    rng = np.random.default_rng(1)
    cols = [f"m{i}" for i in range(8)]
    df = pd.DataFrame({f"z_{c}": rng.normal(size=240) for c in cols})
    df = df.assign(piloto=np.repeat([f"P{i}" for i in range(8)], 30), lado="base", carro="c", sessao="s", nivel="a")
    labels, _ = ag.ajustar(df[[f"z_{c}" for c in cols]].to_numpy(), "kmeans", 4)
    r = ag.avaliar(df, cols, "kmeans", 4, labels, None, None, com_jaccard=False)
    assert "silhueta" in r["falhas"] and r["veredito"] == "reprovado"


def test_o_knn_acerta_grupos_separados_deixando_um_piloto_de_fora():
    df = _dois_grupos(False)
    X = df[["z_x", "z_y"]].to_numpy()
    y = (X[:, 0] > 2).astype(int)
    v = ag.validar_knn(X, y, df["piloto"].to_numpy())
    assert v["acuracia"] > 0.95 and v["aceito"]
    prof = ag.perfil(y, np.array(["s1"] * 120 + ["s2"] * 120), [0, 1])
    assert prof["estabilidade"] == pytest.approx(1.0)
