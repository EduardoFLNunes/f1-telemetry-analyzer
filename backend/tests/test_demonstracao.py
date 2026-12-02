"""O modo de demonstracao e as capturas (ADR 0033, decisoes de 02/12; ADR 0014, emenda de 02/12).

Os dois casos: com o modo ligado, a volta da IA conta como do piloto no que ele ve, e os dados ficam separados; com o
modo desligado (o padrao), tudo como antes: a volta da IA e da IA e o radio se cala.
"""
from __future__ import annotations

import csv
import json
import sys
import threading
import time
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))      # os ajudantes do test_engenheiro

from core import demonstracao as DEMO  # noqa: E402
from core.capturas_da_demonstracao import CapturasDaDemonstracao, medir_o_preto  # noqa: E402


# ── o modo ──────────────────────────────────────────────────────────────

def test_o_modo_e_desligado_por_padrao_e_so_liga_pela_variavel():
    assert DEMO.ligada({}) is False
    assert DEMO.ligada({"AT_DEMONSTRACAO": ""}) is False
    assert DEMO.ligada({"AT_DEMONSTRACAO": "0"}) is False
    assert DEMO.ligada({"AT_DEMONSTRACAO": "1"}) is True
    assert DEMO.ligada({"AT_DEMONSTRACAO": " Ligada "}) is True


def test_o_backend_do_teste_nao_esta_em_demonstracao():
    """O inicio normal do app nunca liga a demonstracao: o /api/health diz que ela esta desligada."""
    import asyncio

    import main
    from routers import health

    assert main.DEMONSTRACAO is False
    assert asyncio.run(health.api_health_check())["demonstracao"] is False
    assert main.estado_da_demonstracao() == {"ligada": False}


def test_as_chaves_da_demonstracao_sao_as_da_d1():
    assert DEMO.CHAVES_DO_ENGENHEIRO == {"ligado": True, "nivel": "amador", "escopo": "inteira", "curvas": [],
                                         "treinoVoltas": 5}
    assert DEMO.MOLDE == "b" and DEMO.REFERENCIA == "volta_do_modelo"


def test_a_linha_demonstracao_vai_para_o_registro(tmp_path):
    DEMO.registrar(tmp_path, "inicio", sessao="s1")
    DEMO.registrar(tmp_path, "fim", sessao="s1", motivo="teste")
    linhas = [json.loads(x) for x in (tmp_path / "data" / "demonstracao" / "registro.jsonl").read_text("utf-8").splitlines()]
    assert [(x["tipo"], x["evento"]) for x in linhas] == [("demonstracao", "inicio"), ("demonstracao", "fim")]
    assert linhas[1]["motivo"] == "teste"


# ── o coach: a volta da IA ──────────────────────────────────────────────

def _coach_com_ia(demonstracao):
    from tests.test_coach_learning_phase import FocusTest

    caso = FocusTest("test_laps_with_the_ai_at_the_wheel_do_not_count")
    caso.setUp()
    from core.live.driving_coach import LiveDrivingCoach
    from tests.test_coach_learning_phase import synthetic_lap
    from tests.test_driving_coach import FakeBus

    coach = LiveDrivingCoach(FakeBus(), lambda _t: caso.model, geometry_provider=lambda _t: caso.geometry,
                             min_gap_seconds=0.0, demonstracao=demonstracao)
    voltas = []
    for numero in range(1, 8):
        frame = synthetic_lap(caso.track, 60.5, slow=[(20, 0.6), (30, 0.5), (50, 0.4)], brake_at=296.0)
        for row in frame.itertuples():
            coach.on_frame({"world_x": row.x, "world_z": row.z, "lap_time": row.elapsed_s, "lap_number": numero,
                            "speedKmh": row.speed_kmh, "brake": row.brake, "track": "t",
                            "carPhysics": {"controls": {"isAIControlled": True}}})
        if coach.ultima_volta and (not voltas or voltas[-1] is not coach.ultima_volta):
            voltas.append(coach.ultima_volta)
    return caso, coach, voltas


def test_sem_a_demonstracao_a_volta_da_ia_e_da_ia():
    caso, coach, voltas = _coach_com_ia(False)
    assert voltas and all(v["teveIA"] is True for v in voltas)
    assert coach.focus_sectors(caso.model)[1] == "modelo"          # as voltas da IA nao contam para o foco


