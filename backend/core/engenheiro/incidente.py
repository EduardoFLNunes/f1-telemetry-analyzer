"""O erro do piloto (pedido 58; ADR 0033, emenda de 10/12): a rodada, a saida de pista e a causa.

Funcoes puras e um rastreador pequeno, testados com dados sinteticos. Vale para qualquer pista.

* `amostra_do_quadro`: o que interessa de um quadro ao vivo;
* `Rastreador`: guarda os ultimos segundos e devolve um evento quando o carro roda ou sai da pista;
* `causa`: o codigo da causa e as frases (o fato e o conselho), lidas no instante em que o carro comeca a escapar,
  contra a ultima passagem limpa do piloto na curva (sem ela, a referencia).
"""
from __future__ import annotations

import math
from collections import deque
from typing import Any, Deque, Dict, List, Optional

from . import regras as R

# ADR 0033, emenda de 10/12, item 2
DERIVA_DE_RODADA_GRAUS = 45.0
DERIVA_NORMAL_GRAUS = 8.0
VELOCIDADE_MINIMA_KMH = 20.0
RODAS_FORA = 3
TEMPO_FORA_S = 0.3
ESPERA_DO_EVENTO_S = 2.0       # junta a rodada e a saida do mesmo erro
RECUPERADO_S = 1.0
RECUPERADO_KMH = 40.0
# a causa
FREIO_FORTE = 0.60
ACELERADOR_FORTE = 0.50
ACELERADOR_SOLTO = 0.20
CURVANDO_G = 1.0
MAIS_RAPIDO_KMH = 8.0
MAIS_TARDE_M = 10.0
GUARDADOS_S = 30.0
SALTO_M = 100.0                # o carro movido (os boxes): o passado nao vale mais


def _n(x: Any) -> Optional[float]:
    if x is None or isinstance(x, bool):
        return None
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def _d(a: float, b: float, L: float) -> float:
    """a - b na volta, de -L/2 a L/2."""
    return (float(a) - float(b) + L / 2) % L - L / 2


def amostra_do_quadro(quadro: Dict[str, Any], s: float, t: float) -> Dict[str, Any]:
    """O quadro ao vivo (`PROCESSED_FRAME`) em poucos campos. `deriva`: o angulo entre o nariz e o movimento, em
    graus (None sem a velocidade no referencial do carro)."""
    fisica = quadro.get("carPhysics") or {}
    movimento = fisica.get("motion") or {}
    ambiente = fisica.get("environment") or {}
    local = movimento.get("localVelocity") or {}
    vx, vz = _n(local.get("x")), _n(local.get("z"))
    v = _n(quadro.get("speedKmh") if "speedKmh" in quadro else quadro.get("speed_kmh"))
    accg = movimento.get("accG") or {}
    lateral_g = _n(accg.get("lateral"))
    if lateral_g is None:
        lateral_g = _n((quadro.get("accel_g") or {}).get("x"))
    rodas = _n(ambiente.get("tyresOut"))
    return {
        "t": float(t), "s": float(s), "v": v or 0.0,
        "freio": _n(quadro.get("brake")) or 0.0,
        "acelerador": _n(quadro.get("throttle") if "throttle" in quadro else quadro.get("gas")) or 0.0,
        "latg": abs(lateral_g or 0.0),
        "deriva": None if vx is None or vz is None or (vx == 0 and vz == 0) else math.degrees(math.atan2(abs(vx), vz)),
        "rodasFora": int(rodas) if rodas is not None else (RODAS_FORA if ambiente.get("offTrack") else 0),
    }


