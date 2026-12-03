"""Pedido 55, Parte D e estudo da consistencia: a leitura das gravacoes, so lendo.

Le todas as gravacoes de Interlagos com o `rss_formula_rss_3_v6_2026` das duas
pastas de gravacoes da pasta principal, volta a volta, com o leitor do store v2
(`ml.data.inventory.read_session`), sem mudar o codigo: o `config.repo_root()` e
apontado para a pasta principal so dentro deste processo. Nada e gravado nas
pastas das gravacoes; o resultado parcial de cada gravacao vai para a pasta de
trabalho dada na linha de comando (fora do repositorio).

Para cada volta, alem da linha do inventario (validade, origem pelo
`isAIControlled`, relogio, duplicata), guarda:

* o tempo de volta na grade com o relogio zerado na linha (`lap_time_s`, a regua
  do store v2 e da tela Evolucao) e o tempo pelo cronometro do jogo costurado na
  troca de volta (`tempo_jogo_s`);
* a passagem pelo box (`ai_detector.pit_lap`, o portao do store v2);
* a perda de cada uma das 14 curvas contra a volta do modelo (1:24,552), no
  trecho do radio (`corner_segments`), para a regra da rodada do radio
  (`core.radio.analise.PERDA_DE_RODADA_S`, 5 s numa curva).

Antes de cada gravacao confere se o `acs.exe` esta aberto. Se estiver, espera
ele fechar e retoma da gravacao seguinte (as ja lidas ficam no cache).

Uso:
  python -I historico_55_ler.py <pasta de trabalho>
"""
from __future__ import annotations

import ctypes
import json
import subprocess
import sys
import time
from pathlib import Path

PRINCIPAL = Path(r"C:\Users\Dokas\Desktop\f1-telemetry-analyzer")
CODIGO = Path(__file__).resolve().parents[2]          # backend/ da pasta do 55
sys.path.insert(0, str(CODIGO))

from ml import config  # noqa: E402

config.repo_root = lambda: PRINCIPAL                  # os dados da pasta principal, so lidos

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import ml.data.inventory as inventario  # noqa: E402
from ml.comparison.evolution import corner_segments, segment_time  # noqa: E402
from ml.data.ai_detector import pit_lap  # noqa: E402
from ml.data.recordings import Session, iter_laps, list_all_sessions  # noqa: E402
from ml.data.session_annotations import car_for, session_annotations  # noqa: E402
from ml.data.store_v2 import game_lap_time  # noqa: E402
from ml.preprocessing.alignment import align_lap  # noqa: E402
from ml.preprocessing.cleaning import clean_lap  # noqa: E402
from ml.preprocessing.resampling import lap_time_from_grid, resample_lap  # noqa: E402
from ml.track.corners import detect_corners  # noqa: E402
from ml.track.geometry import load_geometry  # noqa: E402
from ml.track.microsectors import build_microsectors  # noqa: E402

CARRO = "rss_formula_rss_3_v6_2026"
VOLTA_DO_MODELO = PRINCIPAL / "data" / "reference_models" / "vhe_interlagos.volta_do_modelo.json"
ESPERA_ACS_S = 60

COLUNAS = ("lap_id", "session_id", "sequence", "lap_number", "raw_samples", "valid", "reasons", "uncovered_m",
           "duration_s", "origem", "origem_indicador", "ia_fracao", "ia_amostras_com_campo", "pasta",
           "inicio_epoch_s", "fim_epoch_s", "relogio_verificado", "relogio_pior_s", "relogio_pior_microsetor",
           "equipamento", "geometry_id", "replay_lap_id")


def acs_aberto() -> bool:
    saida = subprocess.run(["tasklist", "/FI", "IMAGENAME eq acs.exe", "/NH"], capture_output=True, text=True)
    return "acs.exe" in saida.stdout.lower()


def esperar_acs():
    if not acs_aberto():
        return
    print(f"[{time.strftime('%H:%M:%S')}] acs.exe aberto: leitura parada, esperando ele fechar", flush=True)
    while acs_aberto():
        time.sleep(ESPERA_ACS_S)
    print(f"[{time.strftime('%H:%M:%S')}] acs.exe fechado: retomando", flush=True)


def prioridade_baixa():
    """Abaixo do normal, para nao disputar o processador com o resto da maquina."""
    try:
        ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000)
    except Exception:  # noqa: BLE001
        pass


def foto_da_pasta(pasta: Path) -> dict:
    return {f.name: (f.stat().st_size, f.stat().st_mtime_ns) for f in pasta.iterdir()}


def sessoes_do_carro():
    notas = session_annotations()
    escolhidas, fora = [], []
    for sessao in list_all_sessions():                  # as duas pastas, sem a pista de teste
        meta = sessao.metadata()
        interno = meta.get("metadata") or {}
        carro_gravado = interno.get("carModel")
        carro = car_for(sessao.session_id, carro_gravado, notas)
        demo = bool(meta.get("demonstracao") or interno.get("demonstracao"))
        item = {"sessao": sessao.session_id, "pasta": str(sessao.directory.parent), "carro_gravado": carro_gravado,
                "carro": carro, "demonstracao": demo, "app": interno.get("appVersion"),
                "app_commit": interno.get("appCommit"), "inicio": meta.get("startedAt"),
                "player_mb": round(sessao.player_stream.stat().st_size / 1e6, 1)}
        if carro == CARRO and not demo:
            escolhidas.append((sessao, item))
        else:
            item["motivo"] = "demonstracao" if demo else ("carro nao registrado" if carro is None else f"outro carro ({carro})")
            fora.append(item)
    return escolhidas, fora