def test_com_a_demonstracao_a_volta_da_ia_conta_como_do_piloto_e_o_foco_e_da_sessao():
    caso, coach, voltas = _coach_com_ia(True)
    assert voltas and all(v["teveIA"] is False for v in voltas)
    assert coach.focus_sectors(caso.model) == ((20, 30, 50), "sessao")


def test_na_demonstracao_o_foco_nao_usa_as_medianas_do_piloto_antes_das_voltas_da_sessao():
    from tests.test_coach_learning_phase import FocusTest

    caso = FocusTest("test_laps_with_the_ai_at_the_wheel_do_not_count")
    caso.setUp()
    from core.live.driving_coach import LiveDrivingCoach
    from tests.test_driving_coach import FakeBus

    novo = LiveDrivingCoach(FakeBus(), lambda _t: caso.model, demonstracao=True)
    assert novo.focus_sectors(caso.model) == ((), "sessao")
    normal = LiveDrivingCoach(FakeBus(), lambda _t: caso.model, demonstracao=False)
    assert normal.focus_sectors(caso.model)[1] == "modelo"


# ── o radio ─────────────────────────────────────────────────────────────

def _radio(tmp_path, demonstracao, **extra):
    from core.radio.servico import RadioDoEngenheiro

    return RadioDoEngenheiro(tmp_path, lambda: None, lambda: None, lambda: None, lambda: {}, lambda: "sessao-x",
                             engenheiro=False, demonstracao=demonstracao, **extra)


def test_o_radio_passa_a_ia_ao_engenheiro_so_sem_a_demonstracao(tmp_path):
    normal = _radio(tmp_path, False)
    normal.on_frame({"speedKmh": 100.0, "isAIControlled": True})
    assert normal._ia_no_quadro is True
    demo = _radio(tmp_path, True)
    demo.on_frame({"speedKmh": 100.0, "isAIControlled": True})
    assert demo._ia_no_quadro is False


def test_na_demonstracao_os_registros_vao_para_a_pasta_dela_e_a_voz_e_a_padrao(tmp_path):
    from core.radio import vozes

    pasta_do_radio = tmp_path / "data" / "radio"
    pasta_do_radio.mkdir(parents=True)
    (pasta_do_radio / "engenheiro_config.json").write_text(json.dumps({"voz": "daniel", "nivel": "pro"}), "utf-8")
    demo = _radio(tmp_path, True)
    assert demo.voz() == vozes.VOZ_PADRAO                        # sem ler a configuracao do piloto
    assert demo.pasta == pasta_do_radio                          # os modelos do Piper e o cache de voz
    assert demo.pasta_do_registro == tmp_path / "data" / "demonstracao" / "radio"
    demo._registrar_o_engenheiro({"tipo": "teste"})
    demo._registrar({"sessao": "sessao-x", "id": 1})
    assert (demo.pasta_do_registro / "sessao-x.engenheiro.jsonl").is_file()
    assert (demo.pasta_do_registro / "sessao-x.jsonl").is_file()
    assert not list(pasta_do_radio.glob("*.jsonl"))              # nada no historico do piloto
    normal = _radio(tmp_path, False)
    assert normal.voz() == "daniel" and normal.pasta_do_registro == pasta_do_radio


def test_na_demonstracao_o_recorde_e_o_foco_anterior_nao_vem_do_piloto(tmp_path):
    chamadas = []
    demo = _radio(tmp_path, True, melhor_do_store=lambda: chamadas.append("store") or 80.0)
    assert demo._melhor_da_volta(90.0, True)["situacao"] == "melhor"      # e nao "recorde" contra o store
    assert chamadas == [] and demo._foco_anterior("s") is None
    normal = _radio(tmp_path, False, melhor_do_store=lambda: 95.0)
    assert normal._melhor_da_volta(90.0, True)["situacao"] == "recorde"


def test_a_volta_da_demonstracao_fica_so_na_memoria_para_a_tela_volta(tmp_path):
    voltas = DEMO.VoltasDaDemonstracao()
    n = 10
    fechada = {"volta": 3, "pontosDaGrade": n, "comprimentoM": 100.0,
               "linhas": {"elapsed": [i * 1.0 for i in range(n)], "velocidade": [100.0] * n, "acelerador": [1.0] * n,
                          "freio": [0.0] * n, "lateral": [0.0] * n}}
    radio = _radio(tmp_path, True, voltas_da_demonstracao=voltas, volta_fechada=lambda: fechada)
    radio._guardar_a_volta_da_demonstracao({"volta": 3, "tempoS": 61.25})
    radio._guardar_a_volta_da_demonstracao({"volta": 4, "tempoS": 60.0})          # a fechada e de outra volta
    assert voltas.lista() == [{"volta": "demonstracao#0003", "gravacao": "demonstracao", "tempo_s": 61.25}]
    v = voltas.volta("demonstracao#0003")
    assert v["disponivel"] and v["origem"] == "ia" and v["demonstracao"] is True and v["passoM"] == 10.0
    assert v["elapsedS"] == fechada["linhas"]["elapsed"] and v["replayLapId"] is None
    assert voltas.volta("demonstracao#0009")["disponivel"] is False


