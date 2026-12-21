"""A L3 (pedido 60; ADR 0038).

    python -m ml.scripts.l3 montar    [--handoff PREFIXO]
    python -m ml.scripts.l3 resultado [--handoff PREFIXO]

* `montar`: a escolha por trecho, a montagem, a codificacao do ADR 0031, o
  corredor, as restricoes e o `fast_lane.ai` em `data/pista_teste/linhas/L3/`,
  com o manifesto `linha_l3.json`. Nao le a pasta do jogo;
* `resultado`: depois do teste no jogo (C0, L2, L3, L2, C0): o veredito do item 3.
  **Le** o `fast_lane.ai` e o `pit_lane.ai` originais na pasta do jogo.
"""

from __future__ import annotations

import argparse
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import numpy as np  # noqa: E402

from ml.optimization import codificacao_nova as CN  # noqa: E402
from ml.optimization import montagem as MO  # noqa: E402
from ml.pista_teste import ai_spline as A  # noqa: E402
from ml.pista_teste import condicoes as C  # noqa: E402
from ml.pista_teste import l3 as L3  # noqa: E402
from ml.pista_teste import linha_do_projeto as LP  # noqa: E402
from ml.scripts import linha_do_projeto as S  # noqa: E402
from ml.scripts import linha_do_projeto_etapas as ET  # noqa: E402

PEDIDO = 60
RESULTADO_DO_50 = "docs/handoff/2026-11-12_50_linha-do-projeto_resultado.json"
# O commit do ADR 0038 (f8cf8377): so as trocas do registro depois dele sao blocos deste teste.
DESDE = "2026-12-12T21:11:23"


def _cabecalho(parte: str, comando: str, track) -> dict:
    return {**S._cabecalho(parte, comando, track), "pedido": PEDIDO, "adr": "0038"}


def montar(args) -> int:
    t0 = time.time()
    b = S.Base()
    track = b.track
    nomes = [t.nome for t in b.trechos]
    cod = b.codificacao()
    conta = S._ler_json(ET._repo() / S.CONTA_DO_49)
    res50 = S._ler_json(ET._repo() / RESULTADO_DO_50)
    for nome, lista in (("49", conta["nomes_dos_trechos"]), ("50", [t["trecho"] for t in res50["por_trecho"]["L2"]])):
        if lista != nomes:
            raise SystemExit(f"PARADO: os trechos do resultado do {nome} nao sao os desta geometria.")

    laterais47 = C.linhas(track, b.xz_c0)
    laterais = {"L2": np.load(S.raiz() / "l2_lateral.npy"), "C2": laterais47["C2"], "C3": laterais47["C3"],
                "C4": laterais47["C4"], "L1": np.load(S.raiz() / "l1_lateral.npy")}
    d = L3.diferencas_por_trecho(conta, res50)
    distancias = L3.distancias_nas_emendas(track.s, track.length, b.trechos, laterais)
    r = L3.escolher(d, distancias)
    payload = {**_cabecalho("montagem", "python -m ml.scripts.l3 montar", track), "codificacao": cod.descricao(),
               "diferencas_por_trecho_s": {x: dict(zip(nomes, v)) for x, v in d.items()},
               "escolha_por_trecho": dict(zip(nomes, r["escolha"])), "emendas": r["emendas"],
               "soma_dos_ganhos_no_papel_s": r["soma_dos_ganhos_s"]}
    print("escolha:", payload["escolha_por_trecho"])
    print("soma dos ganhos no papel (nao e previsao):", round(r["soma_dos_ganhos_s"], 3))
    if r["trechos_trocados"] == 0:
        payload["veredito"] = "a escolha e a propria L2: nao ha L3 nem teste"
        _gravar(args, payload, track, t0)
        print(payload["veredito"])
        return 0

    montada = MO.montar(track.s, track.length, b.trechos, r["escolha"], laterais)
    genes = cod.encode(montada["lateral"])
    genes, rodadas = CN.reparar_corredor(cod, genes)
    lateral = cod.decode(genes)
    med = CN.medidas_por_trecho(track, lateral, b.trechos)
    exc = CN.excesso_das_restricoes(med, ET._limites())
    fora = [n for k, n in enumerate(nomes) if exc["raio"][k] or exc["taxa"][k]]
    voltas, _, _ = b.voltas_rotuladas()
    from ml.scripts.modelo1_final import forma

    payload.update({"emendas_detalhe": montada["emendas"], "reparo_do_corredor_rodadas": int(rodadas),
                    "forma_e_corredor": forma(track, lateral, ET._shape(b, voltas)),
                    "trechos_fora_das_restricoes": fora,
                    "afastamento_da_l2_m": {"p50": float(np.median(np.abs(lateral - laterais["L2"]))),
                                            "p95": float(np.percentile(np.abs(lateral - laterais["L2"]), 95)),
                                            "max": float(np.max(np.abs(lateral - laterais["L2"])))}})
    if fora:
        payload["veredito"] = "PARADO: a L3 passa de um limite das restricoes (ADR 0031, item 4.4)"
        _gravar(args, payload, track, t0)
        print(payload["veredito"], fora)
        return 2
    np.save(S.raiz() / "l3_genes.npy", genes)
    np.save(S.raiz() / "l3_lateral.npy", lateral)

    linha = LP.montar_da_curva(b.original, track, cod, genes)
    dados = A.escrever(linha.spline)
    destino = C.raiz_saida() / "linhas" / "L3" / "fast_lane.ai"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_bytes(dados)
    relido = A.ler(destino)
    if not (A.escrever(relido) == dados and relido.n == b.original.n):
        raise SystemExit("PARADO: o arquivo da L3 nao volta igual depois de relido.")
    item = {"arquivo": destino, "bytes": len(dados), "sha256": A.sha256_arquivo(destino), "pontos": relido.n,
            "velocidade_e_pedais_do_original": bool(all(np.array_equal(relido.campo(c), b.original.campo(c))
                                                        for c in ("velocidade", "acelerador", "freio"))),
            "raio_do_arquivo_min_m": float(relido.campo("raio").min())}
    S._json(C.raiz_saida() / "linhas" / "linha_l3.json",
            {**_cabecalho("arquivo", "python -m ml.scripts.l3 montar", track),
             "original": {"sha256": b.original_sha256, "pontos": b.original.n}, "condicoes": {"L3": item}})
    payload["arquivo"] = item
    _gravar(args, payload, track, t0)
    print("L3", item["sha256"], "| afastamento da L2 (p95, max):", round(payload["afastamento_da_l2_m"]["p95"], 2),
          round(payload["afastamento_da_l2_m"]["max"], 2))
    return 0


