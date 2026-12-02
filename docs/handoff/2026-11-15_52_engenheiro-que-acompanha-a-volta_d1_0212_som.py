"""Pedido 52, decisoes de 02/12 a tarde, item 20 (a partir do `_radio_offline.py`): a prova do som de cada fala.

A sessao passa pelo coach, pela volta ao vivo e pelo radio, como no `_radio_offline.py`, com o engenheiro ligado e a
voz de verdade da chave (o Piper cadu: os modelos de `data/radio/piper/` entram na pasta de dados temporaria por
links fisicos). Com `AT_DEMONSTRACAO=1`, no modo de demonstracao (a IA conta como o piloto). Para cada fala:
* **planejada:** apareceu na lista `falas` do engenheiro em algum quadro (o texto e o tipo);
* **gerada:** o audio dela existe e a duracao do arquivo bate com a do plano (0,05 s de tolerancia);
* **tocada:** o registro tem o disparo dela pelo `s` (a linha com a fala e `voz: true`), com o arquivo gerado.
Tambem as mensagens do engenheiro pela fila do radio (a troca de foco, o retorno da linha, a orientacao e o
debriefing): o audio de cada uma e a duracao.

Texto antigo do `_radio_offline.py`: o que o radio diria numa sessao gravada, fora do
tempo real, com a voz de verdade, com o engenheiro ligado ou desligado.

* `sem`: o radio do pedido 51 (`engenheiro=False`), com a volta do modelo;
* `com`: o radio com o engenheiro (ADR 0033): os avisos, os blocos de voz e o feedback no comeco dos blocos.

A sessao passa, amostra a amostra, pelo `LiveDrivingCoach`, a `VoltaAoVivo` e o `RadioDoEngenheiro`; o relogio
e o do gravador; o script espera cada audio ficar pronto (as variantes e os avisos). A "Sua melhor volta" e a do
modelo do repositorio. Os limites (7,3, 8,0 e 8,8 s) e a ordem do corte sao os do codigo. O registro do
engenheiro (`<sessao>.engenheiro.jsonl`) vai junto na saida.

Uso (na pasta backend): python <este arquivo> <pasta da sessao> <sem|com> <saida.json>
Atualizacao de 21/11: com `AT_D1_REGISTRO_ANTERIOR` (o `.engenheiro.jsonl` da rodada da sessao anterior), o registro
e copiado para a pasta de dados temporaria antes da sessao, para o foco vir da sessao anterior (ADR 0033, emenda de
21/11, item 5).
Decisoes de 22/11: com `AT_D1_CONFIG_DO_ENGENHEIRO` (um JSON com as chaves: nivel, escopo, curvas, treinoVoltas e
`iniciarTreino`), as chaves sao passadas ao engenheiro antes da sessao.
Decisoes de 26/11: a saida traz o ultimo `debriefing`, o plano de cada curva e o `entregueEm` de cada mensagem.
Com o engenheiro, o molde da fala vem de `AT_ENGENHEIRO_MOLDE` (a, b ou c; a emenda de 20/11). A saida traz `t0`
(o primeiro instante da gravacao): o relogio do radio e do registro e o da gravacao menos ele.
"""
import json
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, os.getcwd())

import core.live.driving_coach as dc  # noqa: E402
from core.assisted_analysis import volta_do_modelo as VM  # noqa: E402
from core.assisted_analysis.official_geometry import find_official_geometry  # noqa: E402
from core.assisted_analysis.reference_model import DriverReferenceModel, model_path  # noqa: E402
from core.coleta.estado import tempos_do_store  # noqa: E402
from core.leitura.arquivos import LeitorDoStore  # noqa: E402
from core.live.volta_ao_vivo import VoltaAoVivo  # noqa: E402
from core.radio.servico import RadioDoEngenheiro  # noqa: E402
from core.telemetry_events import COACHING_EVENT  # noqa: E402
from ml.data.recordings import Session, iter_laps  # noqa: E402

REPO = Path(os.getcwd()).parent
PASTA, MODO, SAIDA = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
SESSAO = PASTA.name
assert MODO in ("sem", "com"), MODO


class Relogio:
    agora = 0.0

    def time(self):
        return self.agora

    def monotonic(self):
        return self.agora


relogio = Relogio()
dc.time = relogio

modelo = DriverReferenceModel.load(model_path(REPO, "vhe_interlagos"))
geometria = find_official_geometry([REPO], "vhe_interlagos")
leitor = LeitorDoStore()
dados = VM.encontrar([REPO], "vhe_interlagos")
VM.anexar(modelo, dados)
assert modelo.use_reference("volta_do_modelo")
ref_id = modelo.reference_lap_id
tempo_ref = dados["tempo_s"]
volta_ref = VM.como_volta_do_store(dados)
from core.radio.analise import grade as _grade  # noqa: E402
_mm = (modelo.references.get("minha_melhor") or {}).get("lap_id")
_mv = leitor.ler_volta(REPO, str(_mm)) if _mm else None
SUA_MELHOR = {"grade": _grade(_mv), "tempoS": float(_mv["tempoS"]), "lapId": _mm} if _mv and _mv.get("tempoS") else None

