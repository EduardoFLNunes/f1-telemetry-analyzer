"""Pedido 55, Parte D e estudo da consistencia: as contas, a partir da leitura.

Le o resultado de `historico_55_ler.py` (uma linha por volta, por gravacao), junta
as gravacoes como a tela Evolucao (`group_sessions`, pausa de 3 h), classifica
cada volta e grava os numeros.

As regras (pedido 55 e ADR 0035, emendas de 03/12):

* **minha:** origem `humano` pelo `isAIControlled` de todas as amostras da volta
  (o indicador). Sem o sinal, `desconhecida`; com a IA em parte da volta,
  `misturada`; so a IA, `ia`. So as minhas entram nas contas;
* **a decisao do Eduardo de 03/12, 14h49 ("Com as anotacoes"):** no historico, a
  origem e a da tela Evolucao. Onde o piloto anotou, vale a anotacao dele: a
  anotacao de sessao (`docs/experimentos/anotacoes_de_sessao.csv`, de 04/10 23h51 a
  13/10) e os rotulos volta a volta de 04/10
  (`docs/experimentos/2026-10-04_rotulos_por_volta.csv`). No resto, o indicador. A
  conta principal usa essa origem; a conta so pelo indicador sai junto, para comparar;
* **completa:** minha, comeca e termina na linha (a volta cobre a pista inteira:
  faltam no maximo 6 m, o portao do inventario) e nao passa pelo box (o portao do
  store v2). Fica fora a volta de saida e a de entrada. Entra com ou sem rodada,
  saida de pista ou carro parado;
* **limpa (a volta que conta, ADR 0035 item 12):** completa, valida e unica no
  store v2, com o relogio conferido, sem relogio suspeito, com o equipamento
  atual e sem rodada. A rodada e a regra do radio (`PERDA_DE_RODADA_S`): alguma
  das 14 curvas perdeu mais de 5 s contra a referencia. Aqui a referencia e a
  volta do modelo (1:24,552), para valer igual em todas as sessoes, inclusive as
  anteriores ao radio;
* **o tempo de volta** e o da grade com o relogio zerado na linha (`lap_time_s`,
  a regua do store v2 e da tela Evolucao);
* **voltas na faixa:** a fracao das completas a ate 1,500 s da mediana das limpas
  da propria sessao (sessao sem limpa: fora dessa medida);
* **o bootstrap:** semente 55, 10.000 reamostragens, as voltas sorteadas com
  reposicao dentro de cada grupo, intervalo de percentis (2,5% e 97,5%). A marca
  "na faixa" de cada volta e a da sessao dela, fixa.

Uso:
  python -I historico_55_analise.py <pasta de trabalho> <json de saida> [json com as voltas com ida aos boxes]

O terceiro argumento traz, em `voltas`, os `lap_id` com ida aos boxes que o `ai_detector.pit_lap` nao
marcou (pedido 57, item E.4). Elas passam a ter `box` verdadeiro e deixam de ser completas. Sem ele, a
conta e a de 03/12.
"""
from __future__ import annotations

import json
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path

PRINCIPAL = Path(r"C:\Users\Dokas\Desktop\f1-telemetry-analyzer")
CODIGO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(CODIGO))

from ml import config  # noqa: E402

config.repo_root = lambda: PRINCIPAL

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from ml.comparison.evolution import group_sessions  # noqa: E402
from ml.data.inventory import assemble_inventory  # noqa: E402
from ml.data.store_v2 import recording_start  # noqa: E402

PERDA_DE_RODADA_S = 5.0          # core.radio.analise.PERDA_DE_RODADA_S
LIMITE_FALTAM_M = config.DEFAULT_GATES.max_uncovered_m
FAIXA_S = 1.5
LIMITE_128_S = 88.0
VOLTA_DO_MODELO_S = 84.551581
SEMENTE = 55
REAMOSTRAGENS = 10_000
RADIO = PRINCIPAL / "data" / "radio"
EVOLUCAO = PRINCIPAL / "data" / "ml" / "evolucao" / "resumo.json"
STORE_V2 = PRINCIPAL / "data" / "ml" / "laps_grid_v2_meta.json"   # a lista das voltas do store v2
# ADR 0035, item 12: nenhum tempo das sessoes do protocolo vai ao Eduardo antes da analise. A
# linha de base 1 entra no arquivo do repositorio so com as contagens (que ele ja conhece); os
# tempos dela ficam no arquivo da pasta de trabalho, fora do repositorio.
MASCARADAS = ("2026-12-03_13-30-55_vhe_interlagos",)
INICIO_DO_SISTEMA = "2026-10-18"       # o primeiro teste do radio no jogo (ADR 0021)
SEM_SISTEMA = "sem o sistema (antes de 18/10)"
COM_SISTEMA = "com o sistema no jogo (18/10 em diante)"
CAMPOS_DE_TEMPO = ("desconhecidas_melhor_s", "desconhecidas_mediana_s", "melhor_store_s", "mediana_store_s", "mediana_completas_s", "melhor_limpa_s", "mediana_limpas_s",
                   "desvio_limpas_s", "iqr_limpas_s", "voltas_na_faixa", "fracao_na_faixa", "minhas_abaixo_de_1_28")

