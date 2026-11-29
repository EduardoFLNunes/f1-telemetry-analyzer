"""A biblioteca de estilos (pedido 53, ADR 0034).

    python -m ml.scripts.biblioteca_estilos baixar
    python -m ml.scripts.biblioteca_estilos conferir [--saida ARQUIVO.json]

`baixar` traz as voltas humanas do Assetto Corsa Gym para `data/externo/assetto_corsa_gym/`
(fora do git) e grava `_baixados.json` com o sha256 de cada arquivo. `conferir` le a
base sem calcular nenhuma medida de estilo (Parte B.4).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[2]
if str(BACKEND) not in sys.path:
    sys.path.insert(0, str(BACKEND))

from ml.modelo2 import base_externa as be  # noqa: E402


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="comando", required=True)
    sub.add_parser("baixar")
    conf = sub.add_parser("conferir")
    conf.add_argument("--saida", type=Path, default=None)
    args = parser.parse_args(argv)
    if args.comando == "baixar":
        result = be.baixar()
        be.gravar(be.raiz() / "_baixados.json", result)
        print(f"{len(result['arquivos'])} arquivos, {result['bytes'] / 1e9:.2f} GB")
    elif args.comando == "conferir":
        result = be.conferir()
        out = be.gravar(args.saida or (be.raiz() / "_conferencia.json"), result)
        print(f"{len(result['pastas'])} pastas, {len(result['voltas'])} voltas completas -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
