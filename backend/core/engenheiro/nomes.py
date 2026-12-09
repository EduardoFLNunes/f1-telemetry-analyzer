"""Os nomes oficiais das curvas (ADR 0033, decisoes de 02/12 a tarde, itens 4 a 6).

O padrao e o nome oficial da curva em tudo o que o piloto ouve e le; a numeracao continua como opcao (a chave
`nomesDasCurvas` da configuracao do engenheiro: "nomes" ou "numeros"). Os nomes vem de
`data/pistas/<pista>/nomes_das_curvas.json` (no repositorio, fora da pasta do jogo). Uma curva sem nome no arquivo,
ou uma pista sem arquivo, usa o numero: falado por extenso ("Quatro"), escrito "Curva 4".

O estado (o modo e os nomes da pista) e do processo: o engenheiro o configura ao subir e quando a chave muda, e o
radio, o engenheiro e as rotas leem dele.
"""
from __future__ import annotations

import json
import threading
from pathlib import Path
from typing import Any, Dict, Iterable, Optional

MODOS = ("nomes", "numeros")
MODO_PADRAO = "nomes"
NUMEROS = {1: "um", 2: "dois", 3: "três", 4: "quatro", 5: "cinco", 6: "seis", 7: "sete", 8: "oito", 9: "nove",
           10: "dez", 11: "onze", 12: "doze", 13: "treze", 14: "catorze", 15: "quinze", 16: "dezesseis",
           17: "dezessete", 18: "dezoito", 19: "dezenove", 20: "vinte"}

_lock = threading.Lock()
_estado: Dict[str, Any] = {"modo": MODO_PADRAO, "nomes": {}, "arquivo": None}


def caminho(raiz: Path, pista: str) -> Path:
    return Path(raiz) / "data" / "pistas" / pista / "nomes_das_curvas.json"


def ler(raizes: Iterable[Optional[Path]], pista: str) -> Dict[str, str]:
    """Os nomes da pista ({trecho: nome}), do primeiro arquivo que existir nas raizes; {} sem arquivo."""
    for raiz in raizes:
        if not raiz:
            continue
        arq = caminho(Path(raiz), pista)
        if arq.is_file():
            try:
                d = json.loads(arq.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            with _lock:
                _estado["arquivo"] = str(arq)
            return {str(c["trecho"]): str(c["nome"]) for c in d.get("curvas", [])
                    if c.get("trecho") and isinstance(c.get("nome"), str) and c["nome"].strip()}
    return {}


def configurar(modo: Optional[str] = None, nomes: Optional[Dict[str, str]] = None) -> None:
    with _lock:
        if modo is not None:
            _estado["modo"] = modo if modo in MODOS else MODO_PADRAO
        if nomes is not None:
            _estado["nomes"] = dict(nomes)


def modo() -> str:
    return _estado["modo"]


def numero(trecho: Optional[str]) -> Optional[int]:
    t = str(trecho or "")
    return int(t[1:3]) if len(t) >= 3 and t[0] == "C" and t[1:3].isdigit() else None


def _nome(trecho: Optional[str]) -> Optional[str]:
    if _estado["modo"] != "nomes":
        return None
    return _estado["nomes"].get(str(trecho or "")[:3])


def falado(trecho: Optional[str]) -> str:
    """Como o piloto ouve a curva: "Descida do Lago" (ou "Quatro", sem nome ou com a numeracao)."""
    nome = _nome(trecho)
    if nome:
        return nome
    n = numero(trecho)
    if n is None:
        return str(trecho or "")
    p = NUMEROS.get(n, str(n))
    return f"{p[0].upper()}{p[1:]}"


def escrito(trecho: Optional[str]) -> str:
    """Como o piloto le a curva: "Descida do Lago" (ou "Curva 4")."""
    nome = _nome(trecho)
    if nome:
        return nome
    n = numero(trecho)
    return f"Curva {n}" if n is not None else str(trecho or "")


def no_mapa(trecho: Optional[str]) -> str:
    """O rotulo do mapa da pista inteira: o nome (ou o numero, "4")."""
    nome = _nome(trecho)
    if nome:
        return nome
    n = numero(trecho)
    return str(n) if n is not None else str(trecho or "")


def com_artigo(trecho: Optional[str], preposicao: str = "em") -> str:
    """"na Descida do Lago", "no Pinheirinho", "na curva 4": para "Foco agora ..."."""
    nome = _nome(trecho)
    if not nome:
        n = numero(trecho)
        return f"{'na' if preposicao == 'em' else 'da'} curva {n}" if n is not None else str(trecho or "")
    masculinos = ("S do Senna", "Pinheirinho", "Bico de Pato", "Mergulho", "Café")
    masc = any(nome.startswith(m) for m in masculinos)
    if preposicao == "em":
        return f"{'no' if masc else 'na'} {nome}"
    return f"{'do' if masc else 'da'} {nome}"


def publico(trechos: Iterable[str]) -> Dict[str, Any]:
    """Para o app do jogo e o app do Windows: o modo e, por trecho, o nome escrito e o rotulo do mapa."""
    return {"modo": _estado["modo"], "arquivo": _estado["arquivo"],
            "curvas": {t: {"escrito": escrito(t), "falado": falado(t), "mapa": no_mapa(t)} for t in trechos}}
