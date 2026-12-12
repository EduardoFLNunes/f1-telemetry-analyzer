"""Pedido 58 (ADR 0033, emenda de 10/12): a frenagem pelo que a curva pede, e o erro do piloto explicado.
So dados sinteticos: nenhuma gravacao."""
from __future__ import annotations

import pytest

from core.engenheiro import acao as A
from core.engenheiro import incidente as I

L = 1000.0


def _amostra(t, s, v=150.0, freio=0.0, acel=1.0, latg=0.0, deriva=1.0, rodas=0):
    return {"t": t, "s": s % L, "v": v, "freio": freio, "acelerador": acel, "latg": latg, "deriva": deriva,
            "rodasFora": rodas}


def _passar(r, amostras):
    return [e for e in (r.quadro(a) for a in amostras) if e is not None]


def _rodada(freio=0.9, acel=0.0, latg=2.0, de=100.0):
    """2 s normais (freando a partir da metade), a traseira escapa e o carro roda, depois volta a andar."""
    out, t, s = [], 0.0, de
    for i in range(120):                       # normal
        out.append(_amostra(t, s, v=180.0, freio=freio if i >= 60 else 0.0, acel=acel if i >= 60 else 1.0,
                            latg=latg if i >= 90 else 0.0, deriva=2.0))
        t, s = t + 1 / 60, s + 0.8
    for d in (15.0, 30.0):                     # escapando
        out.append(_amostra(t, s, v=120.0, freio=freio, acel=acel, latg=latg, deriva=d))
        t, s = t + 0.2, s + 5
    for _ in range(180):                       # rodando e parado
        out.append(_amostra(t, s, v=30.0, deriva=120.0))
        t += 1 / 60
    for _ in range(120):                       # voltou
        out.append(_amostra(t, s, v=80.0, deriva=2.0))
        t, s = t + 1 / 60, s + 0.4
    return out


# ── a frenagem proporcional ─────────────────────────────────────────────

@pytest.mark.parametrize("v0, v1, classe", [(277, 107, "forte"), (221, 112, "forte"), (200, 130, "médio"),
                                            (236, 175, "leve"), (131, 117, "toque")])
def test_a_classe_vem_do_quanto_a_curva_tira_de_velocidade(v0, v1, classe):
    assert A.classe(v0, v1) == classe


def test_nunca_ha_forte_por_padrao():
    assert A.classe(None, 100) is None and A.classe(200, None) is None and A.classe(0.0, 0.0) is None
    assert A.freie(None) == "freie" and A.freie("leve") == "freie leve"
    assert "só um toque" in A.freie(A.TOQUE)


def test_a_cautela_pede_uma_classe_a_menos():
    assert [A.um_abaixo(c) for c in ("forte", "médio", "leve", A.TOQUE, None)] == ["médio", "leve", "leve", A.TOQUE, None]


# ── o detector ─────────────────────────────────────────────────────────

def test_a_rodada_vira_um_evento_so_com_o_instante_em_que_o_carro_escapou():
    eventos = _passar(I.Rastreador(L), _rodada())
    assert len(eventos) == 1 and eventos[0]["tipo"] == "rodada"
    e = eventos[0]
    assert e["freio"] == pytest.approx(0.9) and e["latg"] == pytest.approx(2.0)
    assert e["v"] == pytest.approx(180.0)                     # antes de escapar, nao a velocidade girando


def test_dirigir_normal_nao_dispara():
    amostras = [_amostra(i / 60, 100 + i, deriva=6.0, rodas=2) for i in range(600)]
    assert _passar(I.Rastreador(L), amostras) == []


def test_a_saida_de_pista_dispara_com_3_rodas_fora():
    amostras = [_amostra(i / 60, 100 + i * 0.5, rodas=3 if 60 <= i < 150 else 0, acel=0.8) for i in range(400)]
    eventos = _passar(I.Rastreador(L), amostras)
    assert [e["tipo"] for e in eventos] == ["saída"]


def test_o_carro_movido_para_os_boxes_nao_vira_erro():
    r = I.Rastreador(L)
    _passar(r, [_amostra(0.0, 100.0), _amostra(0.1, 600.0)])
    assert len(r.passado) == 1


