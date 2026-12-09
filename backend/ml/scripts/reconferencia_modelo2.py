"""Pedido 53, Parte I: a reconferencia dos numeros do Modelo 2 da monografia no store atual (ADR 0023, emenda de 02/12).

    python -m ml.scripts.reconferencia_modelo2 rodar      (a rodada do pedido 38 refeita, com o codigo de hoje)
    python -m ml.scripts.reconferencia_modelo2 comparar   (as saidas novas contra as da origem, arquivo por arquivo)

**A mesma conta:** a rodada 1 do pedido 38 (25/10, `python -m ml.scripts.modelo2 todos`), com:

* o codigo de hoje do Modelo 2 (`ml.scripts.modelo2.run`), sem mudanca;
* as mesmas 144 voltas (a lista em `canais_e_conferencias.json` do pedido 38);
* o store v2 atual, so lido, pela pasta principal;
* os caches que a origem guardou (`derivados.parquet` e `fora_do_store.*`), copiados para a pasta de saida;
* a saida em `data/ml/reconferencia_modelo2/` desta pasta. Nada e gravado na pasta principal.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[2]
if str(BACKEND) not in sys.path:
    sys.path.insert(0, str(BACKEND))

PRINCIPAL = Path(r"C:\Users\Dokas\Desktop\f1-telemetry-analyzer")
ORIGEM = PRINCIPAL / "data" / "ml" / "modelo2"
SAIDA = BACKEND.parent / "data" / "ml" / "reconferencia_modelo2" / "rodada1_store_atual"
LISTA = BACKEND.parent / "docs" / "handoff" / "2026-10-24_38_modelo2-erro-tecnica-e-estilo_canais_e_conferencias.json"
RESULTADOS_38 = BACKEND.parent / "docs" / "handoff" / "2026-10-24_38_modelo2-erro-tecnica-e-estilo_resultados.json"
CACHES = ("derivados.parquet", "fora_do_store.parquet", "fora_do_store.json")
SAIDAS = ("fases.json", "canais_e_conferencias.json", "erros_por_sessao.json", "tecnicas.json", "estilo.json",
          "modelo_leve.json", "rotulagem_gabarito.json")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda: f.read(1 << 22), b""):
            h.update(block)
    return h.hexdigest()


def rodar() -> None:
    from ml import config

    # as leituras pela pasta principal (store, gravacoes, geometria, modelo do coach), so leitura
    config.repo_root = lambda: PRINCIPAL
    from ml.modelo2 import dados
    import ml.scripts.modelo2 as m2

    SAIDA.mkdir(parents=True, exist_ok=True)
    for name in CACHES:
        shutil.copy2(ORIGEM / name, SAIDA / name)
    dados.raiz = lambda: SAIDA
    m2.raiz = lambda: SAIDA
    dados.AI_LEVELS_FILE = SAIDA / "sem_niveis.csv"           # a origem nao tinha o arquivo dos niveis da IA
    lista = json.loads(LISTA.read_text(encoding="utf-8"))["voltas"]
    # as voltas de fora do store da origem vem do cache dela (como em 25/10), mesmo as que hoje estao no store
    ids = {v["lap_id"] for v in lista if not v["fora_do_store"]}
    original = dados.store_selection

    # a ordem das voltas da origem (a ordem das passagens de 25/10): o bootstrap do modelo leve e o sorteio do
    # kit usam a semente sobre a ordem das linhas, e o store de hoje traz as voltas em outra ordem
    import pandas as pd
    ordem = list(dict.fromkeys(pd.read_parquet(ORIGEM / "passagens.parquet", columns=["lap_id"])["lap_id"]))
    posicao = {lap: i for i, lap in enumerate(ordem)}

    def so_as_da_origem(laps):
        sel = original(laps)
        sel = sel[sel["lap_id"].isin(ids)].copy()
        sel["_ordem"] = sel["lap_id"].map(posicao)
        return sel.sort_values("_ordem").drop(columns="_ordem")

    dados.store_selection = so_as_da_origem
    m2.BACKEND = PRINCIPAL / "backend"                         # model_path(BACKEND.parent, ...) -> o modelo do coach da principal
    result = m2.run(None)
    res = result.get("resultados", {})
    print(json.dumps({"voltas": res.get("voltas"), "tempos": res.get("tempos")}, ensure_ascii=False, default=str)[:600])
    # as voltas da origem que faltaram (nao existem mais, ou mudaram de origem ou de validade)
    canais = json.loads((SAIDA / "canais_e_conferencias.json").read_text(encoding="utf-8"))
    agora = {v["lap_id"]: v for v in canais["voltas"]}
    antes = {v["lap_id"]: v for v in json.loads(LISTA.read_text(encoding="utf-8"))["voltas"]}
    faltam = sorted(set(antes) - set(agora))
    mudaram = sorted(k for k in set(antes) & set(agora) if antes[k]["origem"] != agora[k]["origem"])
    (SAIDA / "_voltas.json").write_text(json.dumps({"origem": len(antes), "agora": len(agora), "faltam": faltam,
                                                    "mudaram_de_origem": mudaram}, indent=1), encoding="utf-8")


def _cmp(a, b, path="", tol=1e-9, out=None, limit=200):
    out = [] if out is None else out
    if len(out) >= limit:
        return out
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b), key=str):
            if k in ("commit", "ambiente", "tempos", "lidos", "escritos", "gerado_em") and not path:
                continue
            if k not in a or k not in b:
                out.append({"caminho": f"{path}/{k}", "antes": a.get(k, "<ausente>") if isinstance(a, dict) else None,
                            "agora": b.get(k, "<ausente>") if isinstance(b, dict) else None})
            else:
                _cmp(a[k], b[k], f"{path}/{k}", tol, out, limit)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            out.append({"caminho": path, "antes": f"lista de {len(a)}", "agora": f"lista de {len(b)}"})
        for i, (x, y) in enumerate(zip(a, b)):
            _cmp(x, y, f"{path}[{i}]", tol, out, limit)
    elif isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool) and not isinstance(b, bool):
        if abs(float(a) - float(b)) > tol:
            out.append({"caminho": path, "antes": a, "agora": b})
    elif a != b:
        out.append({"caminho": path, "antes": a, "agora": b})
    return out


def comparar() -> dict:
    import pandas as pd

    origem = json.loads(RESULTADOS_38.read_text(encoding="utf-8"))
    sha_origem = {Path(e["arquivo"]).name: e["sha256"] for e in origem["escritos"]}
    rel = {"store_da_origem": origem.get("store_v2"), "commit_da_origem": origem.get("commit"), "arquivos": {}}
    for name in SAIDAS:
        a_path, b_path = ORIGEM / name, SAIDA / name
        entry = {"sha256_origem_registrado": sha_origem.get(name), "sha256_origem_hoje": sha256(a_path)}
        entry["origem_intacta"] = entry["sha256_origem_registrado"] in (None, entry["sha256_origem_hoje"])
        diffs = _cmp(json.loads(a_path.read_text(encoding="utf-8")), json.loads(b_path.read_text(encoding="utf-8")))
        entry["diferencas"] = len(diffs)
        entry["exemplos"] = diffs[:20]
        rel["arquivos"][name] = entry
    a = pd.read_parquet(ORIGEM / "passagens.parquet")
    b = pd.read_parquet(SAIDA / "passagens.parquet")
    m = a.merge(b, on=["lap_id", "curva"], suffixes=("_a", "_b"))
    cols = [c[:-2] for c in m.columns if c.endswith("_a") and c[:-2] + "_b" in m.columns]
    diff_cols = {}
    for c in cols:
        x, y = m[c + "_a"], m[c + "_b"]
        try:
            xa, yb = pd.to_numeric(x, errors="coerce"), pd.to_numeric(y, errors="coerce")
            bad = ~(((xa - yb).abs() <= 1e-9) | (xa.isna() & yb.isna()))
            if x.dtype == object and xa.isna().all():
                bad = ~((x.astype(str) == y.astype(str)))
        except Exception:
            bad = ~((x.astype(str) == y.astype(str)))
        if int(bad.sum()):
            diff_cols[c] = int(bad.sum())
    rel["passagens"] = {"origem": int(len(a)), "agora": int(len(b)), "pares": int(len(m)), "colunas_diferentes": diff_cols}
    rel["voltas"] = json.loads((SAIDA / "_voltas.json").read_text(encoding="utf-8"))
    (SAIDA.parent / "comparacao.json").write_text(json.dumps(rel, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
    return rel


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("comando", choices=("rodar", "comparar"))
    args = p.parse_args(argv)
    if args.comando == "rodar":
        rodar()
    else:
        rel = comparar()
        print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk != "exemplos"} for k, v in rel["arquivos"].items()},
                         indent=1, ensure_ascii=False))
        print(json.dumps(rel["passagens"], ensure_ascii=False), json.dumps(rel["voltas"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