meta_sessao = json.loads((PASTA / "metadata.json").read_text(encoding="utf-8"))
carro = (meta_sessao.get("metadata") or {}).get("carModel") or "rss_formula_rss_3_v6_2026"
store_meta = json.loads((REPO / "data" / "ml" / "laps_grid_v2_meta.json").read_text(encoding="utf-8"))
anteriores = [float(v["lap_time_s"]) for v in store_meta.get("laps") or []
              if str(v.get("session_id", "")) < SESSAO and v.get("origem") == "humano"
              and v.get("carModel") in (carro, None) and v.get("lap_time_s") is not None]
MELHOR_ANTES = min(anteriores) if anteriores else None


class Barramento:
    def schedule(self, topic, payload, loop=None):
        if topic == COACHING_EVENT:
            radio.on_coaching_event(payload)


coach = dc.LiveDrivingCoach(Barramento(), model_provider=lambda _t: modelo, geometry_provider=lambda _t: geometria)
volta = VoltaAoVivo(posicao=coach.posicao_oficial,
                    pontos=lambda: len(coach._projector.geometry.x) if coach._projector is not None else None)
PASTA_DE_DADOS = Path(tempfile.mkdtemp(prefix="radio_52_som_"))
(PASTA_DE_DADOS / "data" / "radio" / "piper").mkdir(parents=True, exist_ok=True)
for _m in (REPO / "data" / "radio" / "piper").glob("pt_BR-cadu-medium.onnx*"):
    os.link(_m, PASTA_DE_DADOS / "data" / "radio" / "piper" / _m.name)
_anterior = os.environ.get("AT_D1_REGISTRO_ANTERIOR")
if _anterior and Path(_anterior).is_file():
    (PASTA_DE_DADOS / "data" / "radio").mkdir(parents=True, exist_ok=True)
    (PASTA_DE_DADOS / "data" / "radio" / Path(_anterior).name).write_bytes(Path(_anterior).read_bytes())
radio = RadioDoEngenheiro(
    pasta_de_dados=PASTA_DE_DADOS,
    repositorio=lambda: REPO,
    posicao=coach.posicao_oficial,
    ultima_volta=lambda: coach.ultima_volta,
    referencia=lambda: {"tipo": modelo.reference_kind, "volta": ref_id, "tempoS": tempo_ref},
    sessao=lambda: SESSAO,
    relogio=lambda: relogio.agora,
    volta_fechada=volta.ultima_fechada,
    volta_de_referencia=lambda: volta_ref,
    volta_atual=volta.estado,
    melhor_do_store=lambda: MELHOR_ANTES,
    volta_parcial=volta.ultima_parcial,
    engenheiro=(MODO == "com"),
    raizes=lambda: [REPO],
    sua_melhor_volta=lambda: SUA_MELHOR,
)


_config = os.environ.get("AT_D1_CONFIG_DO_ENGENHEIRO")
if _config and MODO == "com":
    print("chaves do engenheiro:", radio.mudar_config_do_engenheiro(json.loads(_config)), flush=True)


def esperar_o_audio():
    for m in list(radio._pendentes):
        f = m.get("_futuro")
        if f is not None:
            f.result(timeout=300)
    eng = radio._eng()
    if eng is not None:
        for f in list(eng._audios.values()):
            f.result(timeout=300)


PLANEJADAS = {}
sessao = Session(session_id=SESSAO, directory=PASTA, track="vhe_interlagos")
t0 = None
quadros = 0
ATE_A_VOLTA = int(os.environ.get("AT_D1_ATE_A_VOLTA") or 0)   # 0: a sessao inteira
for lap in iter_laps(sessao):
    if ATE_A_VOLTA and lap.lap_number is not None and int(lap.lap_number) > ATE_A_VOLTA:
        break
    for d in lap.frame.to_dict("records"):
        ts = d.get("timestamp_s")
        if ts is None or ts != ts:
            continue
        t0 = ts if t0 is None else t0
        relogio.agora = float(ts) - t0

        def num(nome):
            v = d.get(nome)
            return float(v) if v is not None and v == v else None

        quadro = {"lap_time": num("lap_time_s"), "lap_number": d.get("lap_number"), "lap": d.get("lap_number"),
                  "world_x": num("x"), "world_z": num("z"), "speedKmh": num("speed_kmh"), "brake": num("brake"),
                  "throttle": num("throttle"), "track": "vhe_interlagos", "driver_id": "player_1",
                  "isAIControlled": d.get("ai_controlled")}
        coach.on_frame(quadro)
        volta.on_frame(quadro)
        radio.on_frame(quadro)
        esperar_o_audio()
        _e = radio._eng()
        if _e is not None:
            for _f in _e.falas:
                PLANEJADAS.setdefault((_f["tipo"], _f["texto"]), {"tipo": _f["tipo"], "texto": _f["texto"],
                                                                 "duracaoS": _f.get("duracaoS"), "trechos": _f["trechos"]})
        quadros += 1