def _gravar(args, payload, track, t0) -> None:
    payload["tempo_s"] = round(time.time() - t0, 1)
    S._json(S.raiz() / "l3.json", payload)
    if args.handoff:
        S._json(Path(str(args.handoff) + "_l3.json"), payload)


def resultado(args) -> int:
    from ml.pista_teste import etapas as E
    from ml.pista_teste import linha_nova as N
    from ml.pista_teste import registro as R
    from ml.track.microsectors import build_microsectors

    b = ET._base_com_c0_do_47(S.Base())
    track = b.track
    sectors = build_microsectors(track)
    saida = C.raiz_saida()
    pasta = saida / "linhas"
    esperado = {"C0": S._ler_json(pasta / "linhas.json")["condicoes"]["C0"]["sha256"],
                "L2": S._ler_json(pasta / "linha_do_projeto.json")["condicoes"]["L2"]["sha256"],
                "L3": S._ler_json(pasta / "linha_l3.json")["condicoes"]["L3"]["sha256"]}
    for k in ("L2", "L3"):
        if A.sha256_arquivo(pasta / k / "fast_lane.ai") != esperado[k]:
            raise SystemExit(f"PARADO: o arquivo da {k} nao bate com o manifesto.")
    linhas_xz = {k: A.ler(pasta / k / "fast_lane.ai").pos[:, [0, 2]].astype(float) for k in ("C0", "L2", "L3")}
    original = C.fast_lane_original()
    pit = original.with_name("pit_lane.ai")
    pit_xz = A.ler(pit).pos[:, [0, 2]].astype(float) if pit.exists() else None
    lista = R.blocos(R.ler(saida / "registro.csv"), datetime.fromisoformat(DESDE))
    if tuple(bl.condicao for bl in lista) != L3.ORDEM_DOS_BLOCOS:
        raise SystemExit(f"PARADO: os blocos do registro nao sao {L3.ORDEM_DOS_BLOCOS}: {[bl.condicao for bl in lista]}")
    sessoes = E.sessoes_da_copia()
    inicios = {s.session_id: E._inicio(s) for s in sessoes}
    atrib = R.atribuir_aos_blocos({k: v for k, v in inicios.items() if v is not None}, lista, esperado)
    por_bloco = ET._voltas_dos_blocos(b, lista, atrib, sessoes, sectors, pit_xz)

    def distancia(pontos, nome):
        return float(np.median(N._projetar_na_polilinha(pontos, linhas_xz[nome])[2])) if len(pontos) else None

    # Onde a L2 e a L3 ficam a 0,5 m ou mais uma da outra, nos pontos da grade.
    laterais = {k: np.load(S.raiz() / f"{k.lower()}_lateral.npy") for k in ("L2", "L3")}
    separadas = np.abs(laterais["L3"] - laterais["L2"]) >= 0.5

    blocos = {}
    for bl in lista:
        voltas = por_bloco[bl.numero]
        pts = [v["xz"] for v in voltas if v["papel"] == "conta" and len(v["xz"])]
        p = np.vstack(pts) if pts else np.zeros((0, 2))
        d_linha, d_orig = distancia(p, bl.condicao), distancia(p, "C0")
        pegou = bool(d_linha is not None and (bl.condicao == "C0" or d_linha < d_orig))
        entre = None
        if bl.condicao in ("L2", "L3") and separadas.any():
            # A lateral gravada das voltas validas que contam, contra a de cada linha.
            gravadas = [w["canais"]["lateral"] for w in ET._contam_validas(voltas)]
            gravadas = [g for g in gravadas if g is not None]
            if gravadas:
                g = np.array(gravadas, float)[:, separadas]
                entre = {k: float(np.nanmedian(np.abs(g - laterais[k][separadas]))) for k in ("L2", "L3")}
            outra = "L3" if bl.condicao == "L2" else "L2"
            pegou = bool(pegou and entre is not None and entre[bl.condicao] < entre[outra])
        t = np.array([v["tempo_s"] for v in ET._contam_validas(voltas)], float)
        blocos[bl.numero] = {"condicao": bl.condicao, "troca": bl.hora.isoformat(), "troca_pegou": pegou,
                             "mediana_ate_a_linha_m": d_linha, "mediana_ate_a_original_m": d_orig,
                             "onde_l2_e_l3_se_separam_m": entre,
                             "gravacoes": sorted({v["sessao"] for v in voltas}), "tempos_s": t.tolist(),
                             "melhor_s": float(t.min()) if t.size else None,
                             "mediana_s": float(np.median(t)) if t.size else None}
    n = {bl.numero: blocos[bl.numero] for bl in lista}
    v = L3.veredito(n[3]["tempos_s"], n[2]["tempos_s"], n[4]["tempos_s"],
                    troca_pegou=all(n[i]["troca_pegou"] for i in (2, 3, 4)))
    meta = LP.veredito_da_meta(n[3]["tempos_s"], n[1]["tempos_s"], n[5]["tempos_s"], troca_pegou=n[3]["troca_pegou"])
    nomes = [t.nome for t in b.trechos]
    por_trecho = None
    x = [w["trechos_s"] for w in ET._contam_validas(por_bloco[3])]
    y = [w["trechos_s"] for i in (2, 4) for w in ET._contam_validas(por_bloco[i])]
    if x and y:
        por_trecho = dict(zip(nomes, (np.median(np.array(x, float), axis=0) - np.median(np.array(y, float), axis=0)).tolist()))
    payload = {**_cabecalho("resultado", "python -m ml.scripts.l3 resultado", track), "desde": DESDE,
               "sha256_original_agora": A.sha256_arquivo(original), "blocos": blocos,
               "atribuicao": [{**a, "inicio": a["inicio"].isoformat()} for a in atrib if a["bloco"] is not None],
               "gravacoes_fora_dos_blocos": sum(1 for a in atrib if a["bloco"] is None),
               "veredito_contra_a_l2": v, "meta_do_0031": meta, "l3_menos_l2_por_trecho_s": por_trecho}
    S._json(S.raiz() / "l3_resultado.json", payload)
    if args.handoff:
        S._json(Path(str(args.handoff) + "_resultado.json"), payload)
    for i, bl in blocos.items():
        print(i, bl["condicao"], "validas", len(bl["tempos_s"]), "melhor", bl["melhor_s"], "mediana", bl["mediana_s"],
              "troca pegou", bl["troca_pegou"])
    print("contra a L2:", v["veredito"], v.get("diferenca"))
    print("meta do 0031:", meta["veredito"])
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("comando", choices=("montar", "resultado"))
    parser.add_argument("--handoff", help="prefixo dos arquivos de handoff")
    args = parser.parse_args(argv)
    return {"montar": montar, "resultado": resultado}[args.comando](args)


if __name__ == "__main__":
    raise SystemExit(main())
