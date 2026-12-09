"""Pedido 52, D.1 das decisoes de 26/11 (item 14.5): junta as rodadas do radio fora do tempo real das 7 sessoes (o
engenheiro ligado, amador, volta inteira, blocos de 1 e de 5 voltas; a voz de verdade, a Daniel) e mede, contra a
gravacao, o que o piloto fez de fato. So leitura das gravacoes.

Por sessao e por bloco:
* **a fala antes da acao:** cada fala de curva (o texto do nivel ou o lembrete) comeca no `sFala` mais a latencia de
  0,1 s e acaba depois da duracao; os segundos e os metros dali ate a acao do piloto naquela passagem (a regra da
  E.3, pelo tipo da ficha). "Antes da curva anterior": o carro, no comeco da fala, antes do comeco do trecho da curva
  anterior (contado dali ate o ponto da curva; a regra do item 1); "dentro da curva anterior": depois do comeco do
  trecho dela, mas antes do apice (a curva anterior de pe embaixo no perfil: a retomada e o comeco do trecho);
* **o plano:** em cada plano refeito, quantas curvas do escopo receberam o texto do nivel, o lembrete ou so os bipes
  (a media dos planos e o ultimo);
* **as orientacoes e o debriefing:** os blocos fechados, a orientacao (delta ou box), as repetidas e as que ficaram
  so na janela, onde o debriefing foi dito, os itens ditos e a duracao medida das mensagens do debriefing; quantas
  curvas cada debriefing citou;
* **o retorno:** os medidos depois da curva, os ditos depois da curva (tocados pelo `s`), os que nao couberam (com o
  motivo) e os da linha;
* **os pedidos de mais voltas;**
* **os segundos de fala por volta, antes e depois:** as falas do engenheiro tocadas pelo `s` mais as mensagens
  entregues pela fila do radio, divididas pelas voltas da gravacao. "Antes" e a rodada mais recente da mesma sessao
  com o codigo anterior a 26/11, dita na saida: 13/10 e 21/10, a conferencia de 26/11 depois da decisao (A) (o
  codigo do app 0.10.0; 13/10 com as mesmas chaves, amador, volta inteira, treino de 5; 21/10 com pro, 3 curvas,
  treino de 3); 18/10, 12/11, 20/11 e 21/11, a D.1 de 21/11 (uma curva, molde b); 26/11, a sessao real (o app
  0.10.0 no jogo, amador, uma curva).

Uso (na pasta backend): python <este arquivo> <pasta d1h> <pasta d1e> <pasta d1g> <saida.json>
"""
import json
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

import numpy as np

sys.path.insert(0, ".")
from core.engenheiro import plano as P  # noqa: E402
from core.engenheiro import regras as R  # noqa: E402
from core.radio.janelas import carregar_geometria  # noqa: E402
from ml.data.recordings import Session, iter_laps  # noqa: E402

PASTA, PASTA_E, PASTA_G, SAIDA = (Path(x) for x in sys.argv[1:5])
REPO = Path("..").resolve()
SESSOES = {"2026-10-13": REPO / "recordings" / "2026-10-13_19-24-10_vhe_interlagos",
           "2026-10-18": REPO / "data" / "recordings" / "2026-10-18_12-38-44_vhe_interlagos",
           "2026-10-21": REPO / "data" / "recordings" / "2026-10-21_20-30-54_vhe_interlagos",
           "2026-11-12": REPO / "data" / "recordings" / "2026-11-12_22-57-03_vhe_interlagos",
           "2026-11-20": REPO / "data" / "recordings" / "2026-11-20_19-06-14_vhe_interlagos",
           "2026-11-21": REPO / "data" / "recordings" / "2026-11-21_18-10-46_vhe_interlagos",
           "2026-11-26": REPO / "data" / "recordings" / "2026-11-26_21-49-14_vhe_interlagos"}
REAL_2611 = REPO / "data" / "radio" / "2026-11-26_21-49-14_vhe_interlagos"
ACAO = {"frenagem": "freie", "pé embaixo": R.SEM_TIRAR_O_PE, "alívio": "vire"}
track = carregar_geometria(REPO)
L = float(track.length)
trechos = R.trechos_da_pista(track)
indice = {t.nome: k for k, t in enumerate(trechos)}