saida = radio.desde(0)
CAMPOS = ("id", "origem", "voltaDoCarro", "sCarro", "velocidadeKmh", "titulo", "texto", "detalhe", "fala", "duracaoS",
          "falaMaxS", "causa", "piorCurva", "perdaS", "volta", "tempoS", "curva", "acuracia", "restaS", "janela",
          "entregueEm")
mensagens = [{k: m.get(k) for k in CAMPOS} for m in saida["mensagens"]]
registro = []
reg = radio.pasta_do_registro / f"{SESSAO}.engenheiro.jsonl"
if reg.exists():
    registro = [json.loads(x) for x in reg.read_text(encoding="utf-8").splitlines() if x.strip()]
eng = radio._eng()
resultado = {"sessao": SESSAO, "modo": MODO, "quadros": quadros, "t0": t0,
             "molde": os.environ.get("AT_ENGENHEIRO_MOLDE") if MODO == "com" else None,
             "falasPlanejadas": eng.falas if eng is not None else None,
             "configDoEngenheiro": eng.config_publica() if eng is not None else None,
             "debriefing": eng._debriefing_publico() if eng is not None else None,
             "planosDasCurvas": eng.planos_das_curvas if eng is not None else None,
             "referencia": {"tipo": modelo.reference_kind, "volta": ref_id, "tempoS": tempo_ref},
             "suaMelhor": SUA_MELHOR and SUA_MELHOR["lapId"], "melhorDoStoreAntes": MELHOR_ANTES,
             "pendentesNoFim": saida["pendentes"], "contagem": radio.contagem,
             "engenheiro": eng.estado_publico() if eng is not None else None,
             "blocos": eng.blocos if eng is not None else None,
             "mensagens": mensagens, "registroDoEngenheiro": registro}
# a prova do som (item 20)
import wave  # noqa: E402


def _duracao_do_arquivo(p):
    with wave.open(str(p)) as w:
        return w.getnframes() / w.getframerate()


falas = []
for (tipo, texto), f in PLANEJADAS.items():
    r = eng.audio(texto) if eng is not None else None
    arquivo, dur = (r if r else (None, None))
    existe = bool(arquivo) and Path(arquivo).is_file()
    medida = round(_duracao_do_arquivo(arquivo), 3) if existe else None
    tocadas = [x for x in registro if x.get("tipo") == tipo and x.get("fala") == texto and "sFala" in x]
    falas.append({**f, "arquivo": str(arquivo) if arquivo else None, "existe": existe, "duracaoDoPlanoS": dur,
                  "duracaoDoArquivoS": medida,
                  "duracaoBate": existe and dur is not None and abs(float(dur) - medida) <= 0.05,
                  "disparos": len(tocadas), "disparosComVoz": sum(1 for x in tocadas if x.get("voz") is True)})
msgs_eng = [m for m in saida["mensagens"] if m.get("origem") == "engenheiro"]
resultado["pendentesNoFimDetalhe"] = [
    {"titulo": m.get("titulo"), "origem": m.get("origem"), "ordem": m.get("_ordem"), "criadaEm": m.get("criadaEm"),
     "curvaS": m.get("_curvaS"), "duracaoS": m.get("duracaoS"), "texto": (m.get("texto") or "")[:120]}
    for m in radio._pendentes]
resultado["ocupadoAte"], resultado["fimDoRelogio"] = radio._ocupado_ate, relogio.agora
resultado["som"] = {
    "voz": radio.voz(), "demonstracao": radio.demonstracao,
    "planejadas": len(falas), "geradas": sum(1 for f in falas if f["existe"]),
    "duracaoBate": sum(1 for f in falas if f["duracaoBate"]),
    "tocadas": sum(1 for f in falas if f["disparosComVoz"] and f["existe"]),
    "disparosComVoz": sum(f["disparosComVoz"] for f in falas),
    "disparosSemArquivo": sum(f["disparosComVoz"] for f in falas if not f["existe"]),
    "mensagensDoEngenheiroPelaFila": len(msgs_eng),
    "mensagensDoEngenheiroComAudio": sum(1 for m in msgs_eng if m.get("duracaoS")),
    "trocaDeVoz": [x for x in registro if x.get("tipo") == "voz"],
    "falas": falas,
}
SAIDA.write_text(json.dumps(resultado, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
print("som:", {k: v for k, v in resultado["som"].items() if k not in ("falas",)}, flush=True)
por = {}
for m in mensagens:
    por.setdefault(m["origem"], []).append(m["duracaoS"] or 0)
print(SESSAO, MODO, quadros, "quadros;", {k: (len(v), round(min(v), 2), round(max(v), 2)) for k, v in por.items()},
      "pendentes:", saida["pendentes"], flush=True)