ANOTACOES_DE_SESSAO = PRINCIPAL / "docs" / "experimentos" / "anotacoes_de_sessao.csv"
ROTULOS_DE_04_10 = PRINCIPAL / "docs" / "experimentos" / "2026-10-04_rotulos_por_volta.csv"

# A chegada de cada ferramenta ao jogo (o app do jogo, tools/csp_app), pelo commit da versao,
# o merge e a primeira gravacao com o registro dela. Ver o relatorio.
FERRAMENTAS = [
    {"data": "2026-10-01", "rotulo": "volante e pedais novos", "chave": "equipamento",
     "fonte": "ADR 0015 (o equipamento atual desde 01/10)"},
    {"data": "2026-10-18 09:34", "rotulo": "rádio no jogo", "chave": "radio",
     "fonte": "app do jogo 0.1.0 (1477ce0a, 18/10 09h34; merge 4d40f8c2, 18/10 10h00); primeiro registro do rádio 18/10 12h38"},
    {"data": "2026-10-19 00:42", "rotulo": "minimapa com fantasma e diferença", "chave": "minimapa",
     "fonte": "app do jogo 0.2.0 (ed009592, 19/10 00h42; merge 6e7cbee1, 21/10 10h24); teste no jogo de 21/10"},
    {"data": "2026-10-22 09:08", "rotulo": "freada da referência no minimapa e replay da curva", "chave": "marca_minimapa",
     "fonte": "app do jogo 0.4.0 (19282168, 22/10 09h08; merge 3262b4a8, 22/10 09h18)"},
    {"data": "2026-11-20 19:06", "rotulo": "engenheiro e marca no asfalto", "chave": "engenheiro",
     "fonte": "app do jogo 0.7.0 (626db885, 15/11) e 0.8.0 (9a40c004, 20/11); primeiro registro .engenheiro.jsonl 20/11 19h06"},
]


