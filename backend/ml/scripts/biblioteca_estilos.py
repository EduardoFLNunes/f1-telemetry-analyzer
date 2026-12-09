"""A biblioteca de estilos (pedido 53, ADR 0034).

    python -m ml.scripts.biblioteca_estilos baixar
    python -m ml.scripts.biblioteca_estilos conferir [--saida ARQUIVO.json]
    python -m ml.scripts.biblioteca_estilos passagens
    python ml/scripts/_rodar_agrupamentos_53.py      (Parte D)
    python ml/scripts/_biblioteca_53.py              (Parte E)
    python ml/scripts/_figuras_53.py                 (Parte F)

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
    sub.add_parser("passagens")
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
    elif args.comando == "passagens":
        passagens()
    return 0


def passagens() -> None:
    """Parte C: as passagens dos dois lados, o nivel pelo tempo, Delta e o escore-z (data/ml/biblioteca_estilos/)."""
    import json

    import numpy as np
    import pandas as pd

    from ml.modelo2 import biblioteca as bib

    out = BACKEND.parent / "data" / "ml" / "biblioteca_estilos"
    out.mkdir(parents=True, exist_ok=True)
    base = bib.montar_base()
    nosso = bib.montar_nosso()
    base.passagens.to_parquet(out / "passagens_base.parquet")
    base.resumo_voltas.to_parquet(out / "voltas_base.parquet")
    nosso.passagens.to_parquet(out / "passagens_nosso.parquet")
    nosso.voltas.to_parquet(out / "voltas_nosso.parquet")
    (out / "curvas_base.json").write_text(json.dumps({f"{k[0]}|{k[1]}": v for k, v in base.curvas.items()}, indent=1, default=float))
    (out / "pistas_base.json").write_text(json.dumps({k: {"comprimento_m": p.length, "pontos": p.size, "passo_m": p.step}
                                                      for k, p in base.pistas.items()}, indent=1))
    (out / "fases_base.json").write_text(json.dumps({f"{k[0]}|{k[1]}": [c.to_dict() for c in v] for k, v in base.fases.items()},
                                                    indent=1, default=float))
    (out / "duplicados.json").write_text(json.dumps(bib.DUPLICADOS, indent=1))
    niveis = bib.nivel_pelo_tempo(base.resumo_voltas)
    b = base.passagens.copy()
    b["nivel"] = b["piloto"].map(niveis.set_index("piloto")["nivel"])
    p = pd.concat([b, nosso.passagens], ignore_index=True)
    p["quem"] = np.where(p["lado"] == "base", "base",
                         np.where(p["referencia"] & (p["lado"] == "nosso"), "volta do modelo",
                                  np.where(p["origem"] == "humano", "Eduardo", "IA do jogo")))
    pz, vetores = bib.normalizar(p)
    pz.to_parquet(out / "passagens_z.parquet")
    (out / "vetores.json").write_text(json.dumps(vetores, indent=1, default=float))
    (out / "referencia_nosso.json").write_text(json.dumps(nosso.referencia_info, indent=1, default=str))
    print(f"{len(pz)} passagens -> {out}")


if __name__ == "__main__":
    raise SystemExit(main())
