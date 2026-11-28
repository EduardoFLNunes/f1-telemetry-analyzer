"""A voz do radio como uma chave (ADR 0033, decisoes de 26/11, itens 12 e 13).

A chave `voz` (em `data/radio/engenheiro_config.json`) vale para todo o radio: o engenheiro, o resumo e o coach.

* ``"daniel"``: a voz do Windows (OneCore Daniel, a 1,4x), pelo ``voz.ps1`` (`audio.falar`). E a reserva.
* ``"azure:<Voz>[@<taxa>]"``: a Azure AI Speech, pela API REST oficial, com o ``requests`` que o projeto ja tem.
  A chave e a regiao ficam so nas variaveis de ambiente ``AZURE_SPEECH_KEY`` e ``AZURE_SPEECH_REGION``; elas nunca
  vao para um arquivo, um log ou o registro. Ex.: ``"azure:pt-BR-AntonioNeural"``, ``"azure:pt-BR-AntonioNeural@1.2"``.
* ``"piper:<modelo>[@<taxa>]"``: o Piper, sem internet, com o modelo em ``<pasta>/piper/<modelo>.onnx`` (fora do git).
  Ex.: ``"piper:pt_BR-faber-medium"``. O padrao e ``"piper:pt_BR-cadu-medium"`` (ADR 0033, a escolha de 28/11).

O cache: a voz de cada texto (ja sem o silencio das pontas) fica em ``<pasta>/cache_de_voz/``, pelo texto e pela voz;
a vinheta e o silencio do fim sao montados em cada pedido. A reserva: se a voz escolhida falhar (sem internet, sem
chave, sem o modelo), a fala sai na Daniel e a troca vai para o registro (linha ``voz``), uma vez por minuto no
maximo; nesse minuto, as falas seguintes ja saem na Daniel, sem esperar a voz que falhou.
"""
from __future__ import annotations

import array
import hashlib
import os
import re
import tempfile
import threading
import time
import wave
from pathlib import Path
from typing import Any, Callable, Dict, Optional, Tuple
from xml.sax.saxutils import escape

from . import audio

VOZ_PADRAO = "piper:pt_BR-cadu-medium"   # ADR 0033, a escolha do Eduardo em 28/11 (a 1,0x)
VOZ_DA_RESERVA = "daniel"
ESPERA_DEPOIS_DA_FALHA_S = 60.0
TEMPO_LIMITE_DA_AZURE_S = 10.0
FORMATO_DA_AZURE = "riff-24khz-16bit-mono-pcm"
_FORMATO = re.compile(r"^(daniel|azure:[A-Za-z]{2}-[A-Za-z]{2}-[A-Za-z]+Neural|piper:[A-Za-z0-9_.\-]+)(@[0-9]+(\.[0-9]+)?)?$")

_lock = threading.Lock()
_falhou_em: Dict[str, float] = {}
_piper: Dict[str, Any] = {}


def valida(voz: Any) -> bool:
    return isinstance(voz, str) and bool(_FORMATO.match(voz))


def separar(voz: str) -> Tuple[str, str, Optional[float]]:
    """"azure:pt-BR-AntonioNeural@1.2" -> ("azure", "pt-BR-AntonioNeural", 1.2); "daniel" -> ("daniel", "", None)."""
    base, _, taxa = voz.partition("@")
    tipo, _, nome = base.partition(":")
    return tipo, nome, (float(taxa) if taxa else None)


def _chave_do_cache(texto: str, voz: str) -> str:
    return hashlib.sha1(f"{voz}\n{texto}".encode("utf-8")).hexdigest()[:16]


# ── as tres vozes (cada uma grava so a voz, sem a vinheta, em `cru`) ──────────

def _daniel(texto: str, cru: Path, taxa: Optional[float]) -> None:
    audio.falar(texto, cru, audio.VOZ_PADRAO, taxa or audio.VELOCIDADE_PADRAO, vinheta_antes=False)


def _azure(texto: str, cru: Path, nome: str, taxa: Optional[float]) -> None:
    import requests

    chave = os.environ.get("AZURE_SPEECH_KEY")
    regiao = os.environ.get("AZURE_SPEECH_REGION")
    if not chave or not regiao:
        raise audio.VozIndisponivel("sem AZURE_SPEECH_KEY ou AZURE_SPEECH_REGION no ambiente")
    lingua = "-".join(nome.split("-")[:2])
    corpo = escape(texto)
    if taxa and abs(taxa - 1.0) > 1e-6:
        corpo = f"<prosody rate='{(taxa - 1.0) * 100:+.0f}%'>{corpo}</prosody>"
    ssml = (f"<speak version='1.0' xml:lang='{lingua}'><voice xml:lang='{lingua}' name='{nome}'>{corpo}</voice>"
            "</speak>")
    try:
        r = requests.post(f"https://{regiao}.tts.speech.microsoft.com/cognitiveservices/v1",
                          data=ssml.encode("utf-8"), timeout=TEMPO_LIMITE_DA_AZURE_S,
                          headers={"Ocp-Apim-Subscription-Key": chave, "Content-Type": "application/ssml+xml",
                                   "X-Microsoft-OutputFormat": FORMATO_DA_AZURE, "User-Agent": "radio-do-engenheiro"})
    except requests.RequestException as erro:
        # so o tipo do erro: a mensagem pode trazer a URL e os cabecalhos
        raise audio.VozIndisponivel(f"a Azure não respondeu ({type(erro).__name__})") from None
    if r.status_code != 200 or not r.content:
        raise audio.VozIndisponivel(f"a Azure respondeu {r.status_code}")
    cru.write_bytes(r.content)