def m_ss(segundos):
    if segundos is None or not np.isfinite(segundos):
        return None
    m = int(segundos // 60)
    return f"{m}:{segundos - 60 * m:06.3f}".replace(".", ",")


def numero(v, casas=3):
    return None if v is None or not np.isfinite(v) else round(float(v), casas)


def acs_aberto() -> bool:
    saida = subprocess.run(["tasklist", "/FI", "IMAGENAME eq acs.exe", "/NH"], capture_output=True, text=True)
    return "acs.exe" in saida.stdout.lower()


# --------------------------------------------------------------- leitura ---

def carregar(trabalho: Path):
    linhas, gravacoes = [], {}
    for arquivo in sorted((trabalho / "cache").glob("*.json")):
        d = json.loads(arquivo.read_text(encoding="utf-8"))
        gravacoes[d["sessao"]["sessao"]] = d["sessao"]
        linhas.extend(d["voltas"])
    fora = json.loads((trabalho / "sessoes.json").read_text(encoding="utf-8"))["fora"]
    inv = assemble_inventory(linhas)                     # duplicatas entre gravacoes e o relogio suspeito
    return inv, gravacoes, fora


def ferramentas_da_gravacao(sid: str, gravacao: dict) -> dict:
    inicio = recording_start(sid)
    tem_radio = (RADIO / f"{sid}.jsonl").exists()
    tem_eng = (RADIO / f"{sid}.engenheiro.jsonl").exists()
    no_app_instalado = "Automobilista Telemetria" in gravacao["pasta"]
    linha_de_base = sid.startswith("2026-12-03_13-30-55")
    out = {"equipamento": "atual" if inicio >= datetime(2026, 10, 1) else "anterior",
           "registro_do_radio": tem_radio, "registro_do_engenheiro": tem_eng,
           "pasta": "app instalado" if no_app_instalado else "pasta principal"}
    existentes = [f["rotulo"] for f in FERRAMENTAS[1:] if inicio >= datetime.fromisoformat(f["data"])]
    out["ferramentas_existentes"] = existentes
    if linha_de_base:
        grupo, nota = "linha de base 1 (sem retorno)", "app do jogo fora da pasta do jogo (ADR 0035)"
    elif tem_eng:
        grupo, nota = "engenheiro", "engenheiro ligado (registro .engenheiro.jsonl)"
    elif inicio < datetime(2026, 10, 18, 9, 34):
        grupo, nota = "sem ferramenta no jogo", "antes do app do jogo"
    elif tem_radio:
        grupo, nota = "rádio, sem engenheiro", "registro do rádio na pasta principal"
    else:
        grupo, nota = "não confirmado", ("gravada pelo app instalado; o registro do rádio dele fica fora das pastas lidas"
                                         if no_app_instalado else "sem registro do rádio")
    out["grupo"], out["nota"] = grupo, nota
    return out


# ------------------------------------------------------------ as voltas ---

def origem_historico(inv: pd.DataFrame) -> tuple:
    """A origem da tela Evolucao: a anotacao de sessao, o rotulo volta a volta de 04/10, o indicador."""
    sessao = pd.read_csv(ANOTACOES_DE_SESSAO, dtype=str, keep_default_na=False).set_index("sessao")["origem"]
    rotulo = pd.read_csv(ROTULOS_DE_04_10, dtype=str, keep_default_na=False).set_index("lap_id")["origem"]
    ind = inv["origem_indicador"].fillna("desconhecida")
    origem, fonte = [], []
    for lap, sid, o in zip(inv["lap_id"], inv["session_id"], ind):
        if sid in sessao.index:
            origem.append(sessao[sid]); fonte.append("anotacao_sessao")
        elif lap in rotulo.index and rotulo[lap] != o:
            origem.append(rotulo[lap]); fonte.append("anotacao")
        else:
            origem.append(o); fonte.append("indicador" if o != "desconhecida" else None)
    return pd.Series(origem, index=inv.index), pd.Series(fonte, index=inv.index)


def classificar(inv: pd.DataFrame, coluna: str) -> pd.DataFrame:
    v = inv.copy()
    v["origem_ind"] = v["origem_indicador"].fillna("desconhecida")
    v["origem_usada"] = v[coluna]
    v["minha"] = v["origem_usada"] == "humano"
    perdas = v["perdas"].apply(lambda p: max(p) if isinstance(p, list) and p else np.nan)
    v["perda_max_s"] = perdas
    v["rodada"] = perdas > PERDA_DE_RODADA_S
    cobre = pd.to_numeric(v["uncovered_m"], errors="coerce") <= LIMITE_FALTAM_M
    v["box"] = v["box"].astype("boolean")
    tempo = pd.to_numeric(v["lap_time_s"], errors="coerce")
    v["tempo_s"] = tempo
    v["completa"] = v["minha"] & cobre & (v["box"] == False) & tempo.notna()  # noqa: E712
    unica = v["duplicada_de"].isna()
    relogio = v["relogio_verificado"].fillna(False).astype(bool) & ~v["relogio_suspeito"].fillna(True).astype(bool)
    v["valida_unica_sem_box"] = v["valid"].astype(bool) & unica & (v["box"] == False)  # noqa: E712
    # a selecao do store v2 e da tela Evolucao (sem a regra da rodada)
    v["conta_no_store"] = v["minha"] & v["valida_unica_sem_box"] & relogio & (v["equipamento"] == "atual")
    v["limpa"] = v["completa"] & v["conta_no_store"] & (v["rodada"] == False)  # noqa: E712
    return v


def resumo_sessao(g: pd.DataFrame) -> dict:
    completas = g[g["completa"]]
    limpas = g[g["limpa"]]
    store = g[g["conta_no_store"]]
    t_c, t_l, t_s = completas["tempo_s"].to_numpy(float), limpas["tempo_s"].to_numpy(float), store["tempo_s"].to_numpy(float)
    validas = g[g["valida_unica_sem_box"]]
    origem = validas["origem_usada"].value_counts().to_dict()
    med_l = float(np.median(t_l)) if t_l.size else np.nan
    faixa = (np.abs(t_c - med_l) <= FAIXA_S) if t_l.size else np.array([])
    q = np.percentile(t_l, [25, 75]) if t_l.size >= 2 else [np.nan, np.nan]
    # as de origem desconhecida (sem o sinal) que passariam no resto da selecao: coluna a parte
    relogio = g["relogio_verificado"].fillna(False).astype(bool) & ~g["relogio_suspeito"].fillna(True).astype(bool)
    desc = g[(g["origem_usada"] == "desconhecida") & g["valida_unica_sem_box"] & relogio]["tempo_s"].dropna().to_numpy(float)
    return {
        "desconhecidas_validas": int(desc.size),
        "desconhecidas_melhor_s": numero(desc.min()) if desc.size else None,
        "desconhecidas_mediana_s": numero(np.median(desc)) if desc.size else None,
        "voltas_gravadas": int(len(g)),
        "voltas_validas_por_origem": {k: int(origem.get(k, 0)) for k in ("humano", "ia", "misturada", "desconhecida")},
        "voltas_ia_ou_mistas_todas": int(g["origem_usada"].isin(["ia", "misturada"]).sum()),
        "que_contam_pela_anotacao": int(store["origem_fonte_hist"].isin(["anotacao", "anotacao_sessao"]).sum())
        if "origem_fonte_hist" in store else 0,
        "minhas_que_contam_no_store": int(len(store)),
        "melhor_store_s": numero(t_s.min()) if t_s.size else None,
        "mediana_store_s": numero(np.median(t_s)) if t_s.size else None,
        "completas": int(len(completas)),
        "limpas": int(len(limpas)),
        "taxa_limpas": numero(len(limpas) / len(completas), 4) if len(completas) else None,
        "completas_com_rodada": int(completas["rodada"].fillna(False).astype(bool).sum()),
        "mediana_completas_s": numero(np.median(t_c)) if t_c.size else None,
        "melhor_limpa_s": numero(t_l.min()) if t_l.size else None,
        "mediana_limpas_s": numero(med_l),
        "desvio_limpas_s": numero(np.std(t_l, ddof=1)) if t_l.size >= 2 else None,
        "iqr_limpas_s": numero(q[1] - q[0]) if t_l.size >= 2 else None,
        "voltas_na_faixa": int(faixa.sum()) if faixa.size else None,
        "fracao_na_faixa": numero(faixa.mean(), 4) if faixa.size else None,
        "minhas_abaixo_de_1_28": int((t_s < LIMITE_128_S).sum()),
    }


# ------------------------------------------------------------- bootstrap ---

def bootstrap_diferenca(a: np.ndarray, b: np.ndarray, rng) -> dict:
    """Media de b menos media de a (fracoes 0/1), com o intervalo de percentis."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    if a.size == 0 or b.size == 0:
        return {"n_a": int(a.size), "n_b": int(b.size), "diferenca": None, "ic95": None}
    ia = rng.integers(0, a.size, size=(REAMOSTRAGENS, a.size))
    ib = rng.integers(0, b.size, size=(REAMOSTRAGENS, b.size))
    dif = b[ib].mean(axis=1) - a[ia].mean(axis=1)
    lo, hi = np.percentile(dif, [2.5, 97.5])
    return {"n_a": int(a.size), "n_b": int(b.size), "a": numero(a.mean(), 4), "b": numero(b.mean(), 4),
            "diferenca": numero(b.mean() - a.mean(), 4), "ic95": [numero(lo, 4), numero(hi, 4)],
            "veredito": "aumentou" if lo > 0 else ("diminuiu" if hi < 0 else "sem diferença (o intervalo contém o zero)")}


def bootstrap_mediana(a: np.ndarray, b: np.ndarray, rng) -> dict:
    """Mediana de a menos mediana de b (positiva quando b e mais rapido)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    if a.size == 0 or b.size == 0:
        return {"diferenca_s": None}
    ia = rng.integers(0, a.size, size=(REAMOSTRAGENS, a.size))
    ib = rng.integers(0, b.size, size=(REAMOSTRAGENS, b.size))
    dif = np.median(a[ia], axis=1) - np.median(b[ib], axis=1)
    lo, hi = np.percentile(dif, [2.5, 97.5])
    return {"mediana_a_s": numero(np.median(a)), "mediana_b_s": numero(np.median(b)),
            "diferenca_s": numero(np.median(a) - np.median(b)), "ic95_s": [numero(lo), numero(hi)],
            "veredito": "b mais rápido" if lo > 0 else ("b mais lento" if hi < 0 else "sem diferença (o intervalo contém o zero)")}


def comparar(v: pd.DataFrame, grupo_a, grupo_b, nome: str) -> dict:
    rng = np.random.default_rng(SEMENTE)
    a = v[v["grupo"].isin(grupo_a) & v["completa"]]
    b = v[v["grupo"].isin(grupo_b) & v["completa"]]
    fa, fb = a[a["na_faixa"].notna()], b[b["na_faixa"].notna()]
    return {
        "comparacao": nome, "grupo_a": list(grupo_a), "grupo_b": list(grupo_b),
        "sessoes_a": sorted(a["sessao"].unique().tolist()), "sessoes_b": sorted(b["sessao"].unique().tolist()),
        "taxa_limpas": bootstrap_diferenca(a["limpa"].astype(float).to_numpy(), b["limpa"].astype(float).to_numpy(), rng),
        "voltas_na_faixa": bootstrap_diferenca(fa["na_faixa"].astype(float).to_numpy(),
                                               fb["na_faixa"].astype(float).to_numpy(), rng),
        "mediana_completas": bootstrap_mediana(a["tempo_s"].to_numpy(), b["tempo_s"].to_numpy(), rng),
        "mediana_limpas": bootstrap_mediana(a[a["limpa"]]["tempo_s"].to_numpy(), b[b["limpa"]]["tempo_s"].to_numpy(), rng),
    }


# --------------------------------------------------------- tela Evolucao ---

def conferir_evolucao(v: pd.DataFrame, sessoes: dict) -> dict:
    evol = json.loads(EVOLUCAO.read_text(encoding="utf-8"))
    store = None
    if STORE_V2.exists():
        store = pd.DataFrame(json.loads(STORE_V2.read_text(encoding="utf-8"))["laps"]).drop_duplicates("lap_id")
    linhas = []
    for s in evol["sessoes"]:
        nome = s["sessao"]
        minhas = sessoes.get(nome)
        linha = {"sessao": nome, "evolucao": {"voltas": s["voltas"], "melhor_s": s["melhor_s"], "mediana_s": s["mediana_s"]},
                 "aqui": None, "store_v2": None}
        if minhas is not None:
            linha["aqui"] = {"voltas": minhas["minhas_que_contam_no_store"],
                                            "melhor_s": minhas["melhor_store_s"], "mediana_s": minhas["mediana_store_s"]}
        if store is not None:
            ids = set(v[v["sessao"] == nome]["lap_id"])
            st = store[store["lap_id"].isin(ids) & (store["origem"] == "humano") & (store["equipamento"] == "atual")
                       & store["relogio_verificado"].fillna(False).astype(bool)
                       & ~store["relogio_suspeito"].fillna(True).astype(bool)]
            if len(st):
                linha["store_v2"] = {"voltas": int(len(st)), "melhor_s": numero(st["lap_time_s"].min()),
                                     "mediana_s": numero(st["lap_time_s"].median()),
                                     "fontes_da_origem": st["origem_fonte"].fillna("?").value_counts().to_dict()}
        aqui = linha["aqui"] or {}
        linha["bate"] = (aqui.get("voltas") == s["voltas"] and aqui.get("melhor_s") is not None
                         and abs(aqui["melhor_s"] - s["melhor_s"]) < 0.0015
                         and abs(aqui["mediana_s"] - s["mediana_s"]) < 0.0015)
        linhas.append(linha)
    return {"arquivo": str(EVOLUCAO), "store_da_tela": evol.get("store"), "sessoes": linhas}


def calcular(v, sessao_de, info, gravacoes, periodos):
    v["sessao"] = v["session_id"].map(sessao_de)
    v["grupo"] = v["session_id"].map(lambda s: info[s]["grupo"])

    # a marca "na faixa": a mediana das limpas da sessao
    med_limpas = v[v["limpa"]].groupby("sessao")["tempo_s"].median()
    v["na_faixa"] = [
        (abs(t - med_limpas[s]) <= FAIXA_S) if (c and s in med_limpas.index) else None
        for t, s, c in zip(v["tempo_s"], v["sessao"], v["completa"])
    ]

    sessoes = {}
    for nome, g in v.groupby("sessao", sort=True):
        grav = sorted(g["session_id"].unique())
        r = resumo_sessao(g)
        grupos = sorted({info[s]["grupo"] for s in grav})
        r.update({
            "gravacoes": [{"id": s, **info[s], "app_do_windows": gravacoes[s].get("app"),
                           "voltas": int((g["session_id"] == s).sum())} for s in grav],
            "data": nome[:10], "inicio": min(periodos[s]["inicio"] for s in grav),
            "equipamento": info[grav[0]]["equipamento"],
            "ferramentas_existentes": info[grav[-1]]["ferramentas_existentes"],
            "grupo": grupos[0] if len(grupos) == 1 else " + ".join(grupos),
        })
        sessoes[nome] = r

    # as respostas
    mais_limpas = sorted(sessoes.items(), key=lambda kv: (-kv[1]["limpas"], kv[0]))[:5]
    maior_taxa = sorted([kv for kv in sessoes.items() if kv[1]["completas"] >= 5],
                        key=lambda kv: (-(kv[1]["taxa_limpas"] or 0), kv[0]))[:5]
    antes = ["sem ferramenta no jogo", "rádio, sem engenheiro", "não confirmado"]
    v_antes = v.copy()
    v_antes.loc[v_antes["grupo"].isin(antes) & (v_antes["session_id"] >= "2026-11-20"), "grupo"] = "depois, sem engenheiro"
    comparacoes = [
        comparar(v_antes, antes, ["engenheiro"], "engenheiro contra todas as sessões de antes de 20/11"),
        comparar(v, ["rádio, sem engenheiro"], ["engenheiro"], "engenheiro contra as sessões com o rádio sem o engenheiro"),
        comparar(v, ["sem ferramenta no jogo"], ["rádio, sem engenheiro"], "rádio sem o engenheiro contra as sessões sem ferramenta no jogo"),
        comparar(v, ["engenheiro"], ["linha de base 1 (sem retorno)"], "linha de base 1 (03/12, sem retorno) contra as sessões com o engenheiro"),
    ]
    # O sistema no jogo, pelo pedido do Eduardo de 03/12 (15h18): conta a partir do primeiro
    # teste do radio no jogo (18/10, ADR 0021). Antes disso, so construcao e voltas de teste,
    # "sem o sistema". A linha de base 1 (03/12) e sem o sistema, mas fica a parte.
    v_sis = v.copy()
    v_sis["grupo"] = [
        "linha de base 1 (sem retorno)" if s in MASCARADAS
        else (COM_SISTEMA if s >= INICIO_DO_SISTEMA else SEM_SISTEMA)
        for s in v_sis["session_id"]
    ]
    comparacoes += [
        comparar(v_sis, [SEM_SISTEMA], [COM_SISTEMA], "com o sistema no jogo (18/10 em diante) contra sem o sistema (antes de 18/10)"),
        comparar(v_sis, [SEM_SISTEMA], ["linha de base 1 (sem retorno)"], "linha de base 1 (03/12, sem o sistema) contra sem o sistema (antes de 18/10)"),
        comparar(v_sis, [COM_SISTEMA], ["linha de base 1 (sem retorno)"], "linha de base 1 (03/12, sem o sistema) contra com o sistema (18/10 em diante)"),
    ]

    # Parte D, item 3 (sem as sessoes do protocolo, que ficam para a Parte C)
    store_minhas = v[v["conta_no_store"] & ~v["session_id"].isin(MASCARADAS)].sort_values("tempo_s")
    melhor = store_minhas.iloc[0]
    abaixo = store_minhas[store_minhas["tempo_s"] < LIMITE_128_S]
    def janela(ini, fim):
        g = store_minhas[(store_minhas["session_id"] >= ini) & (store_minhas["session_id"] < fim)]
        t = g["tempo_s"].to_numpy(float)
        return {"de": ini, "ate_antes_de": fim, "voltas": int(t.size), "sessoes": sorted(g["sessao"].unique().tolist()),
                "melhor_s": numero(t.min()) if t.size else None, "mediana_s": numero(np.median(t)) if t.size else None,
                "melhor": m_ss(t.min()) if t.size else None, "mediana": m_ss(np.median(t)) if t.size else None}
    item3 = {
        "melhor_de_todas": {"lap_id": melhor["lap_id"], "sessao": melhor["sessao"], "tempo_s": numero(melhor["tempo_s"]),
                            "tempo": m_ss(melhor["tempo_s"]), "limpa": bool(melhor["limpa"])},
        "abaixo_de_1_28": {"voltas": int(len(abaixo)),
                           "por_sessao": abaixo.groupby("sessao").size().to_dict(),
                           "tempos": [{"lap_id": r.lap_id, "tempo": m_ss(r.tempo_s)} for r in abaixo.itertuples()]},
        "primeira_semana_de_outubro": janela("2026-10-01", "2026-10-08"),
        "fim_de_outubro": janela("2026-10-21", "2026-11-01"),
        "novembro": janela("2026-11-01", "2026-12-01"),
    }

    respostas = {"mais_limpas": [{"sessao": k, "limpas": s["limpas"], "completas": s["completas"],
                                  "taxa": s["taxa_limpas"]} for k, s in mais_limpas],
                 "maior_taxa_com_5_ou_mais_completas": [{"sessao": k, "limpas": s["limpas"], "completas": s["completas"],
                                                         "taxa": s["taxa_limpas"]} for k, s in maior_taxa],
                 "comparacoes": comparacoes}
    return v, sessoes, respostas, item3


# ------------------------------------------------------------------ main ---

def main():
    trabalho, saida = Path(sys.argv[1]), Path(sys.argv[2])
    if acs_aberto():
        raise SystemExit("PARADO: o acs.exe esta aberto; rode de novo quando ele fechar")
    inv, gravacoes, fora = carregar(trabalho)
    if len(sys.argv) > 3:
        com_box = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))["voltas"]
        faltam = sorted(set(com_box) - set(inv["lap_id"]))
        if faltam:
            raise SystemExit(f"PARADO: voltas fora do inventario: {faltam}")
        inv.loc[inv["lap_id"].isin(com_box), "box"] = True
    periodos = {}
    for sid in gravacoes:
        g = inv[inv["session_id"] == sid]
        ini = pd.to_numeric(g["inicio_epoch_s"], errors="coerce").min()
        fim = pd.to_numeric(g["fim_epoch_s"], errors="coerce").max()
        periodos[sid] = {"inicio": recording_start(sid).isoformat(),
                         "duracao_s": float(fim - ini) if np.isfinite(ini) and np.isfinite(fim) else 0.0}
    # Como a tela Evolucao: so as gravacoes com alguma volta valida (as que entram no store)
    # formam e dao nome as sessoes. Uma gravacao sem volta valida entra na sessao de que fica a
    # ate 3 h; sem nenhuma por perto, fica numa sessao propria, marcada.
    com_valida = set(inv[inv["valid"].astype(bool)]["session_id"])
    sessao_de = group_sessions({s: p for s, p in periodos.items() if s in com_valida})
    for sid in sorted(set(periodos) - com_valida):
        ini = datetime.fromisoformat(periodos[sid]["inicio"])
        perto = [o for o in com_valida
                 if abs((datetime.fromisoformat(periodos[o]["inicio"]) - ini).total_seconds()) <= 3 * 3600
                 + max(periodos[o]["duracao_s"], periodos[sid]["duracao_s"])]
        sessao_de[sid] = sessao_de[sorted(perto)[0]] if perto else f"{sid[:10]} (sem volta válida)"
    inv["origem_hist"], inv["origem_fonte_hist"] = origem_historico(inv)
    info = {sid: ferramentas_da_gravacao(sid, gravacoes[sid]) for sid in gravacoes}
    v, sessoes, respostas, item3 = calcular(classificar(inv, "origem_hist"), sessao_de, info, gravacoes, periodos)
    _v_ind, sessoes_ind, respostas_ind, item3_ind = calcular(classificar(inv, "origem_ind"), sessao_de, info, gravacoes,
                                                             periodos)

    # a rodada pela regra do radio contra os resumos gravados (onde existem)
    conferencia_rodada = []
    for sid in sorted(gravacoes):
        arq = RADIO / f"{sid}.jsonl"
        if not arq.exists():
            continue
        resumos = []
        for linha in arq.read_text(encoding="utf-8").splitlines():
            try:
                m = json.loads(linha)
            except json.JSONDecodeError:
                continue
            if m.get("origem") == "resumo" and m.get("tempoS"):
                resumos.append((float(m["tempoS"]), "rodada" in str(m.get("detalhe") or "")))
        g = v[(v["session_id"] == sid) & v["completa"]]
        for r in g.itertuples():
            par = [x for x in resumos if abs(x[0] - r.tempo_s) < 0.15]
            if par:
                conferencia_rodada.append({"lap_id": r.lap_id, "tempo": m_ss(r.tempo_s), "rodada_aqui": bool(r.rodada),
                                           "rodada_no_radio": par[0][1], "perda_max_s": numero(r.perda_max_s)})
    concordam = sum(1 for c in conferencia_rodada if c["rodada_aqui"] == c["rodada_no_radio"])

    voltas_out = v[["lap_id", "session_id", "sessao", "grupo", "sequence", "lap_number", "origem_ind", "origem_hist",
                    "origem_fonte_hist", "valid",
                    "reasons", "box", "completa", "conta_no_store", "limpa", "rodada", "perda_max_s", "tempo_s",
                    "tempo_jogo_s", "relogio_suspeito", "duplicada_de", "na_faixa"]].copy()
    resultado = {
        "pedido": "55, Parte D e estudo da consistência (03/12)",
        "gerado_em": datetime.now().isoformat(timespec="seconds"),
        "regras": {
            "minha": ("origem humano pela anotação do piloto onde ele anotou (anotação de sessão de 04/10 23h51 a 13/10 e "
                      "rótulos volta a volta de 04/10), e pelo isAIControlled no resto: a decisão do Eduardo de 03/12, 14h49 "
                      "('Com as anotações'). A conta só pelo isAIControlled está em so_pelo_indicador"),
            "completa": f"minha, cobre a pista (faltam no máximo {LIMITE_FALTAM_M:.0f} m) e não passa pelo box (ai_detector.pit_lap)",
            "limpa": "completa, válida e única no store v2, relógio conferido e não suspeito, equipamento atual, sem rodada",
            "rodada": f"alguma das 14 curvas perdeu mais de {PERDA_DE_RODADA_S:.1f} s contra a volta do modelo (1:24,552)",
            "tempo": "lap_time_s: a grade com o relógio zerado na linha (régua do store v2 e da tela Evolução)",
            "faixa": f"completas a até {FAIXA_S:.3f} s da mediana das limpas da própria sessão",
            "bootstrap": f"semente {SEMENTE}, {REAMOSTRAGENS} reamostragens, voltas sorteadas dentro de cada grupo, percentis",
            "sessao": "as gravações juntadas como na tela Evolução (group_sessions, pausa de 3 h)",
        },
        "ferramentas": FERRAMENTAS,
        "gravacoes_fora": fora,
        "sessoes": sessoes,
        "respostas": respostas,
        "parte_d_item_3": item3,
        "so_pelo_indicador": {
            "nota": "a mesma conta so com o isAIControlled (sem as anotacoes), para comparar",
            "respostas": respostas_ind, "parte_d_item_3": item3_ind,
            "sessoes": {k: {c: x[c] for c in ("minhas_que_contam_no_store", "melhor_store_s", "mediana_store_s",
                                              "completas", "limpas", "taxa_limpas", "fracao_na_faixa")}
                        for k, x in sessoes_ind.items()},
        },
        "conferencia_da_rodada_com_o_radio": {"voltas_pareadas": len(conferencia_rodada), "concordam": concordam,
                                              "discordam": [c for c in conferencia_rodada if c["rodada_aqui"] != c["rodada_no_radio"]]},
        "conferencia_tela_evolucao": conferir_evolucao(v, sessoes),
    }
    # o arquivo completo fica na pasta de trabalho; o do repositorio sai sem os tempos do protocolo
    (trabalho / "historico_completo.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=1, default=str),
                                                     encoding="utf-8")
    publico = json.loads(json.dumps(resultado, ensure_ascii=False, default=str))
    mascaradas = {sessao_de[s] for s in MASCARADAS if s in sessao_de}
    for nome in mascaradas:
        for campo in CAMPOS_DE_TEMPO:
            publico["sessoes"][nome][campo] = "retido até a análise da prática (ADR 0035, item 12)"
        for campo in ("melhor_store_s", "mediana_store_s", "fracao_na_faixa"):
            publico["so_pelo_indicador"]["sessoes"][nome][campo] = "retido até a análise da prática (ADR 0035, item 12)"
    for bloco in (publico["respostas"], publico["so_pelo_indicador"]["respostas"]):
        bloco["comparacoes"] = [c for c in bloco["comparacoes"]
                                if not any(g.startswith("linha de base") for g in c["grupo_b"] + c["grupo_a"])]
    publico["conferencia_da_rodada_com_o_radio"]["discordam"] = [
        c for c in publico["conferencia_da_rodada_com_o_radio"]["discordam"]
        if not any(c["lap_id"].startswith(m) for m in MASCARADAS)]
    publico["sessoes_retidas"] = sorted(mascaradas)
    saida.write_text(json.dumps(publico, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    voltas_out.to_csv(trabalho / "voltas.csv", index=False, encoding="utf-8")
    print("sessoes:", len(sessoes), "| voltas:", len(v), "| completas:", int(v["completa"].sum()),
          "| limpas:", int(v["limpa"].sum()))


if __name__ == "__main__":
    main()
