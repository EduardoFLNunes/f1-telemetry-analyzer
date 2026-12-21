"""Pedido 60 (ADR 0038): a escolha da L3, o veredito contra a L2 e a troca da linha."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from ml.pista_teste import l3 as L3  # noqa: E402
from ml.pista_teste import registro as R  # noqa: E402
from test_linha_do_projeto import _manifesto_do_projeto  # noqa: E402
from test_pista_teste import _args, _ps, jogo_falso, pytestmark_windows  # noqa: E402,F401

FONTES = ("L2", "C4")


def _livre(K, fontes=FONTES, m=0.0):
    return {(a, b, k): m for a in fontes for b in fontes if a != b for k in range(K)}


def test_troca_so_quando_o_ganho_paga_as_duas_emendas():
    d = {"L2": [0.0, 0.0, 0.0, 0.0], "C4": [0.2, -0.08, 0.2, 0.2]}
    r = L3.escolher(d, _livre(4), fontes=FONTES)
    assert r["escolha"] == ["L2"] * 4 and r["emendas"] == 0          # 0,08 < 2 x 0,05
    d["C4"][1] = -0.12
    r = L3.escolher(d, _livre(4), fontes=FONTES)
    assert r["escolha"] == ["L2", "C4", "L2", "L2"] and r["emendas"] == 2


def test_emenda_longe_demais_nao_entra():
    d = {"L2": [0.0, 0.0, 0.0, 0.0], "C4": [0.2, -0.5, 0.2, 0.2]}
    dist = _livre(4, m=4.05)
    assert L3.escolher(d, dist, fontes=FONTES)["escolha"] == ["L2"] * 4
    dist[("L2", "C4", 0)] = dist[("C4", "L2", 2)] = 0.5             # so da para sair um trecho depois
    d["C4"] = [0.2, -0.5, 0.01, 0.2]
    assert L3.escolher(d, dist, fontes=FONTES)["escolha"] == ["L2", "C4", "C4", "L2"]


def test_veredito_pede_o_ic_e_os_dois_blocos():
    l2 = [85.00, 85.01, 85.02, 85.03, 85.04, 85.05, 85.06]
    rapida = [x - 0.3 for x in l2]
    assert L3.veredito(rapida, l2, l2)["veredito"] == "a L3 e mais rapida que a L2"
    assert L3.veredito([x + 0.3 for x in l2], l2, l2)["veredito"] == "a L3 e mais lenta"
    # Entre os dois blocos (deriva): nao confirma.
    assert L3.veredito(l2, [x + 0.4 for x in l2], [x - 0.4 for x in l2])["veredito"] == "nao confirmado"
    assert L3.veredito(rapida[:4], l2, l2)["veredito"].startswith("nao conclusivo")
    assert L3.veredito(rapida, l2, l2, troca_pegou=False)["veredito"].startswith("fora do veredito")


def test_registro_aceita_a_l3():
    assert "L3" in R.CONDICOES_CONHECIDAS and R.VOLTAS_QUE_CONTAM["L3"] == 7


@pytestmark_windows
def test_trocar_linha_com_a_l3(jogo_falso):  # noqa: F811
    f = jogo_falso
    _manifesto_do_projeto(f)
    linhas = f["repo"] / "data" / "pista_teste" / "linhas"
    (linhas / "L3").mkdir(parents=True, exist_ok=True)
    (linhas / "L3" / "fast_lane.ai").write_bytes(b"linha l3")
    sha = hashlib.sha256(b"linha l3").hexdigest()
    (linhas / "linha_l3.json").write_text(json.dumps({"condicoes": {"L3": {"sha256": sha}}}), encoding="utf-8")
    assert _ps("criar_copia.ps1", *_args(f)).returncode == 0
    r = _ps("trocar_linha.ps1", "-Condicao", "L3", *_args(f))
    assert r.returncode == 0, r.stdout + r.stderr
    assert hashlib.sha256((f["copia"] / "gp" / "ai" / "fast_lane.ai").read_bytes()).hexdigest() == sha
