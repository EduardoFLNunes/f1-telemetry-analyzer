"""A base Assetto Corsa Gym (pedido 53, ADR 0034): o download, a leitura e a conferencia.

* **Origem:** `dasgringuen/assettoCorsaGym` no Hugging Face (CC BY 4.0), na revisao
  fixada em `REVISAO`. So as voltas humanas: os `.pkl`, os `.ld` e `.ldx` (MoTeC)
  e os `.csv` das pastas `laps` que nao sao de politica (SAC, ACAI, ensemble, MPC).
* **Os `.pkl` sao pickles do Python.** Abrir um pickle pode executar codigo, entao
  eles so sao lidos pelo `ler_pkl`, que aceita apenas as classes do numpy que o
  arquivo usa e recusa qualquer outra.
* **Os `.ld` (MoTeC, gravados pelo ACTI)** sao lidos pelo `canais_ld`, um leitor do
  cabecalho e dos canais escrito aqui, sem pacote externo. Sao eles que trazem o
  acelerador e o freio (`Throttle Pos` e `Brake Pos`, em %), que os `.pkl` nao tem.

Nada aqui escreve fora de `data/externo/assetto_corsa_gym/`.
"""

from __future__ import annotations

import hashlib
import json
import pickle
import re
import struct
import time
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

import numpy as np

from .. import config

REPO = "dasgringuen/assettoCorsaGym"
REVISAO = "ad1df12c49cce10f159ba31967744750bb9edd8b"
LICENCA = "CC BY 4.0"
POLITICA = re.compile(r"SAC|ACAI|ensemble|MPC")
# `indi` duplica a pasta `indianapolis_sp/20240619_AyR` e nao esta na Tabela 1 do artigo.
PASTAS_FORA = ("indi",)


def raiz() -> Path:
    return config.repo_root() / "data" / "externo" / "assetto_corsa_gym"


def codigo_do_piloto(pasta: str) -> str:
    """`20240410_A_12_123` -> `A_12_123`; `20240215_154341_HC` -> `HC`."""
    return re.sub(r"^\d{8}_(\d{6}_)?", "", pasta)


def humano(caminho: str) -> bool:
    """Um arquivo de voltas humanas: `data_sets/<pista>/<carro>/<pasta>/laps/...`, fora das politicas."""
    parts = caminho.split("/")
    if len(parts) < 6 or parts[0] != "data_sets" or parts[4] != "laps":
        return False
    return parts[1] not in PASTAS_FORA and not POLITICA.search(parts[3])


# ------------------------------------------------------------ download ---

def listar(revisao: str = REVISAO) -> List[Tuple[str, int]]:
    from huggingface_hub import HfApi

    info = HfApi().dataset_info(REPO, revision=revisao, files_metadata=True)
    return [(s.rfilename, int(s.size or 0)) for s in info.siblings]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 22), b""):
            digest.update(block)
    return digest.hexdigest()


def baixar(extensoes: Sequence[str] = (".pkl", ".csv", ".ld", ".ldx"), destino: Optional[Path] = None,
           limite_bytes: int = 10 * 10**9, progress=print) -> Dict[str, object]:
    """Baixa os arquivos humanos pelos enderecos diretos do Hugging Face. Para acima do limite."""
    from huggingface_hub import hf_hub_download

    destino = Path(destino or raiz())
    alvo = [(p, s) for p, s in listar() if humano(p) and p.endswith(tuple(extensoes))]
    total = sum(s for _, s in alvo)
    if total > limite_bytes:
        raise SystemExit(f"PARADO: {total / 1e9:.2f} GB passa do limite de {limite_bytes / 1e9:.0f} GB")
    out = []
    for i, (p, s) in enumerate(alvo, start=1):
        local = destino / p
        if not (local.exists() and local.stat().st_size == s):
            hf_hub_download(REPO, p, repo_type="dataset", revision=REVISAO, local_dir=str(destino))
        out.append({"arquivo": p, "bytes": local.stat().st_size, "bytes_hf": s, "sha256": sha256(local)})
        if i % 50 == 0:
            progress(f"  {i}/{len(alvo)}")
    return {"repo": REPO, "revisao": REVISAO, "licenca": LICENCA, "baixado_em": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "bytes": total, "arquivos": out}


# ------------------------------------------------------------ leitura ---

PERMITIDAS = {
    ("numpy.core.multiarray", "_reconstruct"), ("numpy.core.multiarray", "scalar"),
    ("numpy._core.multiarray", "_reconstruct"), ("numpy._core.multiarray", "scalar"),
    ("numpy", "ndarray"), ("numpy", "dtype"),
}


class _Restrito(pickle.Unpickler):
    def find_class(self, module, name):  # noqa: D401 - a interface do pickle
        if (module, name) in PERMITIDAS:
            return super().find_class(module, name)
        raise pickle.UnpicklingError(f"classe nao permitida no pickle: {module}.{name}")


def ler_pkl(path: Path):
    """Le um `.pkl` da base aceitando so as classes do numpy de `PERMITIDAS`."""
    with Path(path).open("rb") as handle:
        return _Restrito(handle).load()


