"""Pedido 57, Parte C: a serie temporal interrompida (ADR 0036, item 2), sem dirigir.

Le a leitura das gravacoes do pedido 55 (o cache de `historico_55_ler.py`, copiado para
a pasta de trabalho) e usa as regras do pedido 55 sem reescrever: importa
`historico_55_analise` (carregar, classificar, a origem com as anotacoes) e junta as
gravacoes como a tela Evolucao (`group_sessions`), como o `main()` do 55.

* **as voltas da serie:** as minhas limpas das sessoes de 04/10 a 26/11 (pela data do
  nome da sessao), sem as demonstracoes (nenhuma no cache) e sem 02/12 e 03/12;
* **o eixo da pratica:** quantas voltas minhas (origem `humano` com as anotacoes, todas as
  gravadas, sem as duplicatas) vieram antes, na ordem da gravacao e da `sequence`;
  ln(n), ou ln(n + 1) em todas se alguma limpa tiver n = 0;
* **o modelo:** tempo = a + b ln(voltas) + c S, minimos quadrados; S = 1 nas sessoes de
  18/10 em diante;
* **o intervalo:** bootstrap das sessoes inteiras (as com pelo menos uma limpa), dentro de
  cada periodo, 10.000 vezes, semente 57, percentis; "nao estimavel" com mais de 1% de
  reamostragens que falham;
* **as sensibilidades:** o eixo em dias (desde 01/10 00h00); so pelo isAIControlled (o eixo
  da pratica continua o principal); dois saltos (18/10 e 20/11, tres periodos); a mediana
  por sessao.

Uso:
  python -I efeito_57_serie.py <pasta de trabalho> <json de saida> <figura .png> <json do historico do 55>
         <json da pratica do 55>
"""
from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import historico_55_analise as H  # noqa: E402  (aponta o config para a pasta principal)

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from ml.comparison.evolution import group_sessions  # noqa: E402
from ml.data.store_v2 import recording_start  # noqa: E402

SEMENTE = 57
N = 10_000
INICIO, FIM = "2026-10-04", "2026-11-26"
SALTO_1, SALTO_2 = "2026-10-18", "2026-11-20"
ORIGEM_DOS_DIAS = datetime(2026, 10, 1)
LIMITE_DE_FALHAS = 0.01


def num(v, casas=3):
    return None if v is None or not np.isfinite(v) else round(float(v), casas)


# ------------------------------------------------------------ as voltas ---

def sessoes_como_o_55(inv: pd.DataFrame, gravacoes: dict) -> tuple:
    """O agrupamento do `main()` do 55, linha a linha (as gravacoes sem volta valida vao para a vizinha)."""
    periodos = {}
    for sid in gravacoes:
        g = inv[inv["session_id"] == sid]
        ini = pd.to_numeric(g["inicio_epoch_s"], errors="coerce").min()
        fim = pd.to_numeric(g["fim_epoch_s"], errors="coerce").max()
        periodos[sid] = {"inicio": recording_start(sid).isoformat(),
                         "duracao_s": float(fim - ini) if np.isfinite(ini) and np.isfinite(fim) else 0.0}
    com_valida = set(inv[inv["valid"].astype(bool)]["session_id"])
    sessao_de = group_sessions({s: p for s, p in periodos.items() if s in com_valida})
    for sid in sorted(set(periodos) - com_valida):
        ini = datetime.fromisoformat(periodos[sid]["inicio"])
        perto = [o for o in com_valida
                 if abs((datetime.fromisoformat(periodos[o]["inicio"]) - ini).total_seconds()) <= 3 * 3600
                 + max(periodos[o]["duracao_s"], periodos[sid]["duracao_s"])]
        sessao_de[sid] = sessao_de[sorted(perto)[0]] if perto else f"{sid[:10]} (sem volta válida)"
    return sessao_de, periodos