def _tipos_das_fichas():
    from core.assisted_analysis import volta_do_modelo as VM
    from core.engenheiro import ficha as F
    from core.engenheiro import marcos as M
    from core.radio.analise import grade

    st = VM.como_volta_do_store(VM.encontrar([REPO], "vhe_interlagos"))
    mc = M.encontrar([REPO], "vhe_interlagos")
    ref = {"grade": grade(st), "tempoS": float(st["tempoS"])}
    return {f["trecho"]: f["tipo"] for f in F.lista_de_fichas(ref, track, trechos, mc["marcos"], M.pontos_de_referencia(mc["marcos"]))}


TIPO = _tipos_das_fichas()


def carregar(pasta):
    for cache in (PASTA / f"{pasta.name}_projetada.npz", PASTA_E / f"{pasta.name}_projetada.npz"):
        if cache.exists():
            return np.load(cache)["q"]
    linhas = []
    for n, lap in enumerate(iter_laps(Session(session_id=pasta.name, directory=pasta, track="vhe_interlagos"))):
        f = lap.frame
        s, _ = track.project(np.c_[f["x"].to_numpy(float), f["z"].to_numpy(float)])
        linhas.append(np.c_[f["timestamp_s"].to_numpy(float), np.asarray(s, float), f["speed_kmh"].to_numpy(float),
                            np.nan_to_num(f["throttle"].to_numpy(float)), np.nan_to_num(f["brake"].to_numpy(float)),
                            np.full(len(f), n)])
    q = np.vstack(linhas)
    q = q[np.isfinite(q[:, 0])]
    np.savez(PASTA / f"{pasta.name}_projetada.npz", q=q)
    return q


class Sessao:
    def __init__(self, q, t0):
        ordem = np.argsort(q[:, 0])
        self.T, self.S, self.V, self.A, self.F, self.N = (q[ordem, 0] - t0, q[ordem, 1], q[ordem, 2], q[ordem, 3],
                                                          q[ordem, 4], q[ordem, 5].astype(int))

    def passou(self, alvo, desde, limite=120.0):
        i0 = max(int(np.searchsorted(self.T, desde)), 1)
        for i in range(i0, len(self.T)):
            if self.T[i] - desde > limite:
                return None
            a, b = self.S[i - 1], self.S[i]
            anda = (b - a) % L
            if anda > 200 or anda <= 0:
                continue
            falta = (alvo - a) % L
            if falta <= anda:
                return float(self.T[i - 1] + falta / anda * (self.T[i] - self.T[i - 1]))
        return None

    def s_em(self, t):
        return float(self.S[min(int(np.searchsorted(self.T, t)), len(self.T) - 1)])

    def acao(self, trecho, acao, desde):
        """A acao do piloto na passagem do trecho cujo apice vem depois de `desde` (a regra da E.3, com o alivio de
        10 m ou mais da emenda de 21/11; a mesma da D.1 de 21/11)."""
        k = indice[trecho]
        tr = trechos[k]
        t_ap = self.passou(float(tr.apice_s), desde)
        if t_ap is None:
            return None, None
        ancora = None
        t = t_ap - 30.0
        while True:
            x = self.passou(R.inicio_da_busca_da_freada(trechos, k) % L, t, limite=30.0)
            if x is None or x > t_ap:
                break
            ancora, t = x, x + 0.5
        ancora = max(desde, t_ap - 30.0) if ancora is None else ancora
        idx = np.flatnonzero((self.T >= ancora) & (self.T <= t_ap))
        if acao == R.SEM_TIRAR_O_PE or not idx.size:
            return self.passou(float(tr.entrada_s), ancora), "entrada"
        if acao == "freie" and self.F[idx[0]] >= R.FREIO_DA_FREADA:
            j = idx[0]
            while j > 0 and self.F[j - 1] >= R.FREIO_DA_FREADA:
                j -= 1
            return float(self.T[j]), "frenagem"
        freio = self.F[idx] >= R.FREIO_DA_FREADA
        h = np.flatnonzero(freio)
        if acao != "freie":
            abaixo = self.A[idx] < R.ACELERADOR_DA_RETOMADA
            for j in range(len(idx)):
                if freio[j]:
                    break
                if abaixo[j] and (j == 0 or not abaixo[j - 1]):
                    fim = j
                    while fim + 1 < len(idx) and abaixo[fim + 1]:
                        fim += 1
                    if (self.S[idx[fim]] - self.S[idx[j]]) % L >= R.ALIVIO_MINIMO_M:
                        return float(self.T[idx[j]]), "alívio"
        if h.size:
            return float(self.T[idx[h[0]]]), "frenagem"
        return self.passou(float(tr.entrada_s), ancora), "entrada"