def test_a_rota_da_volta_da_demonstracao_sem_o_modo():
    import asyncio

    from routers import leitura

    r = asyncio.run(leitura.get_store_volta("demonstracao#0001"))
    assert r["disponivel"] is False and "desligado" in r["motivo"]


# ── o engenheiro ────────────────────────────────────────────────────────

def test_o_ruido_da_sessao_e_o_desvio_amostral_a_partir_de_3_voltas():
    assert DEMO.ruido_da_sessao([]) == {}
    assert DEMO.ruido_da_sessao([{"C01": 10.0}, {"C01": 10.2}]) == {}
    r = DEMO.ruido_da_sessao([{"C01": 10.0, "C02": 5.0}, {"C01": 10.2, "C02": 5.0}, {"C01": 10.4, "C02": 5.3}])
    assert r["C01"] == pytest.approx(np.std([10.0, 10.2, 10.4], ddof=1))
    assert r["C02"] == pytest.approx(np.std([5.0, 5.0, 5.3], ddof=1))


def test_o_engenheiro_da_demonstracao_usa_as_chaves_da_d1_sem_ler_nem_gravar_a_configuracao(tmp_path):
    from core.engenheiro.servico import Engenheiro
    from test_lap_origin import circular_track

    track = circular_track()
    config = tmp_path / "engenheiro_config.json"
    config.write_text(json.dumps({"nivel": "pro", "escopo": "uma", "treinoVoltas": 8, "voz": "daniel"}), "utf-8")
    antes = config.read_bytes()
    e = Engenheiro(track, None, lambda: [tmp_path], lambda fala: None, lambda linha: None, config_path=config,
                   molde="a", bipe=False, demonstracao=True)
    assert e.demonstracao and e.config_path is None and e.molde == "b" and e.bipe is True
    assert {k: e.config[k] for k in DEMO.CHAVES_DO_ENGENHEIRO} == DEMO.CHAVES_DO_ENGENHEIRO
    assert e.ruido is not None and e.ruido_por_trecho == {}                       # o arquivo do ruido nao e lido
    Engenheiro.mudar_config(e, {"treinoVoltas": 3})
    assert config.read_bytes() == antes                                          # nada gravado
    normal = Engenheiro(track, None, lambda: [tmp_path], lambda fala: None, lambda linha: None, config_path=config)
    assert normal.demonstracao is False and normal.config["nivel"] == "pro" and normal.config["treinoVoltas"] == 8


def test_na_demonstracao_o_ruido_sai_das_voltas_da_sessao(tmp_path):
    from core.engenheiro.servico import Engenheiro
    from test_engenheiro import _engenheiro_de_teste, _volta_com_perdas
    from test_lap_origin import circular_track

    track = circular_track()
    e = _engenheiro_de_teste(track)
    e.demonstracao, e._tempos_da_sessao, e.ruido_por_trecho = True, [], {}
    for volta, perda in enumerate((0.10, 0.12, 0.14), start=1):
        g, total = _volta_com_perdas(track, e.trechos, {"C02": perda}, freada=340.0)
        Engenheiro.na_linha(e, volta, g, total, conta=True)
        if volta < 3:
            assert e.ruido_por_trecho == {} and e.lista == {}                  # antes de 3 voltas, nada acima do ruido
    assert len(e._tempos_da_sessao) == 3 and "C02" in e.ruido_por_trecho
    Engenheiro.nova_sessao(e, "outra", None)
    assert e._tempos_da_sessao == [] and e.ruido_por_trecho == {}


# ── os dados separados ──────────────────────────────────────────────────

def _sessao_gravada(raiz: Path, nome: str, marcada: bool):
    d = raiz / nome
    d.mkdir(parents=True)
    amostra = {"timestamp": 1.0, "sample": {"track": "vhe_interlagos", "lap": 1, "lap_number": 1, "lap_time": 1.0}}
    (d / "player.jsonl").write_text(json.dumps(amostra) + "\n", "utf-8")
    meta = {"track": "vhe_interlagos", **({"demonstracao": True} if marcada else {})}
    (d / "metadata.json").write_text(json.dumps(meta), "utf-8")
    return d