def eixo_da_pratica(v: pd.DataFrame) -> pd.DataFrame:
    """Quantas voltas minhas (origem do historico, todas, sem duplicatas) vieram antes de cada volta."""
    v = v.copy()
    v["_inicio_gravacao"] = v["session_id"].map(recording_start)
    v = v.sort_values(["_inicio_gravacao", "sequence"], kind="mergesort").reset_index(drop=True)
    minha_conta = ((v["origem_hist"] == "humano") & v["duplicada_de"].isna()).astype(int)
    v["minha_conta_no_eixo"] = minha_conta.astype(bool)
    v["voltas_antes"] = minha_conta.cumsum() - minha_conta
    # o relogio do piloto: o inicio da gravacao pelo nome mais o tempo desde o primeiro quadro dela
    ini = pd.to_numeric(v["inicio_epoch_s"], errors="coerce")
    zero = ini.groupby(v["session_id"]).transform("min")
    v["inicio_volta"] = v["_inicio_gravacao"] + pd.to_timedelta(ini - zero, unit="s")
    v["dias"] = (v["inicio_volta"] - ORIGEM_DOS_DIAS).dt.total_seconds() / 86400.0
    return v


def periodo(data: str, dois_saltos=False) -> str:
    if data < SALTO_1:
        return "antes de 18/10"
    if dois_saltos and data >= SALTO_2:
        return "de 20/11 em diante"
    return "de 18/10 a 19/11" if dois_saltos else "de 18/10 em diante"


# --------------------------------------------------------------- modelo ---

def ajustar(x: np.ndarray, y: np.ndarray, saltos: list) -> np.ndarray | None:
    X = np.column_stack([np.ones_like(x), x] + saltos)
    if np.linalg.matrix_rank(X) < X.shape[1]:
        return None
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    return coef


def bootstrap_sessoes(pontos: pd.DataFrame, col_x: str, cols_s: list, col_periodo: str, nomes: list) -> dict:
    """Ajuste e bootstrap das sessoes inteiras dentro de cada periodo (ADR 0036, item 2.4)."""
    y = pontos["tempo_s"].to_numpy(float)
    x = pontos[col_x].to_numpy(float)
    saltos = [pontos[c].to_numpy(float) for c in cols_s]
    coef = ajustar(x, y, saltos)
    res = {"n_voltas_ou_pontos": int(len(pontos)), "n_sessoes": int(pontos["sessao"].nunique())}
    if coef is None:
        res.update({"veredito": "não estimável", "motivo": "a matriz do modelo é singular"})
        return res
    resid = y - np.column_stack([np.ones_like(x), x] + saltos) @ coef
    res["coeficientes"] = {n: num(c, 4) for n, c in zip(nomes, coef)}
    res["desvio_do_residuo_s"] = num(np.std(resid, ddof=len(coef)), 3)

    blocos = {}
    for sessao, g in pontos.groupby("sessao", sort=True):
        blocos[sessao] = (g[col_x].to_numpy(float), g["tempo_s"].to_numpy(float),
                          [g[c].to_numpy(float) for c in cols_s], g[col_periodo].iloc[0])
    por_periodo = {}
    for s, b in blocos.items():
        por_periodo.setdefault(b[3], []).append(s)
    res["sessoes_por_periodo"] = {p: len(v) for p, v in sorted(por_periodo.items())}
    rng = np.random.default_rng(SEMENTE)
    amostras, falhas = [], 0
    ordem = sorted(por_periodo)
    for _ in range(N):
        escolhidas = []
        for p in ordem:
            lista = por_periodo[p]
            escolhidas.extend(lista[i] for i in rng.integers(0, len(lista), size=len(lista)))
        xb = np.concatenate([blocos[s][0] for s in escolhidas])
        yb = np.concatenate([blocos[s][1] for s in escolhidas])
        sb = [np.concatenate([blocos[s][2][k] for s in escolhidas]) for k in range(len(cols_s))]
        cb = ajustar(xb, yb, sb)
        if cb is None:
            falhas += 1
            continue
        amostras.append(cb)
    res["reamostragens_descartadas"] = falhas
    if falhas > LIMITE_DE_FALHAS * N:
        res.update({"veredito": "não estimável", "motivo": f"{falhas} de {N} reamostragens com a matriz singular"})
        return res
    a = np.array(amostras)
    res["ic95"] = {n: [num(np.percentile(a[:, k], 2.5), 4), num(np.percentile(a[:, k], 97.5), 4)]
                   for k, n in enumerate(nomes)}
    vereditos = {}
    for n in nomes[2:]:
        lo, hi = res["ic95"][n]
        vereditos[n] = ("confirmado: mais rápido com o sistema" if hi < 0 else
                        "mais lento com o sistema" if lo > 0 else "não confirmado (o intervalo contém o zero)")
    res["vereditos"] = vereditos
    return res