def ler_gravacao(sessao: Session, geo, setores, segmentos, modelo_elapsed, modelo_total):
    extras = {}
    anterior = {"volta": None}

    def processar(volta):
        """O que o inventario nao guarda: a grade com o relogio na linha, o box e a perda por curva."""
        info = {"tempo_jogo_s": None, "lap_time_s": None, "box": None, "perdas": None}
        try:
            limpa, _ = clean_lap(volta.frame)
            if len(limpa) >= 4:
                alinhada, _ = align_lap(limpa, geo)
                grade = resample_lap(alinhada, geo, line_clock=True)
                total = lap_time_from_grid(grade)
                info["box"] = bool(pit_lap(grade, setores))
                if total is not None and np.isfinite(total):
                    info["lap_time_s"] = float(total)
                    elapsed = grade["elapsed_s"].to_numpy(dtype=float)
                    if np.isfinite(elapsed).mean() > 0.9:
                        perdas = []
                        for seg in segmentos:
                            t = segment_time(elapsed, total, geo, seg)
                            perdas.append(round(float(t - segment_time(modelo_elapsed, modelo_total, geo, seg)), 4))
                        info["perdas"] = perdas
        except Exception as erro:  # noqa: BLE001
            info["erro"] = f"{type(erro).__name__}: {erro}"
        return info

    def com_extras(sessao_, min_samples=2):
        for volta in iter_laps(sessao_, min_samples=min_samples):
            if volta.sample_count >= 2:
                if anterior["volta"] is not None:
                    prev = anterior["volta"]
                    extras[prev.lap_id]["tempo_jogo_s"] = game_lap_time(prev, volta, geo)
                extras[volta.lap_id] = processar(volta)
                cauda = volta.frame.tail(30).copy()
                anterior["volta"] = type(volta)(session_id=volta.session_id, lap_number=volta.lap_number,
                                                track=volta.track, frame=cauda, sequence=volta.sequence,
                                                corrupt_lines=volta.corrupt_lines)
            yield volta

    original = inventario.iter_laps
    inventario.iter_laps = com_extras
    try:
        linhas = inventario.read_session(sessao, geo, setores)
    finally:
        inventario.iter_laps = original
    saida = []
    for linha in linhas:
        d = {k: linha.get(k) for k in COLUNAS}
        d.update(extras.get(linha["lap_id"], {}))
        for k, v in list(d.items()):
            if isinstance(v, (np.floating, np.integer, np.bool_)):
                d[k] = v.item()
            if isinstance(d[k], float) and not np.isfinite(d[k]):
                d[k] = None
        saida.append(d)
    return saida


def main():
    trabalho = Path(sys.argv[1])
    cache = trabalho / "cache"
    cache.mkdir(parents=True, exist_ok=True)
    prioridade_baixa()

    escolhidas, fora = sessoes_do_carro()
    (trabalho / "sessoes.json").write_text(json.dumps(
        {"lidas": [i for _, i in escolhidas], "fora": fora}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"gravacoes do carro: {len(escolhidas)}; fora: {len(fora)}", flush=True)

    geo = load_geometry()
    setores = build_microsectors(geo)
    segmentos = corner_segments(geo, detect_corners(geo))
    modelo = json.loads(VOLTA_DO_MODELO.read_text(encoding="utf-8"))
    if modelo.get("geometry_id") != geo.geometry_id:
        raise SystemExit("PARADO: a volta do modelo nao e da geometria oficial em uso")
    modelo_elapsed = np.asarray(modelo["grade"]["elapsed_s"], dtype=float)
    modelo_total = float(modelo["tempo_s"])

    for posicao, (sessao, item) in enumerate(escolhidas, start=1):
        destino = cache / f"{sessao.session_id}.json"
        if destino.exists():
            continue
        esperar_acs()
        antes = foto_da_pasta(sessao.directory)
        t0 = time.time()
        voltas = ler_gravacao(sessao, geo, setores, segmentos, modelo_elapsed, modelo_total)
        depois = foto_da_pasta(sessao.directory)
        if antes != depois:
            raise SystemExit(f"PARADO: a pasta {sessao.directory} mudou durante a leitura")
        destino.write_text(json.dumps({"sessao": item, "voltas": voltas, "geometry_id": geo.geometry_id,
                                       "segmentos": [s.corner.label
                                                     for s in segmentos]},
                                      ensure_ascii=False), encoding="utf-8")
        print(f"[{time.strftime('%H:%M:%S')}] [{posicao}/{len(escolhidas)}] {sessao.session_id}: "
              f"{len(voltas)} voltas em {time.time() - t0:.0f} s", flush=True)
    print("leitura completa", flush=True)


if __name__ == "__main__":
    main()
