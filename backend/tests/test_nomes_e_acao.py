"""ADR 0033, decisoes de 02/12 a tarde: os nomes oficiais das curvas, a instrucao com a acao e a intensidade, o
engenheiro dito pelo radio (a fila e o caminho do som no app do jogo) e as capturas so do jogo."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest

BACKEND = Path(__file__).resolve().parents[1]
REPO = BACKEND.parent
sys.path.insert(0, str(BACKEND))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from core.engenheiro import acao as A  # noqa: E402
from core.engenheiro import nomes as N  # noqa: E402


@pytest.fixture(autouse=True)
def _nomes_limpos():
    """O estado dos nomes e do processo: cada teste comeca e termina sem nomes, no modo padrao."""
    N.configurar("nomes", {})
    yield
    N.configurar("nomes", {})


# ── os nomes ────────────────────────────────────────────────────────────

def test_o_arquivo_de_interlagos_e_os_nomes_completos():
    nomes = N.ler([REPO], "vhe_interlagos")
    assert nomes["C01"] == "S do Senna" and nomes["C02"] == "S do Senna, segunda parte"
    assert nomes["C04"] == "Descida do Lago" and nomes["C05"] == "Descida do Lago, segunda parte"
    assert nomes["C10"] == "Bico de Pato" and nomes["C12"] == "Junção"
    # as duvidas (C07, C09 e C14) ficam com o numero ate a decisao do Eduardo
    assert {"C07", "C09", "C14"}.isdisjoint(nomes)
    d = json.loads((REPO / "data" / "pistas" / "vhe_interlagos" / "nomes_das_curvas.json").read_text("utf-8"))
    assert [c["trecho"] for c in d["curvas"]] == [f"C{k:02d}" for k in range(1, 15)]
    assert all(c.get("duvida") for c in d["curvas"] if c["nome"] is None)
    assert N.ler([REPO], "pista_sem_arquivo") == {}


def test_o_nome_falado_e_escrito_e_a_chave_dos_numeros():
    N.configurar("nomes", N.ler([REPO], "vhe_interlagos"))
    assert N.falado("C04") == "Descida do Lago" and N.escrito("C04") == "Descida do Lago"
    assert N.falado("C07") == "Sete" and N.escrito("C07") == "Curva 7" and N.no_mapa("C07") == "7"
    assert N.com_artigo("C04") == "na Descida do Lago" and N.com_artigo("C08") == "no Pinheirinho"
    N.configurar("numeros")
    assert N.falado("C04") == "Quatro" and N.escrito("C04") == "Curva 4" and N.no_mapa("C04") == "4"
    assert N.com_artigo("C04") == "na curva 4"
    N.configurar("invalido")
    assert N.modo() == "nomes"


def test_o_radio_diz_o_nome_da_curva():
    from core.radio.texto import _nome_falado

    assert _nome_falado("C04") == "Curva 4"
    N.configurar("nomes", {"C04": "Descida do Lago"})
    assert _nome_falado("C04") == "Descida do Lago" and _nome_falado("C09") == "Curva 9" and _nome_falado(None) is None


# ── a intensidade e a marcha ───────────────────────────────────────────

def test_a_classe_da_freada_vem_da_velocidade_que_a_curva_tira():       # pedido 58: era o pico da volta
    assert A.classe(250.0, 150.0) == "forte" and A.classe(200.0, 135.0) == "médio"      # 40 % e 32,5 %
    assert A.classe(200.0, 160.0) == "leve" and A.classe(200.0, 180.0) == "toque"       # 20 % e 10 %
    assert A.classe(None, 100.0) is None                                              # sem dado, sem classe
    assert A.freie("forte") == "freie forte" and A.reduza(3) == "reduza para a terceira" and A.reduza(None) is None


def test_a_desaceleracao_vem_da_velocidade_e_nao_do_pedal():
    """A volta de 1.000 m: freia de 250 para 100 km/h entre 300 e 400 m (forte) e de 200 para 160 entre 700 e 750
    (leve); o pedal da IA fica cheio o tempo todo e nao muda nada."""
    from test_lap_origin import circular_track
    from core.engenheiro import regras as R

    track = circular_track()
    s = np.asarray(track.s, float)
    v = np.full(s.size, 250.0)
    v[(s >= 300) & (s < 400)] = 250.0 - (s[(s >= 300) & (s < 400)] - 300.0) * 1.5
    v[(s >= 400) & (s < 700)] = 100.0 + (s[(s >= 400) & (s < 700)] - 400.0) / 3.0
    v[(s >= 700) & (s < 750)] = 200.0 - (s[(s >= 700) & (s < 750)] - 700.0) * 0.8
    v[s >= 750] = 160.0
    g = {"velocidade": v, "freio": np.ones(s.size), "acelerador": np.zeros(s.size)}
    dec = A.desaceleracao(g, track)
    # em 380 m: 130 km/h perdendo 1,5 km/h por metro = 36,1 x 0,417 / 9,81 = 1,53 g
    assert dec[np.argmin(np.abs(s - 380))] == pytest.approx(1.53, abs=0.05) and dec[np.argmin(np.abs(s - 600))] < 0.1
    g2 = dict(g, freio=np.zeros(s.size))
    assert np.allclose(A.desaceleracao(g2, track), dec)                              # o pedal nao entra
    trechos = R.trechos_da_pista(track)
    assert trechos  # a pista de teste tem curvas
    g["marcha"] = np.where(s < 330, 6.0, 3.0)
    assert A.marcha_para_reduzir(g, track, 300.0, 420.0) == 3
    assert A.marcha_para_reduzir({k: g[k] for k in ("velocidade",)}, track, 300.0, 420.0) is None
    assert A.marcha_para_reduzir(dict(g, marcha=np.full(s.size, 4.0)), track, 300.0, 420.0) is None


def test_a_grade_leva_a_marcha_quando_a_volta_tem():
    from core.radio.analise import grade

    linhas = {"elapsed": [0.0, 1.0, 2.0], "velocidade": [10.0, 20.0, 30.0], "acelerador": [1, 1, 1], "freio": [0, 0, 0],
              "lateral": [0.0, 0.0, 0.0]}
    assert "marcha" not in grade(linhas)
    assert list(grade({**linhas, "marcha": [3, None, 4]})["marcha"]) == [3.0, 3.0, 4.0]


# ── os textos com a referencia e a acao ────────────────────────────────

def test_os_textos_dizem_o_nome_a_referencia_e_a_acao():
    from core.engenheiro import explicacao as E
    from test_engenheiro import PLACA_E_ZEBRA, _trechos_de_teste, _volta_da_c02
    from test_lap_origin import circular_track

    N.configurar("nomes", {"C02": "Descida do Lago", "C01": "Pinheirinho"})
    track = circular_track()
    trechos = _trechos_de_teste(track)
    g = _volta_da_c02(track)
    m = E.medidas_da_curva(g, track, trechos, 1, "esquerda", PLACA_E_ZEBRA)
    seg = E._seguinte("pé embaixo", "C01")
    assert seg == "o Pinheirinho é de pé embaixo"
    t = E.textos_da_curva(m, 2, "frenagem", seg, float(track.length), acao={"classe": "forte", "marcha": 3})
    assert t["iniciante"] == "Descida do Lago, à esquerda: freie forte e reto quase na placa de 100."
    assert t["amador"] == ("Descida do Lago: pela direita, freie forte quase na placa de 100, reduza para a terceira, "
                           "contorne controlando o freio e o acelerador e acelere no ápice.")
    for nivel in ("iniciante", "amador", "pro"):
        assert "placa de 100" in t[nivel] or "do 100" in t[nivel]                    # a referencia externa
        assert "freie" in t[nivel]                                                    # a acao
    pe = E.textos_da_curva(m, 2, "pé embaixo", None, float(track.length))
    assert pe["iniciante"] == "Descida do Lago, à esquerda: mantenha o pé embaixo."
    alivio = E.textos_da_curva(m, 2, "alívio", None, float(track.length))
    assert alivio["iniciante"].startswith("Descida do Lago, à esquerda: tire o pé do acelerador")
    N.configurar("numeros")
    assert E.textos_da_curva(m, 2, "frenagem", None, float(track.length))["iniciante"].startswith("Dois, à esquerda:")


def test_a_ficha_o_lembrete_e_o_retorno_dizem_o_que_fazer():
    from core.engenheiro import ficha as F
    from core.engenheiro import marcos as M
    from test_engenheiro import PLACAS_DA_C02, _trechos_de_teste, _volta_de_teste
    from test_lap_origin import circular_track

    N.configurar("nomes", {"C02": "Ferradura"})
    track = circular_track()
    trechos = _trechos_de_teste(track)
    g = _volta_de_teste(track)
    f = F.ficha_da_curva(1, {"grade": g, "tempoS": float(track.length) / 50.0}, track, trechos, PLACAS_DA_C02,
                         M.pontos_de_referencia(PLACAS_DA_C02), None)
    assert f["lembrete"] == "Ferradura: freie forte entre a placa de 100 e a de 50."
    assert f["fala"].startswith("Ferradura. Freie forte entre a placa de 100 e a de 50.")
    assert f["escrita"].startswith("Ferradura; freie forte")
    r = F.fala_do_retorno(f, {"aplicada": False, "difM": -12.0})
    assert r == "Ferradura: freou 12 metros antes do ponto. Na próxima, freie forte entre a placa de 100 e a de 50."
    assert F.fala_do_retorno(f, {"aplicada": True, "difM": 0.0}).endswith(
        "freou no ponto. Mantenha: freie forte entre a placa de 100 e a de 50.")


# ── o engenheiro: a chave, a troca de foco e o estado publico ─────────

def test_a_chave_dos_nomes_e_a_troca_de_foco_dita_pelo_radio(tmp_path):
    from core.engenheiro.servico import ORDEM_DA_ANALISE, ORDEM_DO_TREINO, Engenheiro
    from test_engenheiro import _engenheiro_de_teste
    from test_lap_origin import circular_track

    assert Engenheiro._validar({})["nomesDasCurvas"] == "nomes"
    assert Engenheiro._validar({"nomesDasCurvas": "numeros"})["nomesDasCurvas"] == "numeros"
    assert Engenheiro._validar({"nomesDasCurvas": "x"})["nomesDasCurvas"] == "nomes"
    assert ORDEM_DO_TREINO == 0 and ORDEM_DA_ANALISE == 1                         # na frente do resumo (2)
    N.configurar("nomes", {"C02": "Ferradura"})
    e = _engenheiro_de_teste(circular_track())
    e.fichas_base = {"C02": {"acaoCurta": "freie forte entre a placa de 100 e a de 50"}}
    Engenheiro._novo_foco(e, 1, 3, "teste", None)
    m = Engenheiro.tirar_mensagens(e)
    assert [x["fala"] for x in m] == ["Foco agora na Ferradura: freie forte entre a placa de 100 e a de 50."]
    assert m[0]["_ordem"] == 0 and m[0]["titulo"] == "Engenheiro · foco · Ferradura"


def test_o_engenheiro_le_os_nomes_da_pista_ao_subir(tmp_path):
    from core.engenheiro.servico import Engenheiro
    from test_lap_origin import circular_track

    (tmp_path / "data" / "pistas" / "vhe_interlagos").mkdir(parents=True)
    (tmp_path / "data" / "pistas" / "vhe_interlagos" / "nomes_das_curvas.json").write_text(
        json.dumps({"curvas": [{"trecho": "C01", "nome": "S do Senna"}, {"trecho": "C02", "nome": None}]}), "utf-8")
    config = tmp_path / "engenheiro_config.json"
    config.write_text(json.dumps({"nomesDasCurvas": "numeros"}), "utf-8")
    e = Engenheiro(circular_track(), None, lambda: [tmp_path], lambda fala: None, lambda linha: None, config_path=config)
    assert e.config["nomesDasCurvas"] == "numeros" and N.escrito("C01") == "Curva 1"
    Engenheiro.mudar_config(e, {"nomesDasCurvas": "nomes"})
    assert N.escrito("C01") == "S do Senna" and N.escrito("C02") == "Curva 2"
    assert json.loads(config.read_text("utf-8"))["nomesDasCurvas"] == "nomes"
    pub = Engenheiro.estado_publico(e)
    assert pub["nomesDasCurvas"]["modo"] == "nomes"


def test_os_rotulos_do_mapa_tem_o_nome_o_apice_e_a_direcao_de_fora():
    from core.radio.analise import Pista
    from core.radio.janelas import carregar_geometria
    from core.radio.minimapa import rotulos_das_curvas

    track = carregar_geometria(REPO)
    if track is None:
        pytest.skip("sem a geometria oficial no repositorio")
    p = Pista.da_geometria(track)
    N.configurar("nomes", {"C01": "S do Senna"})
    r = rotulos_das_curvas(track, p.segmentos)
    assert len(r) == 14 and r[0]["nome"] == "S do Senna" and r[1]["nome"] == "2" and len(r[0]["apice"]) == 2
    assert abs(float(np.hypot(*r[0]["fora"])) - 1.0) < 1e-3


# ── o app do jogo e as capturas ────────────────────────────────────────

def test_o_app_do_jogo_toca_o_engenheiro_pelo_endereco_e_devolve_a_mensagem_cortada():
    lua = (REPO / "tools" / "csp_app" / "radio_engenheiro" / "radio_engenheiro.lua").read_text("utf-8")
    assert "local fonte = url or arquivo" in lua                                   # o endereco primeiro
    assert "table.insert(estado.fila, 1, cortada)" in lua                          # a mensagem cortada volta
    assert "posicao < desde + 0.3" in lua                                          # o "tocou" de verdade
    assert "mini.nomesNaPista = function()" in lua and "pcall(mini.nomesNaPista)" in lua
    manifest = (REPO / "tools" / "csp_app" / "radio_engenheiro" / "manifest.ini").read_text("utf-8")
    assert "VERSION = 0.12.1" in manifest


def test_o_conferidor_do_lua_avisa_quando_o_sdk_nao_existe(tmp_path):
    r = subprocess.run([sys.executable, str(REPO / "tools" / "csp_app" / "conferir_lua.py"),
                        str(REPO / "tools" / "csp_app" / "radio_engenheiro" / "radio_engenheiro.lua"),
                        str(tmp_path / "nao_existe" / "lib.lua")], capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 2 and "NAO foram conferidos" in r.stdout


def test_a_captura_sem_a_janela_do_jogo_e_a_tela_inteira_com_o_motivo():
    from core import capturas_da_demonstracao as CD

    assert CD.area_do_jogo("uma janela que nao existe 1234") is None
    assert "area" in CD.COLUNAS


def test_o_resumo_vai_para_a_frente_da_fila_mas_atras_do_engenheiro(tmp_path):
    """Decisoes de 02/12 a tarde, item 2: na linha, o resumo passava na frente da troca de foco (ordem 0) que ja estava
    na fila (o `appendleft` do pedido 35); agora ele fica atras das mensagens do engenheiro e na frente do coach."""
    from test_radio import _Pista, _radio

    pista = _Pista()
    radio = _radio(tmp_path, pista)
    radio._pendentes.append({"origem": "engenheiro", "titulo": "foco", "_ordem": 0})
    radio._pendentes.append({"origem": "engenheiro", "titulo": "retorno", "_ordem": 1})
    radio._pendentes.append({"origem": "coach", "titulo": "frase"})
    radio._por_o_resumo_na_fila({"origem": "resumo", "titulo": "Volta 5"})
    assert [m["titulo"] for m in radio._pendentes] == ["foco", "retorno", "Volta 5", "frase"]
    src = (BACKEND / "core" / "radio" / "servico.py").read_text("utf-8")
    assert "self._pendentes.appendleft(self._nova(mensagem))" not in src


def test_a_instrucao_do_engenheiro_sai_com_o_radio_livre_sem_esperar_o_bloco(tmp_path):
    """Decisoes de 02/12 a tarde, item 1 (lacuna): a mensagem do engenheiro na frente da fila e entregue no primeiro
    quadro com o radio livre, mesmo fora de um bloco de voz (com o carro andando), na variante que cabe no limite."""
    from test_radio import QUADRO, _Pista, _radio

    pista = _Pista()
    radio = _radio(tmp_path, pista)

    class _Eng:
        ativo, config, planos_das_curvas, L, versao = True, {"ligado": True}, {}, 1000.0, 1

        def no_quadro(self, *a, **k):
            return []

        def tirar_mensagens(self):
            return []

        def bloco_em(self, s):
            return None                                   # fora de qualquer bloco de voz

        def reta_longa(self, b):
            return False

        def reserva(self, s):
            return None

        def nova_sessao(self, *a, **k):
            return None

        def estado_publico(self, *a, **k):
            return {}

    radio._engenheiro = _Eng()
    radio._acompanhar_a_volta_lenta = lambda pos: None
    arquivo = tmp_path / "foco.wav"
    arquivo.write_bytes(b"RIFF")
    radio._pendentes.append({"origem": "engenheiro", "titulo": "Engenheiro · foco · Ferradura", "falaMaxS": 8.0,
                             "fala": "Foco agora na Ferradura.", "falas": ["Foco agora na Ferradura."], "criadaEm": 0.0,
                             "_ordem": 0, "_variantes": [(0, arquivo, 4.6, "Foco agora na Ferradura.")]})
    pista.s = 1850.0
    radio.on_frame(QUADRO)
    entregues = radio.desde(0)["mensagens"]
    assert [m["titulo"] for m in entregues] == ["Engenheiro · foco · Ferradura"] and entregues[0]["duracaoS"] == 4.6


def test_toda_constante_do_engenheiro_usada_no_lua_existe():
    """03/12: em 02/12 a 0.12.0 lia `ENGC.ESPERA_PELO_ENDERECO_S`, que estava na tabela `eng`: o nil quebrou o
    acompanhamento das falas e dos bipes depois da primeira fala, sem log. Toda constante (MAIUSCULA) lida de `ENGC` ou
    de `eng` tem de estar na tabela ou ser atribuida depois (`eng.X = ...`)."""
    import re

    lua = (REPO / "tools" / "csp_app" / "radio_engenheiro" / "radio_engenheiro.lua").read_text("utf-8")

    def definidas(nome):
        i = lua.index(f"local {nome} = {{")
        prof, j = 0, i
        for k in range(i, len(lua)):
            if lua[k] == "{":
                prof += 1
            elif lua[k] == "}":
                prof -= 1
                if prof == 0:
                    j = k
                    break
        bloco = lua[i:j]
        dentro = set(re.findall(r"^\s{2}([A-Za-z_]+)\s*=", bloco, re.M))
        depois = set(re.findall(rf"^{nome}\.([A-Za-z_]+)\s*=", lua, re.M))
        return dentro | depois

    for nome in ("ENGC", "eng"):
        usadas = set(re.findall(rf"{nome}\.([A-Z][A-Z_]+)", lua))
        assert usadas - definidas(nome) == set(), (nome, usadas - definidas(nome))
    assert "pcall(acompanharOsAvisos)" in lua                         # o erro vai para o log, uma vez