# --------------------------------------------------------- conferencia ---

def conferir_com_o_55(v: pd.DataFrame, json_55: Path, json_pratica: Path) -> dict:
    """ADR 0036, item 2.7. A pratica de 03/12 (lida pelo 55 depois do historico) nao esta no JSON do
    historico: ela e conferida contra o JSON da pratica do 55 (voltas gravadas, completas e limpas)."""
    d55 = json.loads(json_55.read_text(encoding="utf-8"))["sessoes"]
    pratica = json.loads(json_pratica.read_text(encoding="utf-8"))
    voltas_pr = pratica["voltas"]["pratica"]
    linhas, diferencas = [], []
    for nome, g in v.groupby("sessao", sort=True):
        r = H.resumo_sessao(g)
        aqui = {"voltas_gravadas": r["voltas_gravadas"], "voltas_ia_ou_mistas_todas": r["voltas_ia_ou_mistas_todas"],
                "completas": r["completas"], "limpas": r["limpas"],
                "minhas_que_contam_no_store": r["minhas_que_contam_no_store"]}
        if nome in d55:
            fonte = "historico do 55"
            no_55 = {k: d55[nome].get(k) for k in aqui}
            bate = aqui == no_55
        elif sorted(g["session_id"].unique()) == [pratica["pratica"]]:
            fonte = "pratica do 55 (a sessao foi lida depois do historico)"
            no_55 = {"voltas_gravadas": len(voltas_pr), "completas": sum(bool(x["completa"]) for x in voltas_pr),
                     "limpas": sum(bool(x["limpa"]) for x in voltas_pr)}
            bate = all(aqui[k] == no_55[k] for k in no_55)
        else:
            fonte, no_55, bate = "ausente nos dois JSONs do 55", None, False
        linhas.append({"sessao": nome, "fonte": fonte, "aqui": aqui, "no_55": no_55, "bate": bate,
                       "minhas_no_eixo": int(g["minha_conta_no_eixo"].sum())})
        if not bate:
            diferencas.append(nome)
    return {"sessoes": linhas, "diferencas": diferencas, "bate": not diferencas,
            "sessoes_so_no_55": sorted(set(d55) - set(v["sessao"]))}


# ---------------------------------------------------------------- main ---