_CABECALHO = "<I4xII20xI24xHHHI8sHHI4x16s16x16s16x64s64s64x64s64x1024xI66x64s126x"
_CANAL = "<IIIIHHHHhhhh32s8s12s40x"


def _texto(raw: bytes) -> str:
    return raw.decode("latin-1").rstrip("\0").strip()


def canais_ld(path: Path) -> Dict[str, Dict[str, object]]:
    """Os canais de um `.ld` do MoTeC: nome -> {unidade, freq, valores}."""
    raw = Path(path).read_bytes()
    head = struct.unpack_from(_CABECALHO, raw, 0)
    pointer = head[1]
    out: Dict[str, Dict[str, object]] = {}
    seen = set()
    while pointer and pointer not in seen:
        seen.add(pointer)
        (_prev, nxt, data_ptr, n, _counter, dtype_a, dtype_b, freq, shift, mul, scale, dec,
         name, _short, unit) = struct.unpack_from(_CANAL, raw, pointer)
        if dtype_a == 0x07:
            dtype = {2: np.float16, 4: np.float32}.get(dtype_b)
        elif dtype_a in (0x00, 0x03, 0x05):
            dtype = {2: np.int16, 4: np.int32}.get(dtype_b)
        else:
            dtype = None
        values = None
        if dtype is not None:
            v = np.frombuffer(raw, dtype=dtype, count=n, offset=data_ptr).astype(float)
            values = (v / scale * (10.0 ** -dec) + shift) * mul if scale else v
        out[_texto(name)] = {"unidade": _texto(unit), "freq": int(freq), "n": int(n), "valores": values}
        pointer = nxt
    return out


def voltas_completas(c: Dict[str, Dict[str, object]]) -> List[Tuple[int, int, float]]:
    """(inicio, fim, tempo do jogo) de cada volta entre duas trocas do `Session Lap Count`."""
    count = c["Session Lap Count"]["valores"]
    last = c["Last Lap Time"]["valores"]
    edges = np.flatnonzero(np.diff(count) > 0) + 1
    out = []
    for a, b in zip(edges[:-1], edges[1:]):
        out.append((int(a), int(b), float(last[min(b + 5, len(last) - 1)])))
    return out


# ------------------------------------------------------------ conferencia ---

CANAIS_USADOS = ("Throttle Pos", "Brake Pos", "Steering Angle", "Ground Speed", "CG Accel Lateral",
                 "CG Accel Longitudinal", "Car Pos Norm", "Car Coord X", "Car Coord Y", "Lap Time",
                 "Last Lap Time", "Session Lap Count", "Lap Invalidated", "In Pit", "Num Tires Off Track",
                 "Raw Data Sample Rate", "Gear")


def conferir(destino: Optional[Path] = None) -> Dict[str, object]:
    """O formato, as taxas, os canais, os carros, as pistas, as voltas e os pilotos (Parte B.4)."""
    base = Path(destino or raiz()) / "data_sets"
    pastas, voltas = [], []
    for folder in sorted(base.glob("*/*/*/laps")):
        pista, carro, pasta = folder.parts[-4], folder.parts[-3], folder.parts[-2]
        if pista in PASTAS_FORA or POLITICA.search(pasta):
            continue
        lds = sorted(folder.glob("*.ld"))
        entry = {"pista": pista, "carro": carro, "pasta": pasta, "codigo": codigo_do_piloto(pasta),
                 "pkl": len(list(folder.glob("*.pkl"))), "ld": len(lds),
                 "csv_brutos": len(list(folder.glob("*_raw_data.csv"))),
                 "laps_info": (folder / "laps_info.csv").exists()}
        rates, missing = [], set()
        for ld in lds:
            c = canais_ld(ld)
            missing |= {k for k in CANAIS_USADOS if k not in c}
            if "Raw Data Sample Rate" in c:
                rates.append(float(np.median(c["Raw Data Sample Rate"]["valores"])))
            entry.setdefault("freq_ld_hz", c["Throttle Pos"]["freq"] if "Throttle Pos" in c else None)
            if all(k in c for k in ("Session Lap Count", "Last Lap Time")):
                for a, b, t in voltas_completas(c):
                    def mx(name):
                        return float(np.max(c[name]["valores"][a:b])) if name in c else None
                    voltas.append({"pista": pista, "carro": carro, "pasta": pasta, "codigo": entry["codigo"],
                                   "arquivo": ld.name, "inicio": a, "fim": b, "tempo_jogo_s": round(t, 3),
                                   "invalidada": mx("Lap Invalidated"), "box": mx("In Pit"),
                                   "rodas_fora_max": mx("Num Tires Off Track")})
        entry["canais_faltando"] = sorted(missing)
        entry["taxa_original_hz_mediana"] = None if not rates else round(float(np.median(rates)), 2)
        pastas.append(entry)
    return {"pastas": pastas, "voltas": voltas}


def gravar(path: Path, data) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
    return path
