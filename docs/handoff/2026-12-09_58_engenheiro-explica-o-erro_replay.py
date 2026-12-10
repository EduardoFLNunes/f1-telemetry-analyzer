"""Pedido 58: uma sessao gravada, quadro a quadro, pelo coach, pela volta ao vivo e pelo radio com o engenheiro
deste codigo, sem voz de verdade; e a tabela de cada passagem pelas curvas. So leitura das gravacoes.

Uso (na pasta backend): python <este arquivo> <raiz dos dados> <pasta da sessao> <saida.json> [registro anterior]

`raiz dos dados` e o repositorio com `data/` (a pasta principal, so lida). Os dados do radio vao para uma pasta
temporaria. As chaves do engenheiro sao as de `data/radio/engenheiro_config.json` da raiz.
"""
import json
import math
import os
import sys
import tempfile
from concurrent.futures import Future
from pathlib import Path

sys.path.insert(0, os.getcwd())

import core.live.driving_coach as dc  # noqa: E402
from core.assisted_analysis import volta_do_modelo as VM  # noqa: E402
from core.assisted_analysis.official_geometry import find_official_geometry  # noqa: E402
from core.assisted_analysis.reference_model import DriverReferenceModel, model_path  # noqa: E402
from core.leitura.arquivos import LeitorDoStore  # noqa: E402
from core.live.volta_ao_vivo import VoltaAoVivo  # noqa: E402
from core.radio.analise import grade as _grade  # noqa: E402
from core.radio.servico import RadioDoEngenheiro  # noqa: E402
from core.telemetry_events import COACHING_EVENT  # noqa: E402

REPO, PASTA, SAIDA = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
ANTERIOR = Path(sys.argv[4]) if len(sys.argv) > 4 else None
SESSAO = PASTA.name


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
volta_ref = VM.como_volta_do_store(dados)
_mm = (modelo.references.get("minha_melhor") or {}).get("lap_id")
_mv = leitor.ler_volta(REPO, str(_mm)) if _mm else None
SUA_MELHOR = {"grade": _grade(_mv), "tempoS": float(_mv["tempoS"]), "lapId": _mm} if _mv and _mv.get("tempoS") else None


class Barramento:
    def schedule(self, topic, payload, loop=None):
        if topic == COACHING_EVENT:
            radio.on_coaching_event(payload)


coach = dc.LiveDrivingCoach(Barramento(), model_provider=lambda _t: modelo, geometry_provider=lambda _t: geometria)
volta = VoltaAoVivo(posicao=coach.posicao_oficial,
                    pontos=lambda: len(coach._projector.geometry.x) if coach._projector is not None else None)
DADOS = Path(tempfile.mkdtemp(prefix="radio_58_"))
if ANTERIOR and ANTERIOR.is_file():
    (DADOS / "data" / "radio").mkdir(parents=True, exist_ok=True)
    (DADOS / "data" / "radio" / ANTERIOR.name).write_bytes(ANTERIOR.read_bytes())
radio = RadioDoEngenheiro(
    pasta_de_dados=DADOS, repositorio=lambda: REPO, posicao=coach.posicao_oficial,
    ultima_volta=lambda: coach.ultima_volta,
    referencia=lambda: {"tipo": modelo.reference_kind, "volta": modelo.reference_lap_id, "tempoS": dados["tempo_s"]},
    sessao=lambda: SESSAO, relogio=lambda: relogio.agora, volta_fechada=volta.ultima_fechada,
    volta_de_referencia=lambda: volta_ref, volta_atual=volta.estado, melhor_do_store=lambda: None,
    volta_parcial=volta.ultima_parcial, engenheiro=True, raizes=lambda: [REPO], sua_melhor_volta=lambda: SUA_MELHOR)


def _voz_falsa(fala):
    f = Future()
    f.set_result((DADOS / "x.wav", max(1.0, len(str(fala).split()) / 2.5)))
    return f


radio._falar_o_aviso = _voz_falsa
radio._gerar_audio = lambda mensagem: None
config = REPO / "data" / "radio" / "engenheiro_config.json"
if config.is_file():
    radio.mudar_config_do_engenheiro(json.loads(config.read_text(encoding="utf-8")))

