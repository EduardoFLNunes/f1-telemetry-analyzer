"""Pedido 53, Parte D: roda os agrupamentos de todos os tipos de curva (em paralelo por tipo)."""
import json, sys, time
from pathlib import Path
BACKEND = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BACKEND))
import numpy as np, pandas as pd
from joblib import Parallel, delayed
from ml.modelo2 import agrupamento as ag

OUT = BACKEND.parent / "data" / "ml" / "biblioteca_estilos"

def _clean(v):
    if isinstance(v, dict): return {str(k): _clean(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)): return [_clean(x) for x in v]
    if isinstance(v, (np.floating,)): return float(v)
    if isinstance(v, (np.integer,)): return int(v)
    if isinstance(v, np.ndarray): return v.tolist()
    return v

def main(only=None):
    pz = pd.read_parquet(OUT / "passagens_z.parquet")
    vec = json.loads((OUT / "vetores.json").read_text())
    jobs = []
    for tipo, v in sorted(vec.items()):
        if only and tipo != only: continue
        df = pz[(pz.tipo == tipo) & pz.forma_grupos & pz.no_vetor].reset_index(drop=True)
        jobs.append((tipo, df, v["medidas"]))
    t0 = time.time()
    res = Parallel(n_jobs=min(5, len(jobs)), verbose=5)(delayed(ag.agrupar_tipo)(t, d, m) for t, d, m in jobs)
    name = "agrupamentos.json" if not only else f"agrupamentos_{only.replace('|','_').replace('<','lt').replace('>','gt')}.json"
    (OUT / name).write_text(json.dumps(_clean(res), indent=1, ensure_ascii=False), encoding="utf-8")
    print("fim", round(time.time() - t0, 1), "s", flush=True)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
