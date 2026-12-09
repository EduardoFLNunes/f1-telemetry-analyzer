"""As capturas automaticas da demonstracao (ADR 0033, decisoes de 02/12, itens 7 a 10).

Com o modo de demonstracao ligado, o backend salva a tela inteira em PNG, na resolucao nativa:

* ``fala`` no comeco de cada fala do engenheiro (o texto do nivel, o lembrete ou a ficha) e ``fala+2s`` 2 s depois;
* ``bipe`` em cada bipe da contagem;
* ``freada-2s`` e ``freada-1s``, 2 s e 1 s antes de cada ponto de frenagem anunciado (o tempo ate o ponto e a
  distancia dividida pela velocidade do quadro);
* ``retorno`` no retorno depois da curva;
* ``orientacao`` e ``debriefing``, 2 s depois (o app do jogo le o estado a cada 1 s: a janela "Engenheiro" cheia);
* ``fundo`` a cada 20 s.

O laco do radio so poe o pedido numa fila (`no_quadro`, `no_registro`). A captura roda numa linha de execucao
propria; o tempo de cada uma e o atraso entre o pedido e a tela vao para o `indice.csv`. As capturas param em 2 GB ou
em 40 minutos desde a primeira, ou na primeira captura preta (a tela cheia exclusiva), com uma linha no registro.
"""
from __future__ import annotations

import csv
import shutil
import heapq
import itertools
import logging
import threading
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Dict, List, Mapping, Optional, Tuple

logger = logging.getLogger(__name__)

LIMITE_BYTES = 8 * 1024 ** 3          # item 8, com a emenda de 02/12 a tarde: 8 GB (antes 2 GB)
DISCO_MINIMO = 2 * 1024 ** 3          # emenda de 02/12 a tarde (lacuna): para com menos de 2 GB livres no disco
LIMITE_S = 40 * 60.0                  # item 8: 40 minutos desde a primeira captura
FUNDO_S = 20.0                        # item 7: a captura de fundo
DEPOIS_DA_FALA_S = 2.0                # item 7: 2 s depois do comeco da fala
JANELA_CHEIA_S = 2.0                  # item 7 (lacuna): a orientacao e o debriefing, com a janela cheia
ANTES_DA_FREADA_S = (2.0, 1.0)        # item 7: 2 s e 1 s antes do ponto de frenagem
TOLERANCIA_DA_FREADA_S = 0.6          # um quadro perdido nao apaga a captura
VELOCIDADE_MINIMA_KMH = 5.0
REPETIDA_S = 3.0                      # o mesmo evento da mesma curva em menos de 3 s e um so
PRETA_MEDIA, PRETA_DESVIO, PRETA_PASSO = 8.0, 4.0, 8   # item 10 (lacuna)
COMPRESSAO_DO_PNG = 1                 # item 9 (lacuna): a mais rapida
COLUNAS = ["arquivo", "evento", "volta", "curva", "hora", "atrasoS", "capturaS", "largura", "altura", "bytes",
           "media", "desvio", "preta", "detalhe", "area"]
FALAS = ("ficha", "lembrete")


TITULO_DO_JOGO = "Assetto Corsa"


def area_do_jogo(titulo: str = TITULO_DO_JOGO):
    """ADR 0033, decisoes de 02/12 a tarde, item 15: a area interna da janela do jogo, em pixels da tela
    (esquerda, topo, direita, baixo), sem a borda e o titulo. None: sem a janela, minimizada ou fora do Windows."""
    try:
        import ctypes
        from ctypes import wintypes
    except ImportError:
        return None
    try:
        user32 = ctypes.windll.user32
    except AttributeError:
        return None
    try:
        user32.SetThreadDpiAwarenessContext(ctypes.c_void_p(-4))     # por monitor (v2): pixels de verdade
    except Exception:
        pass
    hwnd = user32.FindWindowW(None, titulo)
    if not hwnd or user32.IsIconic(hwnd):
        return None
    r = wintypes.RECT()
    if not user32.GetClientRect(hwnd, ctypes.byref(r)):
        return None
    p = wintypes.POINT(0, 0)
    if not user32.ClientToScreen(hwnd, ctypes.byref(p)):
        return None
    if r.right - r.left < 100 or r.bottom - r.top < 100:
        return None
    return (p.x, p.y, p.x + r.right - r.left, p.y + r.bottom - r.top)