def _modelo_do_piper(pasta: Path, nome: str):
    from piper import PiperVoice  # o pacote piper-tts (pedido 52, so no ambiente do backend)

    caminho = pasta / "piper" / f"{nome}.onnx"
    if not caminho.is_file():
        raise audio.VozIndisponivel(f"sem o modelo do Piper {caminho.name}")
    with _lock:
        if nome not in _piper:
            _piper[nome] = PiperVoice.load(str(caminho))
        return _piper[nome]


def _piper_falar(texto: str, cru: Path, pasta: Path, nome: str, taxa: Optional[float]) -> None:
    try:
        voz = _modelo_do_piper(pasta, nome)
    except ImportError:
        raise audio.VozIndisponivel("sem o pacote piper-tts") from None
    escala = 1.0 / taxa if taxa else None          # sem taxa: a do modelo (o `inference` do .onnx.json)
    with wave.open(str(cru), "wb") as w:
        try:
            from piper import SynthesisConfig  # piper-tts 1.3 ou mais nova
            voz.synthesize_wav(texto, w, syn_config=SynthesisConfig(length_scale=escala))
        except ImportError:
            voz.synthesize(texto, w, length_scale=escala)


def _gerar_a_voz(texto: str, voz: str, pasta: Path) -> Tuple[int, array.array]:
    tipo, nome, taxa = separar(voz)
    with tempfile.TemporaryDirectory(prefix="voz_") as tmp:
        cru = Path(tmp) / "voz.wav"
        if tipo == "daniel":
            _daniel(texto, cru, taxa)
        elif tipo == "azure":
            _azure(texto, cru, nome, taxa)
        elif tipo == "piper":
            _piper_falar(texto, cru, pasta, nome, taxa)
        else:
            raise audio.VozIndisponivel(f"voz desconhecida: {voz}")
        taxa_wav, dados = audio._ler_wav(cru)
    return taxa_wav, audio._cortar_silencio(dados, taxa_wav)


def _escrever(caminho: Path, taxa: int, dados: array.array) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    tmp = caminho.with_name(caminho.name + ".tmp")
    with wave.open(str(tmp), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(taxa)
        w.writeframes(dados.tobytes())
    os.replace(tmp, caminho)


def voz_do_texto(texto: str, voz: str, pasta: Path) -> Tuple[int, array.array, bool]:
    """A voz de `texto` (do cache, ou gerada e guardada nele). Devolve (taxa, amostras, veio_do_cache)."""
    cache = Path(pasta) / "cache_de_voz" / f"{_chave_do_cache(texto, voz)}.wav"
    if cache.is_file():
        try:
            taxa, dados = audio._ler_wav(cache)
            return taxa, dados, True
        except (OSError, wave.Error, audio.VozIndisponivel):
            pass
    taxa, dados = _gerar_a_voz(texto, voz, Path(pasta))
    _escrever(cache, taxa, dados)
    return taxa, dados, False


def falar(texto: str, destino: Path, voz: str, pasta: Path, vinheta_antes: bool = True,
          registrar: Optional[Callable[[Dict[str, Any]], None]] = None,
          relogio: Callable[[], float] = time.monotonic) -> float:
    """Grava `destino` com a vinheta (se pedida), a voz `voz` e 0,15 s de silencio; devolve a duracao em segundos.
    Se a voz falhar, usa a Daniel e registra a troca."""
    voz = voz if valida(voz) else VOZ_PADRAO
    usada = voz
    motivo = None
    agora = relogio()
    if voz != VOZ_DA_RESERVA and agora - _falhou_em.get(voz, -1e9) < ESPERA_DEPOIS_DA_FALHA_S:
        usada = VOZ_DA_RESERVA
    try:
        taxa, dados, _ = voz_do_texto(texto, usada, pasta)
    except Exception as erro:
        if usada == VOZ_DA_RESERVA:
            raise
        motivo = str(erro)[:200] if isinstance(erro, audio.VozIndisponivel) else type(erro).__name__
        with _lock:
            primeira = agora - _falhou_em.get(voz, -1e9) >= ESPERA_DEPOIS_DA_FALHA_S
            _falhou_em[voz] = agora
        if registrar is not None and primeira:
            try:
                registrar({"tipo": "voz", "pedida": voz, "usada": VOZ_DA_RESERVA, "motivo": motivo})
            except Exception:
                pass
        usada = VOZ_DA_RESERVA
        taxa, dados, _ = voz_do_texto(texto, usada, pasta)
    tudo = audio.vinheta(taxa) if vinheta_antes else array.array("h")
    tudo.extend(dados)
    tudo.extend([0] * int(taxa * 0.15))
    _escrever(Path(destino), taxa, tudo)
    return len(tudo) / taxa