def test_a_frenagem_da_passagem():
    r = I.Rastreador(L)
    _passar(r, [_amostra(i / 60, 100 + i, v=200.0 - i / 10, freio=0.8 if i >= 50 else 0.0) for i in range(100)])
    assert r.frenagem(100.0, 190.0) == {"sFreada": 150.0, "vFreadaKmh": pytest.approx(195.0)}
    assert r.frenagem(500.0, 600.0) is None


# ── a causa ─────────────────────────────────────────────────────────────

def _evento(tipo="rodada", s=300.0, freio=0.0, acel=0.0, latg=2.0, antes=0.0):
    return {"tipo": tipo, "s": s, "v": 150.0, "freio": freio, "acelerador": acel, "latg": latg,
            "aceleradorAntes": antes, "tInicio": 1.0}


@pytest.mark.parametrize("evento, codigo", [
    (_evento(freio=0.9), "freio virando"),
    (_evento(freio=0.9, latg=0.2), "freio na reta"),
    (_evento(acel=1.0), "acelerador"),
    (_evento(acel=0.0, antes=1.0), "tirou o pé"),
    (_evento(), "entrada rápida"),
    (_evento("saída", s=200.0), "chegou rápido"),
    (_evento("saída", s=400.0), "abriu na saída"),
])
def test_a_causa_pelo_que_o_piloto_fazia_quando_o_carro_escapou(evento, codigo):
    assert I.causa(evento, 350.0, L)["codigo"] == codigo


def test_o_detalhe_compara_com_a_passagem_limpa_dele():
    c = I.causa(_evento(freio=0.9), 350.0, L, {"sFreada": 260.0, "vFreadaKmh": 220.0},
                {"sFreada": 240.0, "vFreadaKmh": 220.0})
    assert c["detalhe"] == "freou 20 metros depois da sua volta limpa"
    c = I.causa(_evento(freio=0.9), 350.0, L, {"sFreada": 240.0, "vFreadaKmh": 232.0},
                {"sFreada": 240.0, "vFreadaKmh": 220.0})
    assert c["detalhe"] == "chegou 12 quilômetros por hora mais rápido que na sua volta limpa"


def test_a_frase_diz_o_porque_e_na_segunda_vez_muda_a_orientacao():
    c = I.causa(_evento(freio=0.9), 350.0, L)
    um = I.fala_do_erro("Ferradura", "rodada", c, 1, "freie leve logo depois da placa de 50")
    assert um.startswith("Ferradura: você rodou: ainda estava freando forte com o carro virando.")
    assert "A curva pede: freie leve" in um
    dois = I.fala_do_erro("Ferradura", "rodada", c, 2, None, "freie leve antes da placa de 50")
    assert "de novo, 2 vezes" in dois and "Mude: freie leve antes da placa de 50, até passar limpo." in dois
    pe = I.fala_do_erro("Mergulho", "rodada", I.causa(_evento(acel=1.0), 350.0, L), 2, None, "freie leve")
    assert "Acelere aos poucos, desvirando o volante. Mude: freie leve" in pe


# ── o engenheiro ────────────────────────────────────────────────────────

def _quadro(a):
    import math

    rad = math.radians(a["deriva"])
    return {"speedKmh": a["v"], "brake": a["freio"], "throttle": a["acelerador"], "sessionTime": a["t"],
            "carPhysics": {"motion": {"localVelocity": {"x": math.sin(rad), "y": 0.0, "z": math.cos(rad)},
                                      "accG": {"lateral": a["latg"]}},
                           "environment": {"tyresOut": a["rodasFora"]}}}


def _dirigir(e, amostras):
    for a in amostras:
        e.amostra(_quadro(a), {"s": a["s"], "desdeALinha": True})


def _engenheiro():
    from test_engenheiro import _engenheiro_que_ensina
    from test_lap_origin import circular_track

    e, g, total = _engenheiro_que_ensina(circular_track(), escopo="inteira", nivel="iniciante")
    e.rastreador = I.Rastreador(e.L)
    return e


def _rodada_na_c02(e, atraso_s):
    k = e._k("C02")
    de = float(e.fichas_base["C02"]["sFreada"]) - 40.0
    return [{**a, "t": a["t"] + atraso_s, "s": (de + (a["s"] - 100.0) * 0.4) % e.L} for a in _rodada()], k