quadros, amostras, t0 = 0, [], None
with open(PASTA / "player.jsonl", encoding="utf-8") as arquivo:
    for linha in arquivo:
        try:
            d = json.loads(linha)
        except ValueError:
            continue
        if d.get("type") != "player":
            continue
        quadro = d["sample"]
        t = float(d["timestamp"]) / 1000.0
        t0 = t if t0 is None else t0
        relogio.agora = t - t0
        quadro["isAIControlled"] = bool(((quadro.get("carPhysics") or {}).get("controls") or {}).get("isAIControlled"))
        quadro["track"], quadro["driver_id"] = "vhe_interlagos", "player_1"
        coach.on_frame(quadro)
        volta.on_frame(quadro)
        radio.on_frame(quadro)
        quadros += 1
        pos = coach.posicao_oficial()
        if pos is None:
            continue
        fisica = quadro.get("carPhysics") or {}
        local = (fisica.get("motion") or {}).get("localVelocity") or {}
        accg = (fisica.get("motion") or {}).get("accG") or {}
        v = float(quadro.get("speedKmh") or 0.0)
        deriva = math.degrees(math.atan2(abs(local.get("x") or 0.0), local.get("z") or 0.0)) if v >= 20 else 0.0
        amostras.append((relogio.agora, float(pos["s"]), pos.get("volta"), v, float(quadro.get("brake") or 0.0),
                         float(quadro.get("throttle") or 0.0), deriva, abs(float(accg.get("lateral") or 0.0)),
                         int((fisica.get("environment") or {}).get("tyresOut") or 0), quadro["isAIControlled"]))

eng = radio._eng()
registro = []
reg = DADOS / "data" / "radio" / f"{SESSAO}.engenheiro.jsonl"
if reg.exists():
    registro = [json.loads(x) for x in reg.read_text(encoding="utf-8").splitlines() if x.strip()]


# ── as passagens por curva ──────────────────────────────────────────────
L = eng.L
passagens = []
voltas = sorted({a[2] for a in amostras if a[2] is not None})
for k, trecho in enumerate(eng.trechos):
    if not trecho.tem_curva:
        continue
    ficha = eng.fichas_base.get(trecho.nome) or {}
    de = (float(ficha["sFreada"]) - 150.0) if ficha.get("sFreada") is not None else float(trecho.entrada_s) - 100.0
    vao = (float(trecho.saida_s) + 60.0 - de) % L
    for n in voltas:
        p = [a for a in amostras if a[2] == n and (a[1] - de) % L <= vao]
        if len(p) < 30:
            continue
        pisado = next((a for a in p if a[4] >= 0.15), None)
        passagens.append({
            "trecho": trecho.nome, "volta": n, "ia": any(a[9] for a in p),
            "sFreada": None if pisado is None else round(pisado[1], 0),
            "vFreada": None if pisado is None else round(pisado[3], 0),
            "refSFreada": ficha.get("sFreada"),
            "freioMax": round(max(a[4] for a in p), 2), "vMin": round(min(a[3] for a in p), 0),
            "derivaMax": round(max(a[6] for a in p), 0), "rodasForaMax": max(a[8] for a in p),
            "derivaP50": round(sorted(a[6] for a in p)[len(p) // 2], 1),
            "latgMax": round(max(a[7] for a in p), 1)})

SAIDA.write_text(json.dumps({"sessao": SESSAO, "quadros": quadros, "voltas": voltas, "passagens": passagens,
                             "registro": registro,
                             "mensagens": [{k: m.get(k) for k in ("voltaDoCarro", "sCarro", "titulo", "texto")}
                                           for m in radio.desde(0)["mensagens"]]},
                            ensure_ascii=False, indent=1, default=str), encoding="utf-8")
erros = [r for r in registro if r.get("tipo") in ("erro do piloto", "tracado perdido")]
print(SESSAO, quadros, "quadros;", len(voltas), "voltas;", len(erros), "erros explicados")
for r in erros:
    print("  ", r.get("tipo"), r.get("trecho"), r.get("texto"))