def test_os_leitores_das_gravacoes_pulam_a_sessao_de_demonstracao(tmp_path):
    from core.recording.session_repository import SessionRepository
    from ml.data.recordings import list_sessions

    _sessao_gravada(tmp_path, "2026-12-02_10-00-00_vhe_interlagos", False)
    _sessao_gravada(tmp_path, "2026-12-02_11-00-00_vhe_interlagos", True)
    assert DEMO.sessao_marcada(tmp_path / "2026-12-02_11-00-00_vhe_interlagos")
    assert [s.session_id for s in list_sessions(root=tmp_path)] == ["2026-12-02_10-00-00_vhe_interlagos"]
    ids = [s.get("sessionId") or s.get("id") for s in SessionRepository(tmp_path).list_sessions()]
    assert "2026-12-02_11-00-00_vhe_interlagos" not in ids


def test_a_gravacao_da_demonstracao_vai_para_a_pasta_dela_com_a_marca(monkeypatch):
    import main

    normal = main.build_recording_runtime()
    assert normal.config.output_root.name == "recordings"
    assert "demonstracao" not in main.recording_metadata()
    monkeypatch.setattr(main, "DEMONSTRACAO", True)
    demo = main.build_recording_runtime()
    assert demo.config.output_root == DEMO.pasta_das_gravacoes(main.RUNTIME_ROOT)
    assert main.recording_metadata()["demonstracao"] is True


# ── as capturas ─────────────────────────────────────────────────────────

class _Relogio:
    def __init__(self):
        self.t = 100.0

    def __call__(self):
        return self.t


def _imagem(cor=(90, 120, 200), tamanho=(64, 32), ruido=True):
    from PIL import Image

    img = Image.new("RGB", tamanho, cor)
    if ruido:
        for x in range(0, tamanho[0], 3):
            img.putpixel((x, x % tamanho[1]), (255, 255, 255))
    return img


def _capturas(tmp_path, capturar=None, **kw):
    registro = []
    relogio = _Relogio()
    hora = [datetime(2026, 12, 2, 14, 30, 5, 123000)]

    def proxima_hora():
        hora[0] += timedelta(milliseconds=7)
        return hora[0]

    c = CapturasDaDemonstracao(tmp_path / "capturas" / "s1", lambda evento, **campos: registro.append((evento, campos)),
                               capturar=capturar or _imagem, relogio=relogio, hora=proxima_hora, **kw)
    return c, relogio, registro


def _rodar_a_fila(c):
    """Processa os pedidos vencidos, sem a linha de execucao (o teste controla o relogio)."""
    import heapq

    while c._fila and c._fila[0][0] <= c._relogio() and c.parada is None:
        _, _, pedido = heapq.heappop(c._fila)
        c._uma(pedido)