def capturar_a_tela():
    """So a area do jogo (a janela "Assetto Corsa"); sem a janela, a tela inteira, com o motivo no indice."""
    from PIL import ImageGrab

    area = area_do_jogo()
    if area is not None:
        img = ImageGrab.grab(bbox=area, all_screens=True)
        img.info["area"] = "janela do jogo"
        return img
    img = ImageGrab.grab(all_screens=False)
    img.info["area"] = "tela inteira: sem a janela do jogo"
    return img


def medir_o_preto(imagem) -> Tuple[float, float, bool]:
    """Item 10 (lacuna): a media e o desvio padrao dos tons de cinza (0 a 255), 1 a cada 8 pixels em cada direcao."""
    import numpy as np

    cinza = np.asarray(imagem.convert("L"), dtype=np.float32)[::PRETA_PASSO, ::PRETA_PASSO]
    media, desvio = float(cinza.mean()), float(cinza.std())
    return media, desvio, media < PRETA_MEDIA and desvio < PRETA_DESVIO


class CapturasDaDemonstracao:
    def __init__(self, pasta: Path, registrar: Callable[..., None],
                 capturar: Callable[[], Any] = capturar_a_tela, relogio: Callable[[], float] = time.monotonic,
                 hora: Callable[[], datetime] = datetime.now, limite_bytes: int = LIMITE_BYTES,
                 limite_s: float = LIMITE_S, fundo_s: float = FUNDO_S,
                 livre: Optional[Callable[[], int]] = None, disco_minimo: int = DISCO_MINIMO):
        """`pasta`: `data/demonstracao/capturas/<sessao>`; `registrar(evento, **campos)`: a linha do registro."""
        self.pasta = Path(pasta)
        self._registrar = registrar
        self._capturar = capturar
        self._relogio = relogio
        self._hora = hora
        self.limite_bytes = int(limite_bytes)
        self.limite_s = float(limite_s)
        self.fundo_s = float(fundo_s)
        self.disco_minimo = int(disco_minimo)
        self._livre = livre or self._livre_no_disco
        self._cond = threading.Condition()
        self._fila: List[Tuple[float, int, Dict[str, Any]]] = []
        self._seq = itertools.count()
        self._linha: Optional[threading.Thread] = None
        self._fim = False
        self.parada: Optional[str] = None
        self.bytes = 0
        self.primeira_em: Optional[float] = None
        self.contagem: Dict[str, int] = {}
        self.ultima: Optional[Dict[str, Any]] = None
        # o estado do laco do radio (so a linha do radio mexe nele)
        self._volta: Any = None
        self._s_anterior: Optional[float] = None
        self._feitas_na_volta: set = set()
        self._recentes: Dict[Tuple[str, Any], float] = {}
        self._fundo_ligado = False

    # ── a linha de execucao ────────────────────────────────────────────

    def iniciar(self) -> None:
        if self._linha is None:
            self._linha = threading.Thread(target=self._rodar, name="demonstracao-capturas", daemon=True)
            self._linha.start()

    def encerrar(self, motivo: str = "encerrada") -> None:
        with self._cond:
            if self.parada is None:
                self.parada = motivo
            self._fim = True
            self._fila.clear()
            self._cond.notify_all()

    def pedir(self, evento: str, volta: Any = None, curva: Optional[str] = None, atraso_s: float = 0.0,
              detalhe: Optional[str] = None) -> bool:
        """Poe o pedido na fila (nunca espera). False: as capturas ja pararam ou o pedido repete um de agora ha pouco."""
        if self.parada is not None:
            return False
        agora = self._relogio()
        chave = (evento, curva, detalhe)
        if evento != "fundo" and agora - self._recentes.get(chave, -1e9) < REPETIDA_S:
            return False
        self._recentes[chave] = agora
        pedido = {"evento": evento, "volta": volta, "curva": curva, "pedidaEm": agora + float(atraso_s),
                  "detalhe": detalhe}
        with self._cond:
            heapq.heappush(self._fila, (agora + float(atraso_s), next(self._seq), pedido))
            self._cond.notify_all()
        return True

    def _rodar(self) -> None:
        while True:
            with self._cond:
                while not self._fim and (not self._fila or self._fila[0][0] > self._relogio()):
                    espera = None if not self._fila else max(0.0, self._fila[0][0] - self._relogio())
                    self._cond.wait(timeout=espera)
                if self._fim:
                    return
                _, _, pedido = heapq.heappop(self._fila)
            try:
                self._uma(pedido)
            except Exception as erro:          # uma falha nunca derruba o backend
                logger.warning("Demonstracao: a captura falhou: %s", erro)
                self.parar("a captura falhou", erro=f"{type(erro).__name__}: {erro}"[:200])
            if pedido["evento"] == "fundo" and self.parada is None:
                with self._cond:
                    heapq.heappush(self._fila, (pedido["pedidaEm"] + self.fundo_s, next(self._seq),
                                                {**pedido, "pedidaEm": pedido["pedidaEm"] + self.fundo_s}))

    def parar(self, motivo: str, **campos: Any) -> None:
        with self._cond:
            if self.parada is not None:
                return
            self.parada = motivo
            self._fila.clear()
        self._registrar("capturas paradas", motivo=motivo, capturas=sum(self.contagem.values()), bytes=self.bytes,
                        porEvento=dict(self.contagem), **campos)

    def _livre_no_disco(self) -> int:
        alvo = self.pasta
        while not alvo.exists() and alvo.parent != alvo:
            alvo = alvo.parent
        return int(shutil.disk_usage(alvo).free)

    def _uma(self, pedido: Dict[str, Any]) -> None:
        if self.parada is not None:
            return
        inicio = self._relogio()
        if self.primeira_em is None:
            self.primeira_em = inicio
        elif inicio - self.primeira_em >= self.limite_s:
            self.parar("40 minutos de capturas", limiteS=self.limite_s)
            return
        livre = self._livre()
        if livre < self.disco_minimo:
            self.parar("pouco espaço no disco", livreBytes=livre, minimoBytes=self.disco_minimo)
            return
        hora = self._hora()
        imagem = self._capturar()
        media, desvio, preta = medir_o_preto(imagem)
        self.pasta.mkdir(parents=True, exist_ok=True)
        volta = pedido.get("volta")
        try:
            v = f"v{int(float(volta)):02d}"
        except (TypeError, ValueError):
            v = "v--"
        nome = f"{hora:%H%M%S}-{hora.microsecond // 1000:03d}_{pedido['evento']}_{v}_{pedido.get('curva') or 'pista'}"
        if pedido.get("detalhe"):
            nome += f"_{pedido['detalhe']}"
        arquivo = self.pasta / f"{nome}.png"
        n = 2
        while arquivo.exists():
            arquivo = self.pasta / f"{nome}_{n}.png"
            n += 1
        imagem.save(arquivo, format="PNG", compress_level=COMPRESSAO_DO_PNG)
        tamanho = arquivo.stat().st_size
        fim = self._relogio()
        self.bytes += tamanho
        evento = pedido["evento"]
        self.contagem[evento] = self.contagem.get(evento, 0) + 1
        linha = {"arquivo": arquivo.name, "evento": evento, "volta": volta, "curva": pedido.get("curva") or "",
                 "hora": hora.isoformat(timespec="milliseconds"), "atrasoS": round(inicio - pedido["pedidaEm"], 3),
                 "capturaS": round(fim - inicio, 3), "largura": imagem.size[0], "altura": imagem.size[1],
                 "bytes": tamanho, "media": round(media, 2), "desvio": round(desvio, 2), "preta": preta,
                 "detalhe": pedido.get("detalhe") or "", "area": getattr(imagem, "info", {}).get("area", "")}
        self.ultima = linha
        indice = self.pasta / "indice.csv"
        novo = not indice.exists()
        with indice.open("a", encoding="utf-8", newline="") as saida:
            w = csv.DictWriter(saida, fieldnames=COLUNAS)
            if novo:
                w.writeheader()
            w.writerow(linha)
        if preta:
            self.parar("captura preta (tela cheia exclusiva?)", arquivo=arquivo.name, media=round(media, 2),
                       desvio=round(desvio, 2))
        elif self.bytes >= self.limite_bytes:
            self.parar(f"{self.limite_bytes / 1024 ** 3:g} GB de capturas", limiteBytes=self.limite_bytes)

    # ── o que vem do radio (so poe na fila) ─────────────────────────────

    def no_registro(self, linha: Mapping[str, Any]) -> None:
        """Uma linha do registro do engenheiro: as falas, o retorno, a orientacao e o debriefing."""
        tipo = linha.get("tipo")
        trecho = linha.get("trecho")
        volta = linha.get("volta", self._volta)
        if tipo in FALAS:
            if linha.get("voz") is False:
                return                       # calada: nao tocou no jogo
            if self.pedir("fala", self._volta, trecho, detalhe=tipo):
                self.pedir("fala+2s", self._volta, trecho, DEPOIS_DA_FALA_S, detalhe=tipo)
        elif tipo == "retorno" and "fala" in linha and linha.get("voz") is not False:
            # emenda de 02/12 a tarde: so quando o retorno toca (a linha com a fala), e nao quando e agendado
            self.pedir("retorno", volta if volta is not None else self._volta, trecho)
        elif tipo == "orientacao" or (tipo == "bloco" and linha.get("evento") == "fim"):
            self.pedir("orientacao", volta if volta is not None else self._volta, None, JANELA_CHEIA_S)
        elif tipo == "debriefing":
            self.pedir("debriefing", self._volta, None, JANELA_CHEIA_S)

    def no_quadro(self, s: float, velocidade_kmh: Optional[float], volta: Any,
                  planos: Mapping[str, Mapping[str, Any]], comprimento: float) -> None:
        """A cada quadro: os bipes que o carro passou e os 2 s e 1 s antes de cada freada anunciada."""
        if self.parada is not None:
            return
        if not self._fundo_ligado:
            self._fundo_ligado = True
            self.pedir("fundo", volta, None)
        if volta != self._volta:
            self._volta, self._feitas_na_volta = volta, set()
        anterior, self._s_anterior = self._s_anterior, float(s)
        L = float(comprimento)
        if anterior is None or L <= 0:
            return
        andou = (float(s) - anterior) % L
        if andou <= 0 or andou > L / 2:
            return
        v = None if velocidade_kmh is None else float(velocidade_kmh) / 3.6
        for nome, plano in (planos or {}).items():
            for i, b in enumerate(plano.get("sBipes") or []):
                if (float(b) - anterior) % L <= andou:
                    self.pedir("bipe", volta, nome, detalhe=str(i + 1))
            sf = plano.get("sFreada")
            if sf is None or v is None or velocidade_kmh < VELOCIDADE_MINIMA_KMH:
                continue
            distancia = (float(sf) - float(s)) % L
            if distancia > L / 2:
                continue
            t = distancia / v
            for alvo in ANTES_DA_FREADA_S:
                chave = (nome, alvo)
                if chave not in self._feitas_na_volta and alvo - TOLERANCIA_DA_FREADA_S < t <= alvo:
                    self._feitas_na_volta.add(chave)
                    self.pedir(f"freada-{alvo:g}s", volta, nome)

    def estado(self) -> Dict[str, Any]:
        return {"pasta": str(self.pasta), "parada": self.parada, "bytes": self.bytes,
                "capturas": sum(self.contagem.values()), "porEvento": dict(self.contagem),
                "minutos": None if self.primeira_em is None else round((self._relogio() - self.primeira_em) / 60, 1),
                "ultima": self.ultima}