_ZERO = datetime.fromtimestamp(86400.0)          # o Windows nao aceita `timestamp()` perto de 1970


def resumo(xs):
    xs = [x for x in xs if x is not None]
    if not xs:
        return {"n": 0, "min": None, "mediana": None, "max": None}
    return {"n": len(xs), "min": round(min(xs), 2), "mediana": round(float(np.median(xs)), 2), "max": round(max(xs), 2)}


def falas_tocadas(reg, tipos=("ficha", "lembrete", "retorno")):
    """As falas do engenheiro tocadas pelo `s` (as linhas com `fala` e `voz`), uma por fala e instante."""
    vistas = {}
    for x in reg:
        if x.get("tipo") in tipos and x.get("fala") and x.get("voz"):
            vistas[(round(float(x.get("t") or 0.0), 2), x["fala"])] = x
    return list(vistas.values())


def segundos(reg, mensagens, voltas, origem):
    eng = sum(float(x.get("duracaoS") or 0.0) for x in falas_tocadas(reg))
    fila_eng = sum(float(m.get("duracaoS") or 0.0) for m in mensagens if m.get("origem") == "engenheiro")
    resto = sum(float(m.get("duracaoS") or 0.0) for m in mensagens if m.get("origem") != "engenheiro")
    total = eng + fila_eng + resto
    return {"origem": origem, "voltasDaGravacao": voltas, "falasPeloSS": round(eng, 1), "filaDoEngenheiroS": round(fila_eng, 1),
            "restoDoRadioS": round(resto, 1),
            "porVolta": {"engenheiro": round((eng + fila_eng) / voltas, 1), "restoDoRadio": round(resto / voltas, 1),
                         "total": round(total / voltas, 1)}}