def _indice(c):
    with (c.pasta / "indice.csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def test_a_fala_gera_a_captura_no_comeco_e_2_s_depois(tmp_path):
    c, relogio, _ = _capturas(tmp_path)
    c._volta = 4
    c.no_registro({"tipo": "ficha", "trecho": "C04", "voz": True})
    c.no_registro({"tipo": "ficha", "trecho": "C04", "voz": True})           # repetida em menos de 3 s: uma so
    c.no_registro({"tipo": "lembrete", "trecho": "C05", "voz": False})       # calada: nada
    _rodar_a_fila(c)
    assert [x["evento"] for x in _indice(c)] == ["fala"]
    relogio.t += 2.0
    _rodar_a_fila(c)
    linhas = _indice(c)
    assert [x["evento"] for x in linhas] == ["fala", "fala+2s"]
    assert linhas[0]["arquivo"] == "143005-130_fala_v04_C04_ficha.png" and (c.pasta / linhas[0]["arquivo"]).is_file()
    assert linhas[0]["largura"] == "64" and linhas[0]["preta"] == "False" and float(linhas[0]["capturaS"]) >= 0


def test_o_retorno_a_orientacao_e_o_debriefing(tmp_path):
    c, relogio, _ = _capturas(tmp_path)
    c._volta = 6
    c.no_registro({"tipo": "retorno", "trecho": "C02", "volta": 6, "texto": "Dois: freou no ponto.", "agendado": True})
    assert not c._fila                                                     # agendado: ainda nao tocou
    c.no_registro({"tipo": "retorno", "trecho": "C02", "fala": "Dois: freou no ponto.", "voz": True})
    c.no_registro({"tipo": "bloco", "evento": "fim", "volta": 6})
    c.no_registro({"tipo": "debriefing", "onde": "boxes"})
    _rodar_a_fila(c)
    assert [x["evento"] for x in _indice(c)] == ["retorno"]
    relogio.t += 2.0                                                        # a janela "Engenheiro" cheia
    _rodar_a_fila(c)
    assert sorted(x["evento"] for x in _indice(c)) == ["debriefing", "orientacao", "retorno"]


def test_os_bipes_e_os_2_s_e_1_s_antes_da_freada(tmp_path):
    c, relogio, _ = _capturas(tmp_path)
    planos = {"C01": {"sBipes": [300.0, 340.0, 380.0], "sFreada": 380.0}, "C02": {"sBipes": [], "sFreada": None}}
    v_kmh = 180.0                                                            # 50 m/s
    s = 200.0
    while s < 400.0:
        c.no_quadro(s, v_kmh, 2, planos, 1000.0)
        s += 5.0
    eventos = sorted((p["evento"], p.get("detalhe")) for _, _, p in c._fila)
    assert ("bipe", "1") in eventos and ("bipe", "2") in eventos and ("bipe", "3") in eventos
    assert ("freada-2s", None) in eventos and ("freada-1s", None) in eventos
    assert ("fundo", None) in eventos
    n = len(c._fila)
    c.no_quadro(395.0, v_kmh, 2, planos, 1000.0)                             # a mesma volta: nada repetido
    assert len(c._fila) == n


def test_a_captura_preta_e_registrada_e_para_as_capturas(tmp_path):
    preta = _imagem((0, 0, 0), ruido=False)
    assert medir_o_preto(preta)[2] is True and medir_o_preto(_imagem())[2] is False
    c, _, registro = _capturas(tmp_path, capturar=lambda: preta)
    c.pedir("fundo", 1, None)
    _rodar_a_fila(c)
    assert c.parada.startswith("captura preta") and registro[-1][0] == "capturas paradas"
    assert c.pedir("fala", 1, "C01") is False                                # paradas


def test_as_capturas_param_em_2_gb_ou_em_40_minutos(tmp_path):
    from core import capturas_da_demonstracao as CD

    assert CD.LIMITE_BYTES == 8 * 1024 ** 3 and CD.DISCO_MINIMO == 2 * 1024 ** 3        # a emenda de 02/12 a tarde
    c, relogio, registro = _capturas(tmp_path, limite_bytes=1)
    c.pedir("fundo", 1, None)
    _rodar_a_fila(c)
    assert c.parada == "9.31323e-10 GB de capturas" and registro[-1][1]["porEvento"] == {"fundo": 1}
    c2, relogio2, registro2 = _capturas(tmp_path / "b")
    c2.pedir("fala", 1, "C01")
    _rodar_a_fila(c2)
    relogio2.t += 40 * 60
    c2.pedir("fala", 1, "C02")
    _rodar_a_fila(c2)
    assert c2.parada == "40 minutos de capturas" and len(_indice(c2)) == 1


def test_a_captura_nao_trava_o_laco_do_radio(tmp_path):
    """Item 9: o pedido so entra na fila; a captura lenta roda na linha de execucao propria."""
    liberar = threading.Event()

    def lenta():
        liberar.wait(5)
        return _imagem()

    c = CapturasDaDemonstracao(tmp_path / "c", lambda *a, **k: None, capturar=lenta)
    c.iniciar()
    try:
        inicio = time.perf_counter()
        for i in range(20):
            c.pedir("fala", 1, f"C{i:02d}")
        assert time.perf_counter() - inicio < 0.05
        liberar.set()
        prazo = time.time() + 10
        while sum(c.contagem.values()) < 20 and time.time() < prazo:
            time.sleep(0.02)
        assert sum(c.contagem.values()) == 20 and len(_indice(c)) == 20
    finally:
        c.encerrar("teste")


def test_as_capturas_param_com_pouco_espaco_no_disco(tmp_path):
    c, _, registro = _capturas(tmp_path, livre=lambda: 1024 ** 3)
    c.pedir("fundo", 1, None)
    _rodar_a_fila(c)
    assert c.parada == "pouco espaço no disco" and not (c.pasta / "indice.csv").exists()
    assert registro[-1][1]["livreBytes"] == 1024 ** 3