def main():
    trabalho, saida, figura, json_55, json_pratica = (Path(a) for a in sys.argv[1:6])
    if H.acs_aberto():
        raise SystemExit("PARADO: o acs.exe esta aberto; rode de novo quando ele fechar")
    inv, gravacoes, _fora = H.carregar(trabalho)
    sessao_de, _periodos = sessoes_como_o_55(inv, gravacoes)
    inv["origem_hist"], inv["origem_fonte_hist"] = H.origem_historico(inv)
    v = H.classificar(inv, "origem_hist")
    v_ind = H.classificar(inv, "origem_ind")
    v["sessao"] = v["session_id"].map(sessao_de)
    v["limpa_so_indicador"] = v_ind["limpa"].to_numpy()
    v = eixo_da_pratica(v)

    conferencia = conferir_com_o_55(v, json_55, json_pratica)
    if not conferencia["bate"]:
        saida.write_text(json.dumps({"parado": "C.2: as contagens nao batem com o 55", "conferencia": conferencia},
                                    ensure_ascii=False, indent=1, default=str), encoding="utf-8")
        raise SystemExit(f"PARADO em C.2: diferencas em {conferencia['diferencas']}")

    data = v["sessao"].str[:10]
    na_janela = (data >= INICIO) & (data <= FIM) & ~v["sessao"].str.contains("sem volta", na=False)
    v["data_sessao"] = data
    v["S"] = (data >= SALTO_1).astype(float)
    v["S2"] = (data >= SALTO_2).astype(float)
    v["periodo"] = data.map(periodo)
    v["periodo_3"] = data.map(lambda d: periodo(d, True))

    serie = v[na_janela & v["limpa"]].copy()
    usa_mais_um = bool((serie["voltas_antes"] == 0).any())
    desloc = 1 if usa_mais_um else 0
    v["x_voltas"] = np.log(v["voltas_antes"].astype(float) + desloc)
    v["x_dias"] = np.log(v["dias"].astype(float))
    serie = v[na_janela & v["limpa"]].copy()
    serie_ind = v[na_janela & v["limpa_so_indicador"]].copy()

    nomes1 = ["a", "b", "c"]
    principal = bootstrap_sessoes(serie, "x_voltas", ["S"], "periodo", nomes1)
    sens_dias = bootstrap_sessoes(serie, "x_dias", ["S"], "periodo", nomes1)
    sens_ind = bootstrap_sessoes(serie_ind, "x_voltas", ["S"], "periodo", nomes1)
    sens_dois = bootstrap_sessoes(serie, "x_voltas", ["S", "S2"], "periodo_3", ["a", "b", "c1", "c2"])
    por_sessao = (serie.groupby("sessao")
                  .agg(tempo_s=("tempo_s", "median"), voltas_antes_mediana=("voltas_antes", "median"),
                       S=("S", "first"), periodo=("periodo", "first"), limpas=("tempo_s", "size"))
                  .reset_index())
    por_sessao["x_voltas"] = np.log(por_sessao["voltas_antes_mediana"].astype(float) + desloc)
    sens_mediana = bootstrap_sessoes(por_sessao, "x_voltas", ["S"], "periodo", nomes1)

    # ------------------------------------------------------- a figura ---
    desenhar(v, serie, principal, desloc, figura)

    voltas_json = [{
        "lap_id": r.lap_id, "sessao": r.sessao, "data": r.data_sessao, "gravacao": r.session_id,
        "sequence": int(r.sequence), "inicio_volta": r.inicio_volta.isoformat(timespec="seconds"),
        "voltas_acumuladas": int(r.voltas_antes), "x_ln": num(r.x_voltas, 5), "dias": num(r.dias, 4),
        "origem": r.origem_hist, "fonte_da_origem": r.origem_fonte_hist, "completa": bool(r.completa),
        "limpa": bool(r.limpa), "limpa_so_indicador": bool(r.limpa_so_indicador),
        "tempo_s": num(r.tempo_s), "periodo": ("sem ferramenta" if r.data_sessao < SALTO_1 else
                                               "rádio e fantasma" if r.data_sessao < SALTO_2 else "engenheiro"),
        "na_serie": bool(r.Index in serie.index),
    } for r in v[na_janela & (v["origem_hist"] == "humano")].itertuples()]   # todas as minhas (C.1)
    coef = principal.get("coeficientes", {})
    sessoes_json = []
    for r in por_sessao.itertuples():
        x = r.x_voltas
        base = coef.get("a", np.nan) + coef.get("b", np.nan) * x
        sessoes_json.append({"sessao": r.sessao, "periodo": r.periodo, "limpas": int(r.limpas),
                             "mediana_limpas_s": num(r.tempo_s), "voltas_acumuladas_mediana": num(r.voltas_antes_mediana, 1),
                             "curva_sem_o_sistema_s": num(base),
                             "modelo_s": num(base + coef.get("c", np.nan) * r.S)})
    resultado = {
        "pedido": "57, Parte C: a série temporal interrompida (ADR 0036, item 2)",
        "gerado_em": datetime.now().isoformat(timespec="seconds"),
        "adr": "0036 (commit 229e8944)",
        "regras": {
            "voltas": f"as minhas limpas (regras do pedido 55, com as anotações) das sessões de {INICIO} a {FIM}",
            "eixo": ("voltas minhas (origem do histórico, todas as gravadas, sem duplicatas) antes da volta, na ordem da "
                     "gravação e da sequence"),
            "eixo_ln": "ln(voltas acumuladas + 1)" if usa_mais_um else "ln(voltas acumuladas)",
            "modelo": "tempo = a + b ln(voltas acumuladas) + c S; S = 1 nas sessões de 18/10 em diante",
            "bootstrap": f"sessões inteiras dentro de cada período, {N} reamostragens, semente {SEMENTE}, percentis",
        },
        "zero_voltas_antes_em_alguma_limpa": usa_mais_um,
        "conferencia_com_o_55": conferencia,
        "voltas_minhas_no_eixo_ate_26_11": int(v[v["data_sessao"] <= FIM]["minha_conta_no_eixo"].sum()),
        "principal": principal,
        "sensibilidades": {"eixo_em_dias": sens_dias, "so_pelo_isAIControlled": sens_ind,
                           "dois_saltos": sens_dois, "mediana_por_sessao": sens_mediana},
        "limpas_so_pelo_indicador_perdidas": int(len(serie) - len(serie[serie["limpa_so_indicador"]])),
        "sessoes": sessoes_json,
        "voltas": voltas_json,
    }
    saida.write_text(json.dumps(resultado, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: resultado[k] for k in ("zero_voltas_antes_em_alguma_limpa", "principal", "sensibilidades")},
                     ensure_ascii=False, indent=1, default=str))