class Rastreador:
    """Os ultimos `GUARDADOS_S` segundos e o estado do erro. `quadro` devolve o evento uma vez so por erro."""

    def __init__(self, comprimento: float):
        self.L = float(comprimento)
        self.passado: Deque[Dict[str, Any]] = deque()
        self._candidato: Optional[Dict[str, Any]] = None
        self._em_erro = False
        self._bom_desde: Optional[float] = None
        self._fora_desde: Optional[float] = None

    def zerar(self) -> None:
        self.passado.clear()
        self._candidato, self._em_erro, self._bom_desde, self._fora_desde = None, False, None, None

    @property
    def pendente(self) -> bool:
        return self._candidato is not None

    def quadro(self, a: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        if self.passado:
            ultimo = self.passado[-1]
            if a["t"] < ultimo["t"] or abs(_d(a["s"], ultimo["s"], self.L)) > SALTO_M:
                self.zerar()
        self.passado.append(a)
        while self.passado and a["t"] - self.passado[0]["t"] > GUARDADOS_S:
            self.passado.popleft()

        rodando = a["deriva"] is not None and a["v"] >= VELOCIDADE_MINIMA_KMH and a["deriva"] >= DERIVA_DE_RODADA_GRAUS
        if a["rodasFora"] >= RODAS_FORA and a["v"] >= VELOCIDADE_MINIMA_KMH:
            self._fora_desde = a["t"] if self._fora_desde is None else self._fora_desde
        else:
            self._fora_desde = None
        fora = self._fora_desde is not None and a["t"] - self._fora_desde >= TEMPO_FORA_S

        if self._em_erro:
            bom = (not rodando) and a["rodasFora"] < RODAS_FORA and a["v"] >= RECUPERADO_KMH
            self._bom_desde = (self._bom_desde if self._bom_desde is not None else a["t"]) if bom else None
            if self._candidato is None and self._bom_desde is not None and a["t"] - self._bom_desde >= RECUPERADO_S:
                self._em_erro = False
        elif rodando or fora:
            self._em_erro, self._bom_desde = True, None
            self._candidato = {"tipo": "rodada" if rodando else "saída", "disparo": a["t"],
                               "inicio": self._inicio("rodada" if rodando else "saída")}

        c = self._candidato
        if c is None:
            return None
        # a rodada logo depois da saida (ou a saida logo depois da rodada) e o mesmo erro: vale a que veio primeiro,
        # menos quando a rodada vem em ate 1 s (as rodas saem porque o carro rodou)
        if rodando and c["tipo"] == "saída" and a["t"] - c["disparo"] <= 1.0:
            c.update(tipo="rodada", inicio=self._inicio("rodada"))
        if a["t"] - c["disparo"] < ESPERA_DO_EVENTO_S:
            return None
        self._candidato = None
        return {"tipo": c["tipo"], "t": c["disparo"], **c["inicio"]}

    def _inicio(self, tipo: str) -> Dict[str, Any]:
        """O instante em que o carro comecou a escapar."""
        itens = list(self.passado)
        i = len(itens) - 1
        if tipo == "rodada":
            while i > 0 and not (itens[i]["deriva"] is not None and itens[i]["deriva"] < DERIVA_NORMAL_GRAUS):
                i -= 1
        else:
            while i > 0 and itens[i - 1]["rodasFora"] >= RODAS_FORA:
                i -= 1
        a = itens[i]
        antes = [x["acelerador"] for x in itens[: i + 1] if a["t"] - x["t"] <= 1.0]
        return {"s": a["s"], "v": a["v"], "freio": a["freio"], "acelerador": a["acelerador"], "latg": a["latg"],
                "aceleradorAntes": max(antes or [a["acelerador"]]), "tInicio": a["t"]}

    def frenagem(self, de: float, ate: float, antes_de_t: Optional[float] = None) -> Optional[Dict[str, float]]:
        """A ultima passagem de `de` a `ate` que o rastreador guarda: o ponto em que o freio passou de 0,15 e a
        velocidade nele. None: sem frenagem (ou sem a passagem)."""
        for a in self._passagem(de, ate, antes_de_t):
            if a["freio"] >= R.FREIO_DA_FREADA:
                return {"sFreada": a["s"], "vFreadaKmh": a["v"]}
        return None

    def passou_mal(self, de: float, ate: float) -> bool:
        """A ultima passagem de `de` a `ate` teve o carro de lado, fora da pista ou quase parado: ela nao serve de
        passagem limpa, mesmo que o erro tenha sido contado em outra curva."""
        return any(a["v"] < RECUPERADO_KMH or a["rodasFora"] >= RODAS_FORA
                   or (a["deriva"] is not None and a["deriva"] >= DERIVA_DE_RODADA_GRAUS)
                   for a in self._passagem(de, ate))

    def _passagem(self, de: float, ate: float, antes_de_t: Optional[float] = None) -> List[Dict[str, Any]]:
        """As amostras da ultima passagem de `de` a `ate`, na ordem do tempo."""
        vao = (float(ate) - float(de)) % self.L
        dentro: List[Dict[str, Any]] = []
        for a in reversed(self.passado):
            if antes_de_t is not None and a["t"] > antes_de_t:
                continue
            if (a["s"] - float(de)) % self.L <= vao:
                dentro.append(a)
            elif dentro:
                break
        return dentro[::-1]


def causa(evento: Dict[str, Any], apice_s: float, L: float, agora: Optional[Dict[str, float]] = None,
          limpa: Optional[Dict[str, float]] = None, limpa_e_dele: bool = True) -> Dict[str, Any]:
    """O codigo, o fato e o conselho. `agora`: a frenagem desta passagem; `limpa`: a da passagem limpa de comparacao
    (a do piloto; `limpa_e_dele` False quando e a da referencia)."""
    de_quem = "da sua volta limpa" if limpa_e_dele else "da referência"
    do_que = "na sua volta limpa" if limpa_e_dele else "na referência"
    detalhe = None
    mais_rapido = mais_tarde = None
    if agora and limpa:
        mais_tarde = _d(agora["sFreada"], limpa["sFreada"], L)
        mais_rapido = float(agora["vFreadaKmh"]) - float(limpa["vFreadaKmh"])
        if mais_tarde >= MAIS_TARDE_M:
            detalhe = f"freou {int(5 * round(mais_tarde / 5))} metros depois {de_quem}"
        elif mais_rapido >= MAIS_RAPIDO_KMH:
            detalhe = f"chegou {int(round(mais_rapido))} quilômetros por hora mais rápido que {do_que}"
    antes_do_apice = _d(evento["s"], apice_s, L) < 0
    freio, acel, latg = evento["freio"], evento["acelerador"], evento["latg"]

    sem_pressa = (mais_rapido is not None and mais_rapido < MAIS_RAPIDO_KMH and mais_tarde < MAIS_TARDE_M)
    if evento["tipo"] == "saída" and antes_do_apice and sem_pressa:
        codigo, fato = "saiu na entrada", "saiu antes do ápice, e não foi por chegar mais rápido nem frear mais tarde"
        conselho = "confira o ponto em que você vira"
    elif evento["tipo"] == "saída" and antes_do_apice:
        codigo, fato, conselho = "chegou rápido", "chegou rápido demais para virar", "freie mais cedo"
    elif freio >= R.FREIO_DA_FREADA and latg >= CURVANDO_G:
        forte = "forte " if freio >= FREIO_FORTE else ""
        codigo, fato = "freio virando", f"ainda estava freando {forte}com o carro virando"
        conselho = "solte o freio aos poucos antes de virar mais"
    elif freio >= R.FREIO_DA_FREADA:
        codigo, fato = "freio na reta", "a traseira escapou na freada"
        conselho = "alivie o freio conforme o carro perde velocidade"
    elif acel >= ACELERADOR_FORTE:
        codigo, fato = "acelerador", "pisou no acelerador antes de desvirar o volante"
        conselho = "acelere aos poucos, desvirando o volante"
    elif acel < ACELERADOR_SOLTO and evento.get("aceleradorAntes", 0.0) >= ACELERADOR_FORTE and latg >= CURVANDO_G:
        codigo, fato = "tirou o pé", "tirou o pé de uma vez no meio da curva"
        conselho = "solte o acelerador devagar"
    else:
        codigo, fato = "entrada rápida", "o carro escapou no meio da curva"
        conselho = "entre mais devagar"
    if evento["tipo"] == "saída" and not antes_do_apice and codigo not in ("acelerador",):
        codigo, fato, conselho = "abriu na saída", "abriu demais na saída", "entre mais devagar e vire antes de acelerar"
    return {"codigo": codigo, "fato": fato, "detalhe": detalhe, "conselho": conselho,
            "maisTardeM": None if mais_tarde is None else round(mais_tarde, 1),
            "maisRapidoKmh": None if mais_rapido is None else round(mais_rapido, 1)}


def fala_do_erro(nome: str, tipo: str, c: Dict[str, Any], vez: int, tecnica: Optional[str] = None,
                 mudanca: Optional[str] = None) -> str:
    """A frase curta. Na segunda vez em diante, a orientacao muda (`mudanca`: a acao com a cautela)."""
    oque = "rodou" if tipo == "rodada" else "saiu da pista"
    partes = [f"{nome}: você {oque}" + (f" de novo, {vez} vezes" if vez > 1 else "") + f": {c['fato']}."]
    if c.get("detalhe"):
        partes.append(f"{c['detalhe'][0].upper()}{c['detalhe'][1:]}.")
    if mudanca:
        if c["codigo"] in ("acelerador", "tirou o pé"):    # a freada mais segura nao corrige o pe direito
            partes.append(f"{c['conselho'][0].upper()}{c['conselho'][1:]}.")
        partes.append(f"Mude: {mudanca}, até passar limpo.")
    else:
        partes.append(f"{c['conselho'][0].upper()}{c['conselho'][1:]}.")
        if tecnica:
            partes.append(f"A curva pede: {tecnica}.")
    return " ".join(partes)