def test_a_rodada_e_explicada_na_fila_do_radio():
    e = _engenheiro()
    amostras, _ = _rodada_na_c02(e, 0.0)
    _dirigir(e, amostras)
    ms = [m for m in e.tirar_mensagens() if "erro" in m["titulo"]]
    assert len(ms) == 1 and "você rodou" in ms[0]["texto"] and ms[0]["_ordem"] == 0
    assert any(x["tipo"] == "erro do piloto" and x["trecho"] == "C02" for x in e.linhas)


def test_rodar_de_novo_na_mesma_curva_muda_o_ponto_e_a_forca():
    e = _engenheiro()
    antes = dict(e.fichas_base["C02"])
    for n in range(2):
        amostras, _ = _rodada_na_c02(e, 100.0 * n)
        _dirigir(e, amostras)
    depois = e._ficha_de("C02")
    assert depois["cautela"] and e.cautela["C02"]["sFreada"] < antes["sFreada"]
    assert depois["sFreada"] == pytest.approx(e.cautela["C02"]["sFreada"], abs=0.1)
    assert depois["intensidade"] == A.um_abaixo(antes["intensidade"])
    texto = e.tirar_mensagens()[-1]["texto"]
    assert "Mude:" in texto and "20 metros mais cedo que o normal, até passar limpo." in texto


def test_duas_passagens_limpas_desfazem_a_cautela():
    e = _engenheiro()
    for n in range(2):
        amostras, k = _rodada_na_c02(e, 100.0 * n)
        _dirigir(e, amostras)
    e.rastreador.zerar()                    # as voltas seguintes nao tem o carro de lado
    for _ in range(3):                      # a primeira fecha a passagem da rodada, que nao conta
        e._fechar_a_passagem(e._k("C02"), True)
    assert "C02" not in e.cautela and not e._ficha_de("C02")["cautela"]


def test_parado_nos_boxes_o_debriefing_traz_o_erro_sem_esperar_o_bloco():
    e = _engenheiro()
    amostras, _ = _rodada_na_c02(e, 0.0)
    _dirigir(e, amostras)
    e.tirar_mensagens()
    t0 = amostras[-1]["t"]
    parado = [_amostra(t0 + 1 + i, amostras[-1]["s"], v=0.0, deriva=0.0) for i in range(15)]
    _dirigir(e, parado)
    ms = e.tirar_mensagens()
    assert e.debriefing["entregue"] and any("você rodou" in m["texto"] for m in ms)
    assert not any("Box" in m["texto"] for m in ms)


def test_o_que_o_replay_mostrou_curva_de_pe_embaixo_nao_toma_a_freada_da_seguinte():
    from types import SimpleNamespace

    from core.engenheiro.servico import Engenheiro

    def trecho(nome, entrada, apice, saida):
        return SimpleNamespace(nome=nome, tem_curva=True, entrada_s=entrada, apice_s=apice, saida_s=saida)

    e = SimpleNamespace(L=4000.0, trechos=[trecho("C09", 2500, 2580, 2640), trecho("C10", 2680, 2760, 2800)],
                        fichas_base={"C09": {"sFreada": None}, "C10": {"sFreada": 2620.0}})
    assert Engenheiro._curva_de(e, 2660.0) == 1      # mais perto do apice da C09, mas ja na freada da C10
    assert Engenheiro._curva_de(e, 2570.0) == 0


def test_a_saida_antes_do_apice_sem_chegar_mais_rapido_nem_mais_tarde_nao_e_chegou_rapido():
    c = I.causa(_evento("saída", s=200.0), 350.0, L, {"sFreada": 210.0, "vFreadaKmh": 211.0},
                {"sFreada": 240.0, "vFreadaKmh": 220.0})
    assert c["codigo"] == "saiu na entrada" and "não foi por chegar mais rápido" in c["fato"]


def test_a_passagem_quase_parada_ou_fora_da_pista_nao_serve_de_limpa():
    r = I.Rastreador(L)
    for i, (v, rodas) in enumerate([(200.0, 0), (30.0, 0), (80.0, 0)]):
        r.quadro({"t": i * 0.1, "s": 100.0 + 10 * i, "v": v, "freio": 0.0, "acelerador": 0.0, "latg": 0.0,
                  "deriva": 0.0, "rodasFora": rodas})
    assert r.passou_mal(90.0, 150.0) and not r.passou_mal(115.0, 150.0)