def desenhar(v, serie, principal, desloc, figura: Path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    coef = principal.get("coeficientes")
    fig, ax = plt.subplots(figsize=(16, 9), dpi=100)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")
    cores = {"antes de 18/10": "#4c6ef5", "de 18/10 em diante": "#e8590c"}
    px = serie["voltas_antes"] + desloc          # o eixo do modelo: ln(px)
    for p, g in serie.groupby("periodo"):
        ax.scatter(px[g.index], g["tempo_s"], s=28, color=cores[p], alpha=0.75,
                   label=f"voltas limpas, {p} ({len(g)})", zorder=3)
    if coef:
        n_ini, n_s, n_fim = px.min(), px[serie["S"] == 1].min(), px.max()
        xa = np.linspace(n_ini, n_s, 200)
        xb = np.linspace(n_s, n_fim, 200)
        curva = lambda n: coef["a"] + coef["b"] * np.log(n)  # noqa: E731
        ax.plot(xa, curva(xa), color="#4c6ef5", lw=2.5, label="curva de aprendizado ajustada (sem o sistema)")
        ax.plot(xb, curva(xb), color="#4c6ef5", lw=2, ls="--", label="extensão da curva, sem o sistema")
        ax.plot(xb, curva(xb) + coef["c"], color="#e8590c", lw=2.5,
                label=f"nível com o sistema (c = {coef['c']:+.2f} s)".replace(".", ","))
    # as ferramentas, na voltas acumuladas da primeira volta minha depois de cada data
    for k, f in enumerate(H.FERRAMENTAS[1:]):
        quando = datetime.fromisoformat(f["data"])
        depois = v[(v["inicio_volta"] >= quando)]
        if len(depois):
            n = depois["voltas_antes"].min() + desloc
            ax.axvline(n, color="#868e96", lw=1, ls=":")
            ax.text(n - 2, 0.985 - 0.055 * k, f"{quando:%d/%m}: {f['rotulo']}", transform=ax.get_xaxis_transform(),
                    va="top", ha="right", fontsize=10, color="#495057",
                    bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.85, "pad": 1})
    ax.set_xlim(0, px.max() * 1.03)
    rotulo_x = "voltas acumuladas" + (" + 1" if desloc else "")
    ax.set_xlabel(f"{rotulo_x}: todas as voltas gravadas do piloto antes desta (equipamento de 01/10); "
                  "a curva é a + b·ln(voltas)", fontsize=12)
    ax.set_ylabel("tempo da volta limpa (s)", fontsize=12)
    ax.set_title("Série temporal interrompida: o tempo das voltas limpas contra a prática acumulada (04/10 a 26/11)",
                 fontsize=14)
    ax.grid(True, color="#e9ecef")
    ax.legend(loc="lower left", fontsize=10)
    fig.tight_layout()
    fig.savefig(figura, dpi=100, facecolor="white")


if __name__ == "__main__":
    main()
