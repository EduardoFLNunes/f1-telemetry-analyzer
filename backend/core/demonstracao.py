"""O modo de demonstracao (ADR 0033, decisoes de 02/12; ADR 0014, emenda de 02/12).

Para as imagens do TCC, a IA do jogo dirige o carro do piloto (Ctrl+C) e o app trata essas voltas como se o piloto
estivesse dirigindo, so para o que o piloto ve: o radio, o engenheiro, o app do jogo e as telas Ao vivo e Volta.

* **Desligado por padrao.** So liga com ``AT_DEMONSTRACAO=1`` no ambiente do backend, posto pelo
  ``iniciar_demonstracao.ps1`` so no processo dele. Nenhuma configuracao guarda isso.
* **Os dados ficam separados:** a gravacao vai para ``data/demonstracao/gravacoes/`` com a marca ``demonstracao`` no
  ``metadata.json`` (a origem gravada continua a verdadeira, a IA); os registros do radio e do engenheiro, para
  ``data/demonstracao/radio/``; as capturas, para ``data/demonstracao/capturas/<sessao>/``. Os leitores das gravacoes
  pulam a sessao marcada (`sessao_marcada`), como reserva.
* **O engenheiro como um piloto novo:** as chaves da D.1 so na memoria (`CHAVES_DO_ENGENHEIRO`), sem o store, sem o
  foco da ultima sessao e com o ruido das voltas da propria sessao (`ruido_da_sessao`).
"""
from __future__ import annotations

import json
import logging
import os
import threading
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence

logger = logging.getLogger(__name__)

VARIAVEL = "AT_DEMONSTRACAO"
LIGADA = ("1", "true", "sim", "ligada", "ligado", "on")
MARCA = "demonstracao"
ROTULO = "demonstração · IA ao volante"
# ADR 0033, decisoes de 02/12, item 4: as chaves da D.1, so na memoria
CHAVES_DO_ENGENHEIRO: Dict[str, Any] = {"ligado": True, "nivel": "amador", "escopo": "inteira", "curvas": [],
                                        "treinoVoltas": 5}
MOLDE = "b"
REFERENCIA = "volta_do_modelo"
VOLTAS_PARA_O_RUIDO = 3          # item 5 (lacuna): o ruido da sessao vale a partir de 3 voltas que contam
PREFIXO_DA_VOLTA = "demonstracao#"


def ligada(ambiente: Optional[Mapping[str, str]] = None) -> bool:
    valor = (ambiente if ambiente is not None else os.environ).get(VARIAVEL, "")
    return str(valor).strip().lower() in LIGADA


def pasta(raiz: Path) -> Path:
    return Path(raiz) / "data" / "demonstracao"


def pasta_das_gravacoes(raiz: Path) -> Path:
    return pasta(raiz) / "gravacoes"


def pasta_do_radio(raiz: Path) -> Path:
    return pasta(raiz) / "radio"


def pasta_das_capturas(raiz: Path) -> Path:
    return pasta(raiz) / "capturas"


def marcada(metadata: Optional[Mapping[str, Any]]) -> bool:
    return bool(isinstance(metadata, Mapping) and metadata.get(MARCA))


def sessao_marcada(diretorio: Path) -> bool:
    """A sessao gravada tem a marca `demonstracao` no metadata.json? (os leitores das gravacoes a pulam)"""
    arquivo = Path(diretorio) / "metadata.json"
    try:
        return marcada(json.loads(arquivo.read_text(encoding="utf-8")))
    except (OSError, ValueError):
        return False


_lock = threading.Lock()


def registrar(raiz: Path, evento: str, **campos: Any) -> None:
    """A linha `demonstracao` do registro do backend: no log e em `data/demonstracao/registro.jsonl`."""
    linha = {"tipo": MARCA, "evento": evento, "em": datetime.now().isoformat(timespec="seconds"), **campos}
    logger.info("demonstracao %s %s", evento, json.dumps(campos, ensure_ascii=False))
    try:
        with _lock:
            pasta(raiz).mkdir(parents=True, exist_ok=True)
            with (pasta(raiz) / "registro.jsonl").open("a", encoding="utf-8") as saida:
                saida.write(json.dumps(linha, ensure_ascii=False) + "\n")
    except OSError as erro:
        logger.warning("Demonstracao sem o registro: %s", erro)


def ruido_da_sessao(voltas: Sequence[Mapping[str, float]], minimo: int = VOLTAS_PARA_O_RUIDO) -> Dict[str, float]:
    """Item 5 (lacuna): o desvio padrao amostral (ddof = 1) do tempo de cada trecho nas voltas da sessao que contam
    (a regra do ruido do pedido 50). Com menos de `minimo` voltas, vazio: nenhum trecho fica acima do ruido."""
    import numpy as np

    if len(voltas) < max(2, int(minimo)):
        return {}
    nomes = set().union(*[set(v) for v in voltas])
    out: Dict[str, float] = {}
    for nome in sorted(nomes):
        x = np.array([float(v[nome]) for v in voltas if v.get(nome) is not None], dtype=float)
        x = x[np.isfinite(x)]
        if len(x) >= max(2, int(minimo)):
            out[nome] = float(x.std(ddof=1))
    return out


class VoltasDaDemonstracao:
    """As voltas fechadas da sessao de demonstracao, so na memoria, para a tela Volta (item 3). Nada vai para o store."""

    def __init__(self, limite: int = 200):
        self._lock = threading.Lock()
        self._voltas: Dict[str, Dict[str, Any]] = {}
        self._limite = int(limite)

    def guardar(self, fechada: Optional[Mapping[str, Any]], tempo_s: Optional[float], geometry_id: Optional[str]) -> Optional[str]:
        """A volta que fechou na linha (`VoltaAoVivo.ultima_fechada`), com o tempo do coach. Devolve o id."""
        if not fechada or tempo_s is None or fechada.get("volta") is None:
            return None
        n = int(fechada.get("pontosDaGrade") or 0)
        comprimento = float(fechada.get("comprimentoM") or 0.0)
        if n <= 0 or comprimento <= 0:
            return None
        try:
            numero = int(float(fechada["volta"]))
        except (TypeError, ValueError):
            return None
        lap_id = f"{PREFIXO_DA_VOLTA}{numero:04d}"
        linhas = fechada.get("linhas") or {}
        with self._lock:
            self._voltas[lap_id] = {
                "disponivel": True, "lapId": lap_id, "gravacao": MARCA, "sequencia": numero, "voltaDoJogo": numero,
                "replayLapId": None, "tempoS": round(float(tempo_s), 3), "origem": "ia", "demonstracao": True,
                "geometryId": geometry_id, "pontosDaGrade": n, "comprimentoM": comprimento, "passoM": comprimento / n,
                "gridIndex": list(range(n)),
                "elapsedS": list(linhas.get("elapsed") or []), "velocidadeKmh": list(linhas.get("velocidade") or []),
                "acelerador": list(linhas.get("acelerador") or []), "freio": list(linhas.get("freio") or []),
                "lateralM": list(linhas.get("lateral") or []),
            }
            while len(self._voltas) > self._limite:
                self._voltas.pop(next(iter(self._voltas)))
        return lap_id

    def lista(self) -> List[Dict[str, Any]]:
        with self._lock:
            return [{"volta": v["lapId"], "gravacao": MARCA, "tempo_s": v["tempoS"]} for v in self._voltas.values()]

    def volta(self, lap_id: str) -> Dict[str, Any]:
        with self._lock:
            v = self._voltas.get(lap_id)
        return dict(v) if v is not None else {"disponivel": False, "motivo": f"a volta {lap_id} não está na demonstração"}