def antes_de(nome, voltas):
    if nome == "2026-11-26":
        reg = [json.loads(x) for x in REAL_2611.with_suffix(".engenheiro.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
        msg = [json.loads(x) for x in REAL_2611.with_suffix(".jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
        return segundos(reg, msg, voltas, "a sessão real (o app 0.10.0 no jogo, amador, uma curva)")
    g = {"2026-10-13": "2026-10-13_amador_inteira_treino5.json", "2026-10-21": "2026-10-21_pro_algumas_treino3.json"}.get(nome)
    if g and (PASTA_G / g).exists():
        b = json.loads((PASTA_G / g).read_text(encoding="utf-8"))
        return segundos(b.get("registroDoEngenheiro") or [], b["mensagens"], voltas,
                        f"a conferência de 26/11 depois da decisão (A), {g.replace('.json', '')}")
    arq = PASTA_E / f"{nome}_com.json"
    if arq.exists():
        b = json.loads(arq.read_text(encoding="utf-8"))
        return segundos(b.get("registroDoEngenheiro") or [], b["mensagens"], voltas, "a D.1 de 21/11 (uma curva, molde b)")
    return None


saida = {"regras": __doc__, "sessoes": {}}
for nome, pasta in SESSOES.items():
    q = None
    for x in (1, 5):
        arq = PASTA / f"{nome}_bloco{x}.json"
        if not arq.exists():
            continue
        com = json.loads(arq.read_text(encoding="utf-8"))
        if q is None:
            q = carregar(pasta)
        ses = Sessao(q, float(com["t0"]))
        voltas = len(set(ses.N.tolist()))
        reg = com.get("registroDoEngenheiro") or []
        # a fala antes da acao
        falas, antes_da_anterior, dentro_da_anterior = [], [], []
        for f in falas_tocadas(reg, ("ficha", "lembrete")):
            k = indice[f["trecho"]]
            ini = float(f.get("t") or 0.0) + P.LATENCIA_NO_JOGO_S
            fim = ini + float(f.get("duracaoS") or 0.0)
            t_acao, tipo = ses.acao(f["trecho"], ACAO[TIPO[f["trecho"]]], ini)
            seg = met = None
            if t_acao is not None:
                seg = round(t_acao - fim, 2)
                met = round((ses.s_em(t_acao) - ses.s_em(fim)) % L, 1) if t_acao >= fim else -round((ses.s_em(fim) - ses.s_em(t_acao)) % L, 1)
            j = P.curva_anterior(trechos, k)
            ini_j, ap = float(trechos[j].inicio_s), float(trechos[j].apice_s)
            s_carro = float(f.get("sCarro") or 0.0)
            ponto = float(f.get("sPonto") or trechos[k].entrada_s)
            caso = {"trecho": f["trecho"], "sCarro": s_carro, "curvaAnterior": trechos[j].nome,
                    "inicioDaAnterior": round(ini_j, 1), "apiceDaAnterior": round(ap, 1), "sIniDoTrecho": f.get("sIniDoTrecho")}
            if (s_carro - ini_j) % L > (ponto - ini_j) % L:
                antes_da_anterior.append(caso)
            elif (s_carro - ini_j) % L < (ap - ini_j) % L:
                dentro_da_anterior.append(caso)
            falas.append({"tipo": f["tipo"], "trecho": f["trecho"], "duracaoS": f.get("duracaoS"), "sFala": f.get("sFala"),
                          "sIniDoTrecho": f.get("sIniDoTrecho"), "ateASuaAcaoS": seg, "ateASuaAcaoM": met, "aSuaAcao": tipo})
        # o plano: o texto do nivel, o lembrete ou so os bipes
        planos = [x for x in reg if x.get("tipo") == "plano" and isinstance(x.get("curvas"), dict)]
        contas = [Counter(c.get("fala") for c in p["curvas"].values()) for p in planos]
        media = {t: round(float(np.mean([c.get(t, 0) for c in contas])), 1) for t in ("ficha", "lembrete", "só bipes")} if contas else {}
        motivos = Counter(m for p in planos for c in p["curvas"].values() for m in (c.get("motivo") or "").split("; ") if m)
        # as orientacoes e o debriefing
        fins = [x for x in reg if x.get("tipo") == "bloco" and x.get("evento") == "fim"]
        orient = [x for x in reg if x.get("tipo") == "orientacao"]
        debs = [x for x in reg if x.get("tipo") == "debriefing"]
        msgs_deb = [m for m in com["mensagens"] if "debriefing" in str(m.get("titulo") or "")]
        msgs_or = [m for m in com["mensagens"] if "orientação" in str(m.get("titulo") or "")]
        # o retorno
        medidos = [x for x in reg if x.get("tipo") == "retorno" and "agendado" in x]
        tocados = falas_tocadas(reg, ("retorno",))
        na_linha = [x for x in reg if x.get("tipo") == "retorno na linha"]
        msgs_ret = [m for m in com["mensagens"] if "retorno" in str(m.get("titulo") or "")]
        pedidos = [x for x in reg if x.get("tipo") == "pedido de mais voltas"]
        analises_fora = [x for x in reg if x.get("tipo") == "analise das voltas"]
        trocas_de_voz = [x for x in reg if x.get("tipo") == "voz"]
        saida["sessoes"].setdefault(nome, {})[f"bloco{x}"] = {
            "voltasDaGravacao": voltas,
            "voltasQueContam": [y.get("volta") for y in reg if y.get("tipo") == "volta"],
            "falas": {"ficha": sum(1 for f in falas if f["tipo"] == "ficha"), "lembrete": sum(1 for f in falas if f["tipo"] == "lembrete"),
                      "ateASuaAcaoS": resumo([f["ateASuaAcaoS"] for f in falas]),
                      "ateASuaAcaoM": resumo([f["ateASuaAcaoM"] for f in falas]),
                      "abaixoDe3S": sum(1 for f in falas if f["ateASuaAcaoS"] is not None and f["ateASuaAcaoS"] < 3.0),
                      "depoisDaAcao": sum(1 for f in falas if f["ateASuaAcaoS"] is not None and f["ateASuaAcaoS"] < 0),
                      "antesDaCurvaAnterior": antes_da_anterior,
                      "dentroDaCurvaAnteriorAntesDoApice": len(dentro_da_anterior),
                      "dentroDaCurvaAnteriorPorCurva": Counter(f"{c['curvaAnterior']}->{c['trecho']}" for c in dentro_da_anterior),
                      "porCurva": Counter(f["trecho"] for f in falas)},
            "plano": {"planos": len(planos), "mediaPorPlano": media,
                      "ultimo": dict(contas[-1]) if contas else {}, "motivos": dict(motivos.most_common(6))},
            "blocos": {"fechados": len(fins),
                       "orientacoes": Counter(y.get("orientacao") for y in fins),
                       "volumeEstimadoS": resumo([y.get("volumeS") for y in fins]),
                       "curvasCitadas": resumo([sum(1 for i in y.get("itens") or [] if i.get("tipo") == "curva") for y in fins]),
                       "retornosNoDebriefing": resumo([sum(1 for i in y.get("itens") or [] if i.get("tipo") == "retorno") for y in fins]),
                       "repetidas": sum(1 for y in orient if y.get("evento") == "repetida"),
                       "soNaJanela": sum(1 for y in orient if "fica na janela" in str(y.get("evento"))),
                       "entregues": Counter(y.get("onde") for y in debs),
                       "itensDitos": resumo([y.get("ditos") for y in debs]),
                       "mensagensDoDebriefing": len(msgs_deb),
                       "duracaoMedidaDoDebriefingS": round(sum(float(m.get("duracaoS") or 0) for m in msgs_deb), 1),
                       "orientacoesDitas": len(msgs_or)},
            "retorno": {"medidos": len(medidos), "agendados": sum(1 for y in medidos if y.get("agendado")),
                        "ditosDepoisDaCurva": len(tocados),
                        "naoCouberam": Counter(y.get("motivo") for y in medidos if not y.get("agendado")),
                        "naLinha": len(na_linha), "mensagensDaLinhaDitas": len(msgs_ret)},
            "pedidosDeMaisVoltas": Counter(y.get("motivo") for y in pedidos),
            "analisesDasVoltasForaDaFila": len(analises_fora),
            "trocasDeVoz": trocas_de_voz,
            "pendentesNoFim": com.get("pendentesNoFim"),
            "segundosDeFala": {"antes": antes_de(nome, voltas),
                               "depois": segundos(reg, com["mensagens"], voltas, "esta rodada")},
            "exemplos": {"debriefing": (fins[-1].get("itens") or [])[:6] if fins else [],
                         "retornos": [y.get("texto") for y in medidos[:4]]},
        }
SAIDA.write_text(json.dumps(saida, ensure_ascii=False, indent=1, default=lambda o: dict(o)), encoding="utf-8")
for nome, por in saida["sessoes"].items():
    for b, d in por.items():
        f, bl, r = d["falas"], d["blocos"], d["retorno"]
        print(nome, b, "| contam", len(d["voltasQueContam"]), "| fichas", f["ficha"], "lembretes", f["lembrete"],
              "| acao s", f["ateASuaAcaoS"], "m", f["ateASuaAcaoM"], "<3s", f["abaixoDe3S"], "antes da anterior",
              len(f["antesDaCurvaAnterior"]), "dentro dela", f["dentroDaCurvaAnteriorAntesDoApice"],
              dict(f["dentroDaCurvaAnteriorPorCurva"]))
        print("   plano media", d["plano"]["mediaPorPlano"], "| blocos", bl["fechados"], dict(bl["orientacoes"]),
              "vol", bl["volumeEstimadoS"], "curvas", bl["curvasCitadas"], "| rep", bl["repetidas"], "janela", bl["soNaJanela"],
              "entregues", dict(bl["entregues"]), "deb s", bl["duracaoMedidaDoDebriefingS"])
        print("   retorno", r["medidos"], "ag", r["agendados"], "ditos", r["ditosDepoisDaCurva"], "linha", r["naLinha"],
              dict(r["naoCouberam"]), "| pedidos", dict(d["pedidosDeMaisVoltas"]), "| analises fora", d["analisesDasVoltasForaDaFila"])
        a = d["segundosDeFala"]["antes"]
        print("   fala/volta antes", a and a["porVolta"], "depois", d["segundosDeFala"]["depois"]["porVolta"], "| pend", d["pendentesNoFim"])
