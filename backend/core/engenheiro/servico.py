"""O engenheiro dentro do radio (pedido 52, Parte C; ADR 0033, com as emendas de 16/11, 20/11 e 21/11).

Desde 21/11 o engenheiro fala de uma **curva de foco** por vez: a curva em que o piloto mais perde, acima do
ruido do trecho. Ele diz a **ficha** dela uma vez por volta na reta longa antes da curva, um **lembrete** curto
no pedaco livre logo antes, e marca o ponto de frenagem com a **contagem de tres bipes** e a marca no asfalto.

O radio (`core.radio.servico.RadioDoEngenheiro`) chama:

* `nova_sessao(...)`: o foco comeca pelo da ultima sessao nesta pista (`foco_do_registro`);
* `na_linha(...)`, na linha: numa volta que conta, a lista da volta, a conferencia do foco, a troca do foco e o
  plano das falas; numa volta descartada, o motivo (a janela diz "Esperando uma volta que conte");
* `no_quadro(...)`, a cada quadro: devolve as falas planejadas que comecaram agora (o app do jogo toca cada uma
  pelo mesmo `s`, com o audio ja baixado), para a reserva e o corte do feedback;
* `reserva(s)` e `tempo_entre(...)`: onde comeca a reserva da ficha no bloco em que o carro esta e o tempo ate
  la pelo perfil (o feedback tem de acabar antes);
* `estado_publico(...)`: o foco, a ficha e as falas para o app do jogo (`GET /api/radio/engenheiro`).

A ficha esta em `ficha.py`; o plano das falas (o perfil, os pedacos livres, a acao do piloto, a ficha, o
lembrete e a contagem) em `plano.py`. Nada de modelo, store ou coach muda: so le a volta do modelo, os marcos,
o ruido por trecho, as voltas que o radio ja mede e o registro das sessoes anteriores.
"""
from __future__ import annotations

import hashlib
import json
import logging
import os
import threading
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

import numpy as np

from core.radio import vozes as VOZES

from . import explicacao as E
from . import ficha as F
from . import incidente as I
from . import marcos as M
from . import plano as P
from . import acao as A
from . import nomes as N
from . import regras as R
from .. import demonstracao as DEMO

logger = logging.getLogger(__name__)

PISTA = "vhe_interlagos"
VOLTAS_SEM_APLICAR = 3            # ADR 0033, emenda de 21/11, item 4
VOLTAS_A_MAIS = 3                 # decisoes de 26/11, item 11: "Me de mais tres voltas"
ALVO_DO_DELTA_S = 8.0             # item 6 (lacuna): a volta de delta, 3 s acima do limite da volta lenta (5,0 s)
MARGEM_DO_RETORNO_S = 3.0         # item 8 (lacuna): a geracao do audio, a leitura do app do jogo (1 s) e o download
PARADO_KMH = 5.0                  # item 6: os boxes, com o carro parado
# pedido 58 (ADR 0033, emenda de 10/12, item 2)
PARADO_PARA_O_DEBRIEFING_S = 10.0
MESMO_ERRO_S = 15.0               # outro disparo na mesma curva antes disto e o mesmo erro
LIMPAS_PARA_VOLTAR = 2
FOLGA_DA_FRENAGEM_M = 20.0
FRACAO_DA_CHEGADA_LIMPA = 0.85
RECUO_MINIMO_NA_CAUTELA_M = 20.0
ANTES_DA_FRENAGEM_DA_REFERENCIA_M = 80.0   # o piloto freia antes da referencia (34 a 50 m na sessao de 10/12)
TRACADO_PERDIDO_M = 2.5
TRACADO_PERDIDO_S = 0.5
VOLTAS_ENTRE_AVISOS_DE_TRACADO = 2
INTERVALO_ANTES_DA_FALA_S = 0.3   # lacuna do item 8: o retorno acaba 0,3 s antes da fala da curva seguinte
# a decisao de 26/11: a ordem das mensagens do engenheiro na fila do radio (menor na frente; o resumo vale 2)
ORDEM_DO_TREINO, ORDEM_DO_RELATORIO, ORDEM_DA_ANALISE = 0, 1, 1   # 02/12 a tarde: a analise passou de 2 para 1
ACAO_DA_FICHA = {F.FRENAGEM: "freie", F.PE_EMBAIXO: R.SEM_TIRAR_O_PE, F.ALIVIO: "vire"}


def foco_do_registro(pasta: Optional[Path], sessao_atual: Optional[str], ruido: Dict[str, float],
                     pista: str = PISTA) -> Optional[Dict[str, Any]]:
    """ADR 0033, emenda de 21/11, item 5: o foco da ultima sessao nesta pista que tenha volta que conta, pelo
    registro do engenheiro: o foco com que ela terminou (a ultima linha `foco`); sem essa linha (as sessoes
    gravadas antes de 21/11), a curva de maior perda acima do ruido na ultima linha `volta`. None: sem sessao."""
    if pasta is None or not Path(pasta).is_dir():
        return None
    arquivos = sorted(Path(pasta).glob(f"*_{pista}.engenheiro.jsonl"), key=lambda a: a.name, reverse=True)
    for arq in arquivos:
        nome = arq.name[: -len(".engenheiro.jsonl")]
        if sessao_atual and nome >= sessao_atual:
            continue
        voltas, focos = [], []
        try:
            for linha in arq.read_text(encoding="utf-8").splitlines():
                try:
                    d = json.loads(linha)
                except ValueError:
                    continue
                if d.get("tipo") == "volta":
                    voltas.append(d)
                elif d.get("tipo") == "foco":
                    focos.append(d)
        except OSError:
            continue
        if not voltas:
            continue
        if focos and focos[-1].get("trecho"):
            return {"trecho": focos[-1]["trecho"], "sessao": nome, "motivo": "o foco com que a sessão terminou"}
        perdas = voltas[-1].get("perdas") or {}
        acima = [(float(v), t) for t, v in perdas.items()
                 if R.numero_da_curva(t) is not None and v is not None and float(v) > float(ruido.get(t, float("inf")))]
        if acima:
            perda, trecho = max(acima)
            return {"trecho": trecho, "sessao": nome,
                    "motivo": f"a maior perda acima do ruído na última volta que contou ({perda:.2f} s)".replace(".", ",")}
        return None
    return None


class Engenheiro:
    demonstracao = False          # ADR 0033, decisoes de 02/12 (o modo de demonstracao); ligado so pelo construtor
    def __init__(self, track, pista_do_radio, raizes: Callable[[], Sequence[Optional[Path]]],
                 falar_em_segundo_plano: Callable[[str], Any], registrar: Callable[[Dict[str, Any]], None],
                 relogio: Optional[Callable[[], float]] = None, molde: Optional[str] = None, bipe: Optional[bool] = None,
                 volta_atual: Optional[Callable[[], Optional[Dict[str, Any]]]] = None, config_path: Optional[Path] = None,
                 demonstracao: bool = False):
        """`pista_do_radio`: a `analise.Pista` do radio; `falar_em_segundo_plano(fala)`: um futuro que devolve
        (arquivo, duracao); `registrar(linha)`: grava uma linha no `<sessao>.engenheiro.jsonl`. `molde` (a, b ou c)
        e `bipe`: sem eles, `AT_ENGENHEIRO_MOLDE` (padrao b, a escolha de 20/11) e `AT_ENGENHEIRO_BIPE` (padrao ligado)."""
        from core.assisted_analysis import volta_do_modelo as VM
        from core.radio.analise import grade

        self.track = track
        self.pista = pista_do_radio
        self.L = float(track.length)
        self.trechos = R.trechos_da_pista(track)
        self._falar = falar_em_segundo_plano
        self._registrar = registrar
        self.relogio = relogio
        self._lock = threading.RLock()
        # ADR 0033, decisoes de 02/12: na demonstracao, as chaves da D.1 so na memoria (sem ler nem gravar a
        # configuracao), o molde (b) e o ruido das voltas da propria sessao (um piloto novo)
        self.demonstracao = bool(demonstracao)
        self._tempos_da_sessao: List[Dict[str, float]] = []
        if self.demonstracao:
            molde, bipe, config_path = DEMO.MOLDE, True, None
        # ADR 0033, emenda de 20/11, itens 8 e 9
        molde = (molde or os.environ.get("AT_ENGENHEIRO_MOLDE") or P.MOLDE_PADRAO).strip().lower()
        self.molde = molde if molde in P.MOLDES else P.MOLDE_PADRAO
        self.bipe = bool(bipe) if bipe is not None else (
            os.environ.get("AT_ENGENHEIRO_BIPE", "").strip().lower() not in ("desligado", "0", "nao", "não", "false"))
        raizes = list(raizes())
        self.marcos = M.encontrar(raizes, PISTA)
        from .preparar import encontrar_o_ruido
        self.ruido = ({"formato": "demonstracao", "trechos": []} if self.demonstracao
                      else encontrar_o_ruido(raizes, PISTA))
        dados = VM.encontrar(raizes, PISTA)
        self.motivo: Optional[str] = None
        if dados is None:
            self.motivo = VM.SEM_VOLTA_DO_MODELO
        elif self.marcos is None:
            self.motivo = "sem o arquivo dos marcos da pista"
        elif self.ruido is None:
            self.motivo = "sem o ruído por trecho"
        elif dados.get("geometry_id") and dados.get("geometry_id") != getattr(track, "geometry_id", dados.get("geometry_id")):
            self.motivo = "a volta do modelo é de outra geometria"
        self.ativo = self.motivo is None
        self.pontos_dos_marcos = M.pontos_de_referencia(self.marcos["marcos"]) if self.marcos else []
        self.ruido_por_trecho = {t["trecho"]: float(t["ruidoS"]) for t in (self.ruido or {}).get("trechos", [])}
        # ADR 0033, emenda de 16/11, item 4: a busca da freada comeca na saida do trecho anterior (tambem na
        # medida da causa do engenheiro; o feedback do radio continua com a regra do 45)
        self.inicio_da_freada = {t.nome[:3]: R.inicio_da_busca_da_freada(self.trechos, k)
                                 for k, t in enumerate(self.trechos) if t.tem_curva}
        if dados is not None:
            store = VM.como_volta_do_store(dados)
            self.modelo = {"grade": grade(store), "tempoS": float(store["tempoS"]), "origem": "volta_do_modelo",
                           "rotulo": "volta de referência"}
            self.tempos_modelo = R.tempos_dos_trechos(self.modelo["grade"]["elapsed"], self.modelo["tempoS"], track, self.trechos)
            self.blocos = R.blocos_de_voz(self.modelo["grade"], self.modelo["tempoS"], track, self.trechos)
        else:
            self.modelo, self.tempos_modelo, self.blocos = None, None, []
        # ADR 0033, emenda de 16/11, item 1: as retas longas (os blocos de 8,8 s ou mais na volta do modelo)
        self.retas_longas = [b for b in self.blocos if b.get("fim") is not None and (b.get("duracaoS") or 0) >= R.RETA_LONGA_S]
        # o estado da sessao
        self.lista: Dict[str, Dict[str, Any]] = {}
        self.versao = 0
        self.ultima_conferencia: Optional[Dict[str, Any]] = None
        self.melhores: Dict[str, Dict[str, Any]] = {}       # trecho -> {tempoS, grade, total, origem}
        self._audios: Dict[str, Any] = {}                  # fala -> futuro (arquivo, duracao)
        self._s_anterior: Optional[float] = None
        self._sessao: Optional[str] = None
        self.contagem = {"fichas": 0, "lembretes": 0, "falasCaladas": 0}
        # a curva de foco (ADR 0033, emenda de 21/11, itens 3 a 5)
        self.foco: Optional[Dict[str, Any]] = None
        self.ficha: Optional[Dict[str, Any]] = None        # a ficha do foco, com o plano (a ficha, o lembrete, os bipes)
        self.esperando: Optional[str] = None               # o motivo da ultima volta descartada
        # o plano das falas: o perfil, os pedacos livres e as falas (a ficha e o lembrete)
        self.perfil: Optional[P.Perfil] = None
        self.pedacos: List[Dict[str, float]] = []
        self.falas: List[Dict[str, Any]] = []
        self._medidas_no_plano: set = set()
        self._voz_liberada = True
        # o engenheiro que ensina (ADR 0033, decisoes de 22/11)
        self._volta_atual = volta_atual or (lambda: None)
        self.config_path = config_path
        self.config = self._ler_a_config()
        # decisoes de 02/12 a tarde, itens 4 e 5: os nomes oficiais das curvas (o arquivo da pista) e a chave
        N.configurar(self.config.get("nomesDasCurvas"), N.ler(raizes, PISTA))
        self.lados = self._lados_das_curvas()
        self.explicacoes: Dict[str, Dict[str, Any]] = {}
        self.fichas_base: Dict[str, Dict[str, Any]] = {}
        self.contagens: List[Dict[str, Any]] = []
        self.lembretes: List[Dict[str, Any]] = []
        self._mensagens: List[Dict[str, Any]] = []
        self._analises_da_volta: Dict[str, List[Dict[str, Any]]] = {}
        self._textos_da_volta: Dict[str, Dict[str, Any]] = {}      # trecho -> o texto e o custo (decisao de 26/11)
        self.relatorio_lento: List[Dict[str, Any]] = []
        # decisoes de 26/11: o bloco de voltas, o debriefing, o retorno e o plano de cada curva
        self.bloco = self._bloco_novo()
        self.debriefing: Optional[Dict[str, Any]] = None
        self._instruidas_na_volta: set = set()
        self._retornos_da_volta: Dict[str, Dict[str, Any]] = {}
        self.planos_das_curvas: Dict[str, Dict[str, Any]] = {}
        if self.modelo is not None and self.ativo:
            self._preparar_as_explicacoes()
        if self.modelo is not None:
            self._usar_o_perfil(self.modelo["grade"], self.modelo["tempoS"], "volta de referência")
        self.rastreador = I.Rastreador(self.L)
        self._zerar_os_erros()

    # ── a sessao ────────────────────────────────────────────────────────

    def nova_sessao(self, sessao: Optional[str], sua_melhor: Optional[Dict[str, Any]],
                    foco_anterior: Optional[Dict[str, Any]] = None) -> None:
        """Outra sessao: a lista comeca vazia; a melhor passagem comeca pela "Sua melhor volta" (do store); o foco
        comeca pelo da ultima sessao nesta pista (ADR 0033, emenda de 21/11, item 5)."""
        with self._lock:
            self._sessao = sessao
            if self.demonstracao:
                self._tempos_da_sessao = []
                self.ruido_por_trecho = DEMO.ruido_da_sessao(self._tempos_da_sessao)
            self.lista, self.ultima_conferencia = {}, None
            self.melhores = {}
            self._s_anterior = None
            self.falas, self.ficha, self.foco, self.esperando = [], None, None, None
            self.versao += 1
            self.rastreador.zerar()
            self._zerar_os_erros()
            if sua_melhor is not None:
                self._considerar_passagens(sua_melhor["grade"], sua_melhor["tempoS"], "sua melhor volta")
            # o perfil (ADR 0033, emenda de 20/11, item 5): antes da primeira volta que conta, a "Sua melhor volta";
            # sem ela, a volta de referencia
            if sua_melhor is not None:
                self._usar_o_perfil(sua_melhor["grade"], sua_melhor["tempoS"], "sua melhor volta")
            elif self.modelo is not None:
                self._usar_o_perfil(self.modelo["grade"], self.modelo["tempoS"], "volta de referência")
            k = self._k(foco_anterior.get("trecho")) if foco_anterior else None
            if k is not None and self.trechos[k].tem_curva and self._no_escopo_do_foco(self.trechos[k].nome):
                self._novo_foco(k, None, f"sessão {foco_anterior.get('sessao')}", foco_anterior.get("motivo"))
            self._planejar_o_foco()

    def _k(self, trecho: Optional[str]) -> Optional[int]:
        return next((k for k, t in enumerate(self.trechos) if t.nome == trecho), None)

    def _considerar_passagens(self, grade: Dict[str, np.ndarray], total: float, origem: str) -> None:
        tempos = R.tempos_dos_trechos(grade["elapsed"], total, self.track, self.trechos)
        for t, x in zip(self.trechos, tempos):
            atual = self.melhores.get(t.nome)
            if np.isfinite(x) and x > 0 and (atual is None or x < atual["tempoS"]):
                self.melhores[t.nome] = {"tempoS": float(x), "grade": grade, "total": float(total), "origem": origem}

    def referencia_do_trecho(self, k: int) -> Dict[str, Any]:
        """A volta do modelo; ou a melhor passagem do piloto, se ela for mais rapida no trecho (ADR 0033, item 2)."""
        nome = self.trechos[k].nome
        melhor = self.melhores.get(nome)
        if melhor is not None and melhor["tempoS"] < float(self.tempos_modelo[k]):
            return {"grade": melhor["grade"], "tempoS": melhor["total"], "origem": "melhor_passagem",
                    "rotulo": f"a sua melhor passagem ({melhor['origem']})", "tempoDoTrechoS": melhor["tempoS"]}
        return {**self.modelo, "tempoDoTrechoS": float(self.tempos_modelo[k])}

    # ── a linha ─────────────────────────────────────────────────────────

    def descartar(self, volta: Optional[Any], motivo: Optional[str]) -> None:
        """ADR 0033, emenda de 21/11, item 5: a volta que nao conta; a janela mostra o motivo enquanto nao ha foco."""
        with self._lock:
            self._analises_da_volta, self._textos_da_volta = {}, {}
            self._instruidas_na_volta, self._retornos_da_volta = set(), {}
            n = int(volta) if isinstance(volta, (int, float)) and float(volta).is_integer() else volta
            self.esperando = f"volta {n}: {motivo}" if motivo else (f"volta {n}: não contou" if n is not None else None)
            self.versao += 1

    def na_linha(self, volta: Optional[int], grade: Optional[Dict[str, np.ndarray]], total: Optional[float],
                 conta: bool, motivo: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """ADR 0033, itens 1 e 8, com a emenda de 21/11: numa volta que conta, a lista da volta, a conferencia do
        foco, a troca do foco e o plano das falas. Devolve a conferencia do foco (ou None)."""
        if not self.ativo:
            return None
        if not conta or grade is None or total is None:
            self.descartar(volta, motivo)
            return None
        with self._lock:
            from core.radio.analise import medidas_da_volta
            tempos = R.tempos_dos_trechos(grade["elapsed"], total, self.track, self.trechos)
            if self.demonstracao:
                # decisoes de 02/12, item 5 (lacuna): o ruido sai das voltas da sessao que contam (a regra do pedido 50)
                self._tempos_da_sessao.append({t.nome: float(x) for t, x in zip(self.trechos, tempos) if np.isfinite(x)})
                self.ruido_por_trecho = DEMO.ruido_da_sessao(self._tempos_da_sessao)
            # a lista nova: cada trecho contra a referencia dele (item 1; ela nao vai mais para a voz)
            refs: Dict[int, Dict[str, Any]] = {k: self.referencia_do_trecho(k) for k in range(len(self.trechos))}
            medidas_por_ref: Dict[int, List[Dict[str, Any]]] = {}
            for k, ref in refs.items():
                chave = id(ref["grade"])
                if chave not in medidas_por_ref:
                    try:
                        medidas_por_ref[chave] = medidas_da_volta(grade, total, ref["grade"], ref["tempoS"], self.pista,
                                                                  inicio_da_freada=self.inicio_da_freada)
                    except Exception as erro:
                        logger.warning("Engenheiro sem as medidas da volta: %s", erro)
                        medidas_por_ref[chave] = []
            self.lista = {}
            perdas: Dict[str, float] = {}
            for k, t in enumerate(self.trechos):
                ref = refs[k]
                perda = float(tempos[k]) - float(ref["tempoDoTrechoS"])
                perdas[t.nome] = round(perda, 4)
                if not perda > self.ruido_por_trecho.get(t.nome, float("inf")):
                    continue
                medida = next((m for m in medidas_por_ref.get(id(ref["grade"]), []) if m.get("curva") == t.nome), None)
                self.lista[t.nome] = self._item(k, ref, medida, perda, volta)
            # a conferencia do foco (item 4): so numa volta inteira com a curva em foco
            conf = None
            saiu = None
            ficha_conferida = self.ficha          # a ficha do foco antes da troca (o retorno da linha e dela)
            if self.foco is not None and self.ficha is not None and (
                    self.foco["desdeAVolta"] is None or volta is None or float(volta) > float(self.foco["desdeAVolta"])):
                conf = self._conferir_o_foco(volta, grade, total)
                self.foco["voltasEmFoco"] += 1
                saiu = self._troca_do_foco(volta, conf, perdas)
            self.ultima_conferencia = None if conf is None else {
                "volta": volta, "conferidas": [conf], "aplicadas": 1 if conf.get("aplicada") is True else 0,
                "medidas": 1 if conf.get("aplicada") is not None else 0, "texto": conf.get("texto")}
            self._registrar({"tipo": "volta", "volta": volta, "tempoS": round(float(total), 3), "perdas": perdas,
                             "lista": [{"trecho": i["trecho"], "causa": i["causa"], "frase": i["frase"]}
                                       for i in self._ordenada()],
                             "foco": None if self.foco is None else self.foco["trecho"]})
            # a troca do foco (itens 3 e 4)
            if saiu is not None:
                self._registrar({"tipo": "foco", "volta": volta, "trecho": None, "saiu": saiu[0], "motivo": saiu[1],
                                 "voltasEmFoco": self.foco["voltasEmFoco"]})
                self.foco = None
            if self.foco is None:
                acima = [(perdas[t.nome], k) for k, t in enumerate(self.trechos)
                         if t.tem_curva and t.nome in self.lista and (saiu is None or t.nome != saiu[0])
                         and self._no_escopo_do_foco(t.nome)]
                if acima:
                    perda, k = max(acima)
                    self._novo_foco(k, volta, f"volta {self._n(volta)} da sessão",
                                    f"a maior perda acima do ruído ({perda:.2f} s)".replace(".", ","))
                else:
                    self._registrar({"tipo": "foco", "volta": volta, "trecho": None,
                                     "motivo": "nenhuma curva acima do ruído nesta volta"})
            self.esperando = None if self.foco is not None else "nenhuma curva acima do ruído na última volta que contou"
            # decisoes de 26/11: a fala da linha (o retorno do foco e o pedido de mais voltas), o bloco e a orientacao
            self._na_linha_que_conta(volta, grade, total, perdas, conf, ficha_conferida)
            self._analises_da_volta, self._textos_da_volta = {}, {}
            self._instruidas_na_volta, self._retornos_da_volta = set(), {}
            # a melhor passagem, o perfil e o plano das falas (emenda de 20/11, item 5; emenda de 21/11, itens 9 a 12)
            self._considerar_passagens(grade, total, f"volta {volta}")
            self._usar_o_perfil(grade, total, f"volta {self._n(volta)} da sessão")
            self._planejar_o_foco()
            self.versao += 1
            return conf

    @staticmethod
    def _n(volta: Any) -> Any:
        return int(volta) if isinstance(volta, (int, float)) and float(volta).is_integer() else volta

    def _novo_foco(self, k: int, volta: Optional[Any], origem: str, motivo: Optional[str]) -> None:
        t = self.trechos[k]
        self.foco = {"trecho": t.nome, "k": k, "curva": R.numero_da_curva(t.nome), "desdeAVolta": volta,
                     "voltasEmFoco": 0, "origem": origem, "motivo": motivo}
        self._registrar({"tipo": "foco", "volta": volta, "trecho": t.nome, "origem": origem, "motivo": motivo})
        # decisoes de 02/12 a tarde, item 1: a troca de foco tambem e dita pelo radio, na frente da fila
        acao = (getattr(self, "fichas_base", {}).get(t.nome) or {}).get("acaoCurta")
        texto = f"Foco agora {N.com_artigo(t.nome, 'em')}" + (f": {acao}." if acao else ".")
        if hasattr(self, "_mensagens"):
            self._mensagens.append(self._mensagem(f"foco · {N.escrito(t.nome)}", texto, 8.0, ordem=ORDEM_DO_TREINO))

    def _conferir_o_foco(self, volta: Optional[Any], grade: Dict[str, np.ndarray], total: float) -> Dict[str, Any]:
        """ADR 0033, emenda de 21/11, item 4: a conferencia da instrucao principal da ficha, com a medida do item 8."""
        ficha = self.ficha
        k = self.foco["k"]
        instrucao = F.instrucao_principal(ficha)
        pts = R.pontos_do_trecho(grade, total, self.track, self.trechos, k)
        conf = R.conferir(instrucao, pts, self.L)
        conf["texto"] = F.texto_da_conferencia(ficha, conf)
        linha = {"tipo": "conferencia", "volta": volta, "trecho": ficha["trecho"], "acao": instrucao["acao"],
                 "aplicada": conf.get("aplicada"), "valor": conf.get("valor"), "difM": conf.get("difM"),
                 "difKmh": conf.get("difKmh"), "sPonto": ficha["sPonto"], "texto": conf["texto"],
                 "voltasEmFoco": self.foco["voltasEmFoco"] + 1}
        self._registrar(linha)
        return {"trecho": ficha["trecho"], "acao": instrucao["acao"], **conf}

    def _troca_do_foco(self, volta: Optional[Any], conf: Dict[str, Any], perdas: Dict[str, float]) -> Optional[tuple]:
        """A troca do foco (21/11, item 4) com o pedido de mais voltas (decisoes de 26/11, item 11):
        * aplicou depois de uma volta sem aplicar: "Me de mais tres voltas"; o foco fica por mais 3 voltas e sai como
          aplicada se aplicar em 2 seguidas, ou ao fim delas pela regra de antes (lacuna);
        * nao aplicou, mas a perda do trecho ficou dentro do ruido: o mesmo pedido (essa volta conta para as 3);
        * a regra das 3 voltas sem aplicar continua."""
        f = self.foco
        nome = f["trecho"]
        aplicada = conf.get("aplicada") is True
        anterior = f.get("ultimaAplicada")
        pedido, saiu = None, None
        if f.get("maisVoltas"):
            f["maisVoltas"] -= 1
            f["aplicadasSeguidas"] = (f.get("aplicadasSeguidas", 0) + 1) if aplicada else 0
            if f["aplicadasSeguidas"] >= 2:
                saiu = (nome, "aplicada em 2 voltas seguidas")
            elif f["maisVoltas"] == 0:
                saiu = (nome, f"aplicada na volta {self._n(volta)}" if aplicada
                        else f"{VOLTAS_A_MAIS} voltas a mais sem aplicar em 2 seguidas")
        elif aplicada and anterior is False:
            pedido = "aplicou numa volta e não na outra"
            f["maisVoltas"], f["aplicadasSeguidas"] = VOLTAS_A_MAIS, 1
        elif aplicada:
            saiu = (nome, f"aplicada na volta {self._n(volta)}")
        else:
            if conf.get("aplicada") is False and perdas.get(nome, float("inf")) <= self.ruido_por_trecho.get(nome, float("-inf")):
                pedido = "a diferença ficou dentro do ruído do trecho"
            if f["voltasEmFoco"] >= VOLTAS_SEM_APLICAR:
                saiu = (nome, f"{VOLTAS_SEM_APLICAR} voltas sem aplicar")
        f["ultimaAplicada"] = aplicada
        conf["pedidoDeMaisVoltas"] = None if saiu is not None else pedido
        if conf["pedidoDeMaisVoltas"]:
            self._registrar({"tipo": "pedido de mais voltas", "volta": volta, "trecho": nome, "motivo": pedido,
                             "voltas": VOLTAS_A_MAIS})
        return saiu

    def _item(self, k: int, ref: Dict[str, Any], medida: Optional[Dict[str, Any]], perda: float,
              volta: Optional[int]) -> Dict[str, Any]:
        """Um trecho da lista da volta (item 1): a perda, a causa e a frase (a janela da volta lenta e o registro)."""
        t = self.trechos[k]
        causa = R.causa_do_engenheiro(medida) if t.tem_curva else None
        pts = R.pontos_do_trecho(ref["grade"], ref["tempoS"], self.track, self.trechos, k)
        item: Dict[str, Any] = {"k": k, "trecho": t.nome, "curva": R.numero_da_curva(t.nome), "perdaS": round(perda, 3),
                                "referencia": ref["origem"], "referenciaRotulo": ref["rotulo"], "desdeAVolta": volta,
                                "causa": None, "acao": None, "frase": None}
        if causa is None:
            return item
        acao = causa["acao"]
        sem_tirar = bool(pts.get("semTirarOPe"))
        if sem_tirar:
            acao = R.SEM_TIRAR_O_PE
        chave = {"freie": "freada", "vire": "entrada", "acelere": "retomada", R.SEM_TIRAR_O_PE: "entrada"}[acao]
        s_acao = pts.get(chave)
        item.update(causa=causa["causa"], acao=acao, valorDaCausa=causa["valor"], unidade=causa["unidade"])
        if s_acao is None:
            item["semPonto"] = f"a referência não tem {chave} no trecho"
            return item
        f = (R.frase_sem_tirar_o_pe(s_acao, self.L) if sem_tirar
             else R.frase_da_acao(acao, s_acao, self.pontos_dos_marcos, self.L))
        item.update(frase=f["frase"], escrita=R.escrita_do_aviso(t.nome, f["frase"]), sDito=f["sDito"],
                    sAcao=round(float(s_acao), 1))
        return item

    # ── a voz ───────────────────────────────────────────────────────────

    def _pedir_a_voz(self, fala: Optional[str]) -> None:
        if fala and fala not in self._audios:
            try:
                self._audios[fala] = self._falar(fala)
            except Exception as erro:
                logger.warning("Engenheiro sem voz: %s", erro)

    def duracao(self, fala: Optional[str]) -> Optional[float]:
        f = self._audios.get(fala or "")
        if f is None or not f.done():
            return None
        try:
            r = f.result()
        except Exception:
            return None
        return float(r[1]) if r else None

    def audio(self, fala: Optional[str]) -> Optional[Tuple[Path, float]]:
        f = self._audios.get(fala or "")
        if f is None or not f.done():
            return None
        try:
            return f.result()
        except Exception:
            return None

    @staticmethod
    def chave_da_voz(fala: str, voz: str) -> str:
        return hashlib.sha1(f"{voz}\n{fala}".encode("utf-8")).hexdigest()[:12]

    def chave(self, fala: str) -> str:
        """A chave do audio de uma fala: pelo texto e pela voz (o app do jogo baixa de novo quando a voz muda)."""
        return self.chave_da_voz(fala, (getattr(self, "config", None) or {}).get("voz", VOZES.VOZ_PADRAO))

    def arquivo_da_fala(self, chave: str) -> Optional[Path]:
        """O audio de uma fala planejada, pela chave (`GET /api/radio/engenheiro/audio/{chave}`)."""
        with self._lock:
            for fala in list(self._audios):
                if self.chave(fala) == chave:
                    r = self.audio(fala)
                    return Path(r[0]) if r else None
        return None

    # ── o plano (ADR 0033, emenda de 21/11, itens 9 a 12) ──────────────

    def _usar_o_perfil(self, grade: Dict[str, np.ndarray], total: float, origem: str) -> None:
        self.perfil = P.Perfil(grade, total, self.track, origem)
        self.pedacos = P.pedacos_livres(grade, self.track)

    def _planejar_o_foco(self) -> None:
        """A ficha da curva de foco e o plano de cada curva do escopo (decisoes de 26/11, itens 1 a 4): no trecho logo
        antes da curva (da retomada da curva anterior ate a acao dela), o texto do nivel; se nao couber, o lembrete; se
        nada couber, so a contagem de bipes e a janela. Refeito depois de cada volta que conta e quando a voz mede uma
        fala."""
        self.falas, self.ficha, self.contagens, self.lembretes = [], None, [], []
        self.planos_das_curvas = {}
        if not self.config.get("ligado", True) or self.modelo is None or self.perfil is None:
            self.versao += 1
            return
        if self.foco is not None:
            k = self.foco["k"]
            passagem = (self.melhores.get(self.foco["trecho"]) or {}).get("grade")
            ficha = F.ficha_da_curva(k, self.modelo, self.track, self.trechos, (self.marcos or {}).get("marcos") or [],
                                     self.pontos_dos_marcos, passagem, cautela=self.cautela.get(self.foco["trecho"]))
            if ficha is not None:
                exp = self.explicacoes.get(ficha["trecho"])
                if exp is not None:
                    ficha["escritaDoNivel"] = (ficha["escrita"] if ficha.get("cautela")
                                               else exp["textos"][self.config.get("nivel", E.NIVEL_PADRAO)])
                ficha.update(origem=self.foco["origem"], motivoDoFoco=self.foco.get("motivo"),
                             voltasEmFoco=self.foco["voltasEmFoco"], desdeAVolta=self.foco["desdeAVolta"],
                             perfil=self.perfil.origem, maisVoltas=self.foco.get("maisVoltas"))
                self.ficha = ficha
        for nome in self.escopo():
            fb = self._ficha_de(nome)
            if fb is not None:
                self._planejar_a_curva(nome, fb)
        self.falas.sort(key=lambda f: f["sFala"])
        if self.ficha is not None:
            plano = self.planos_das_curvas.get(self.ficha["trecho"]) or {}
            self.ficha.update(sAcaoPiloto=plano.get("sAcaoPiloto"), sPontoLimite=plano.get("ponto"),
                              sBipes=plano.get("sBipes") or [], falaDaCurva=plano.get("fala"),
                              motivoDaFala=plano.get("motivo"))
        self._marcar_as_medidas()
        self._registrar({"tipo": "plano", "trecho": None if self.ficha is None else self.ficha["trecho"],
                         "perfil": self.perfil.origem, "nivel": self.config.get("nivel"), "escopo": self.config.get("escopo"),
                         "curvas": {n: {k2: v for k2, v in pl.items() if k2 in ("fala", "sFala", "duracaoS", "sIniDoTrecho",
                                                                                "ponto", "motivo", "sBipes")}
                                    for n, pl in self.planos_das_curvas.items()},
                         "tecnica": None if self.ficha is None else self.ficha.get("tecnica")})
        self.versao += 1

    def _planejar_a_curva(self, nome: str, fb: Dict[str, Any]) -> None:
        """Uma curva do escopo: o trecho logo antes dela e a fala que cabe nele (o texto do nivel, o lembrete ou nada)."""
        k = self._k(nome)
        a = P.acao_do_piloto(self.perfil.grade, self.track, self.trechos, k, ACAO_DA_FICHA[fb["tipo"]])
        s_acao = float(a[0]) if a is not None else float(fb["sPonto"])
        ponto = P.ponto_limite(self.perfil, s_acao, float(fb["sPonto"]))
        ini = P.inicio_do_trecho_da_fala(self.perfil, self.track, self.trechos, k, ponto)
        nivel = self.config.get("nivel", E.NIVEL_PADRAO)
        exp = self.explicacoes.get(nome)
        candidatas = []
        if nivel in ("amador", "pro") and exp is not None and not fb.get("cautela"):
            candidatas.append(("ficha", exp["textos"][nivel], P.ESTIMATIVA_DA_FICHA_S))
        candidatas.append(("lembrete", fb["lembrete"], P.ESTIMATIVA_DA_FALA_S))
        escolhida, motivos = None, []
        for tipo, texto, estimativa in candidatas:
            self._pedir_a_voz(texto)
            dur = self.duracao(texto)
            pl = P.planejar_no_trecho(self.perfil, ini, ponto, dur if dur is not None else estimativa)
            if "sFala" in pl:
                escolhida = (tipo, texto, pl, dur)
                break
            motivos.append(f"{'o texto do nível' if tipo == 'ficha' else 'o lembrete'}: {pl['motivo']}")
        if nivel == "iniciante":
            motivos.insert(0, "nível iniciante: o texto longo vai para o debriefing")
        bipes = P.pontos_da_contagem(self.perfil, float(fb["sFreada"])) if (
            fb["tipo"] == F.FRENAGEM and self.bipe and fb.get("sFreada") is not None) else []
        if bipes:
            self.contagens.append({"trecho": nome, "sBipes": bipes})
        plano = {"sAcaoPiloto": round(s_acao, 1), "ponto": round(ponto, 1), "sIniDoTrecho": round(ini, 1),
                 "sBipes": bipes, "fala": "só bipes" if escolhida is None else escolhida[0],
                 # decisoes de 02/12, item 7: o ponto de frenagem anunciado (a marca no asfalto), para as capturas
                 "sFreada": round(float(fb["sFreada"]), 1) if bipes else None,
                 "motivo": "; ".join(motivos) if motivos else None}
        if escolhida is not None:
            tipo, texto, pl, dur = escolhida
            chave = self.chave(texto)
            self.falas.append({"tipo": tipo, "chave": chave, "audio": f"/api/radio/engenheiro/audio/{chave}", "texto": texto,
                               "sFala": pl["sFala"], "duracaoS": pl["duracaoS"], "duracaoMedida": dur is not None,
                               "trechos": [nome], "folgaS": {nome: pl["folgaS"]}})
            plano.update(sFala=pl["sFala"], duracaoS=pl["duracaoS"], texto=texto)
            if tipo == "lembrete":
                self.lembretes.append({"trecho": nome, "texto": texto, "sFala": pl["sFala"], "motivo": None})
        self.planos_das_curvas[nome] = plano

    def _marcar_as_medidas(self) -> None:
        """As falas do plano que a voz ja mediu: o plano so e refeito quando uma delas e medida pela primeira vez."""
        self._medidas_no_plano = {t for t in self._textos_do_plano() if self.duracao(t) is not None}

    def _textos_do_plano(self) -> set:
        textos = set()
        for nome in self.escopo():
            exp = self.explicacoes.get(nome)
            fb = self.ficha if (self.ficha is not None and nome == self.ficha["trecho"]) else self.fichas_base.get(nome)
            if exp is not None:
                textos.add(exp["textos"].get(self.config.get("nivel", E.NIVEL_PADRAO)))
            if fb is not None:
                textos.add(fb["lembrete"])
        return {t for t in textos if t}

    def _replanejar_se_mediu(self) -> None:
        """A voz mediu uma fala do plano pela primeira vez: refaz o plano com a duracao real."""
        medidas = {t for t in self._textos_do_plano() if self.duracao(t) is not None}
        if medidas - self._medidas_no_plano:
            self._planejar_o_foco()

    def _ordenada(self) -> List[Dict[str, Any]]:
        return sorted(self.lista.values(), key=lambda i: i["k"])

    # ── o quadro ────────────────────────────────────────────────────────

    def no_quadro(self, s: Optional[float], velocidade_kmh: Optional[float], desde_a_linha: bool, ia: bool,
                  falando: bool = False, lenta: bool = False) -> List[Dict[str, Any]]:
        """A cada quadro (ADR 0033, emenda de 20/11, item 2): o carro passou o `s_fala` de uma fala planejada? A fala
        comeca no jogo (o app do jogo toca pelo mesmo `s`); o backend registra e devolve as falas que comecaram, para
        a reserva e o corte do feedback. Decisoes de 26/11: o retorno 110 m depois da saida de cada curva instruida e
        o debriefing na volta de delta ou nos boxes."""
        if not self.ativo or s is None:
            return []
        with self._lock:
            self._voz_liberada = bool(desde_a_linha) and not ia
            self._replanejar_se_mediu()
            anterior, self._s_anterior = self._s_anterior, float(s)
            if not self.config.get("ligado", True):
                return []
            # item 6: o debriefing na volta de delta (lenta) ou nos boxes (o carro parado)
            d = self.debriefing
            if d is not None and d.get("pendente"):
                parado = velocidade_kmh is not None and float(velocidade_kmh) < PARADO_KMH
                if parado:
                    self._entregar_o_debriefing(None, "boxes")
                elif d["tipo"] == "delta" and lenta:
                    self._entregar_o_debriefing(E.VOLTA_LENTA_S, "volta de delta")
            if anterior is None:
                return []
            andou = (float(s) - anterior) % self.L
            if andou > self.L / 2 or andou <= 0:
                return []

            def passou(alvo: float) -> bool:
                return (float(alvo) - anterior) % self.L <= andou

            # item 8: o retorno de cada curva que recebeu instrucao nesta volta, 110 m depois da saida dela
            if desde_a_linha and not ia:
                for nome in list(self._instruidas_na_volta):
                    k = self._k(nome)
                    if k is None or nome in self._retornos_da_volta:
                        continue
                    if passou(float(self.trechos[k].saida_s) + E.DEPOIS_DA_SAIDA_PARA_ANALISAR_M):
                        self._retorno_depois_da_curva(nome, k, float(s))
            comecaram, tocadas = [], []
            for f in self.falas:
                if not passou(f["sFala"]):
                    continue
                motivo = None if self._voz_liberada else ("volta de saída dos boxes" if not desde_a_linha else "a IA no volante")
                nome = f["trechos"][0]
                plano = self.planos_das_curvas.get(nome) or {}
                self._registrar({"tipo": f["tipo"], "trecho": nome, "fala": f["texto"], "sFala": f["sFala"],
                                 "sCarro": round(float(s), 1), "t": self._relogio(),
                                 "velocidadeKmh": None if velocidade_kmh is None else round(float(velocidade_kmh), 1),
                                 "voz": motivo is None, "porqueCalada": motivo, "duracaoS": f["duracaoS"],
                                 "folgaPlanejadaS": f["folgaS"].get(nome), "sAcaoPiloto": plano.get("sAcaoPiloto"),
                                 "sPonto": plano.get("ponto"), "sIniDoTrecho": plano.get("sIniDoTrecho"),
                                 "sBipes": plano.get("sBipes"), "perfil": None if self.perfil is None else self.perfil.origem})
                if f["tipo"] == "retorno":
                    tocadas.append(f)
                    r = self._retornos_da_volta.get(nome)
                    if r is not None and motivo is None:
                        r["dito"] = True
                elif motivo is None:
                    self._instruidas_na_volta.add(nome)
                if motivo is None:
                    chave_da_contagem = {"ficha": "fichas", "lembrete": "lembretes", "retorno": "retornos"}[f["tipo"]]
                    self.contagem[chave_da_contagem] = self.contagem.get(chave_da_contagem, 0) + 1
                    comecaram.append(f)
                else:
                    self.contagem["falasCaladas"] += 1
            if tocadas:
                # o retorno e dito uma vez so (ele nao fica no plano da volta seguinte)
                self.falas = [f for f in self.falas if not any(f is x for x in tocadas)]
                self.versao += 1
            return comecaram

    def _relogio(self) -> Optional[float]:
        try:
            return round(float(self.relogio()), 3) if self.relogio else None
        except Exception:
            return None

    # ── os blocos e a reserva ──────────────────────────────────────────

    def bloco_em(self, s: float) -> Optional[Dict[str, Any]]:
        return next((b for b in self.blocos if b.get("fim") is not None and R.dentro_do_bloco(s, b, self.L)), None)

    def reta_longa(self, bloco: Optional[Dict[str, Any]]) -> bool:
        """ADR 0033, emenda de 16/11, item 1: a reta dos boxes e a reta oposta (os blocos de 8,8 s ou mais)."""
        return bloco is not None and any(b is bloco for b in self.retas_longas)

    def reserva(self, s: float) -> Optional[float]:
        """O `s` em que o feedback tem de acabar: o `s_fala` da primeira fala planejada a frente do carro no bloco
        dele (a ficha tem prioridade; emenda de 21/11, item 9), ou o fim do bloco. None: fora de um bloco."""
        bloco = self.bloco_em(s)
        if bloco is None:
            return None
        fim = float(bloco["fim"])
        with self._lock:
            for f in self.falas:
                sf = float(f["sFala"])
                if R.dentro_do_bloco(sf, bloco, self.L) and 0 < (sf - s) % self.L < (fim - s) % self.L:
                    fim = sf
        return fim

    def tempo_entre(self, s1: float, s2: float, v_kmh: Optional[float] = None) -> float:
        """O tempo de `s1` a `s2` pelo perfil (ADR 0033, emenda de 20/11, item 3); sem perfil, pela velocidade."""
        if self.perfil is not None:
            return self.perfil.dt(s1, s2)
        v = float(v_kmh or 0.0) / 3.6
        return ((float(s2) - float(s1)) % self.L) / v if v > 1.0 else 0.0

    # ── a janela e o app do jogo ────────────────────────────────────────

    def estado_publico(self, lenta: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        with self._lock:
            self._replanejar_se_mediu()
            itens = []
            for i in self._ordenada():
                janela = (i.get("escrita") if i.get("frase") and i.get("escrita") else
                          (i.get("frase") or f"{i['trecho']}: perdeu {i['perdaS']:.2f} s, sem causa medida".replace(".", ",")))
                itens.append({k: i.get(k) for k in ("trecho", "curva", "causa", "acao", "frase", "sDito", "sAcao",
                                                     "perdaS", "referencia")} | {"janela": janela})
            foco = None
            ligado = self.config.get("ligado", True)
            if self.ficha is not None and ligado:
                f = self.ficha
                foco = {k: f.get(k) for k in ("trecho", "curva", "lado", "tipo", "tecnica", "tecnicaDe", "sFreada",
                                              "sPonto", "sEntrada", "escrita", "escritaDoNivel", "fala", "lembrete", "marca",
                                              "sBipes", "sAcaoPiloto", "origem", "motivoDoFoco", "voltasEmFoco",
                                              "desdeAVolta")}
                foco["falaDaCurva"] = f.get("falaDaCurva")
                foco["nome"] = N.escrito(f.get("trecho"))          # decisoes de 02/12 a tarde, item 4
                foco["motivoDaFala"] = f.get("motivoDaFala")
                foco["voltasSemAplicar"] = VOLTAS_SEM_APLICAR
            esperando = None
            if not ligado:
                esperando = "Engenheiro desligado"
            elif foco is None:
                esperando = "Esperando uma volta que conte" + (f" ({self.esperando})" if self.esperando else "")
            falas = [{k: f.get(k) for k in ("tipo", "chave", "sFala", "texto", "duracaoS", "audio", "trechos", "folgaS")}
                     for f in self.falas]
            return {"disponivel": self.ativo, "motivo": self.motivo, "versao": self.versao, "comprimentoM": self.L,
                    "foco": foco, "esperando": esperando, "ultimaDescartada": self.esperando, "desligado": not ligado,
                    "config": self.config_publica(), "contagens": list(self.contagens) if ligado else [],
                    "lembretes": [{k: l.get(k) for k in ("trecho", "sFala", "texto", "motivo")} for l in self.lembretes],
                    "debriefing": self._debriefing_publico(), "alvoDoDeltaS": ALVO_DO_DELTA_S,
                    "planosDasCurvas": {n: {k2: pl.get(k2) for k2 in ("fala", "motivo", "sFala")}
                                        for n, pl in self.planos_das_curvas.items()},
                    "lista": itens, "falas": falas, "vozLiberada": self._voz_liberada,
                    "molde": self.molde, "bipe": self.bipe, "intervaloDaContagemS": P.INTERVALO_DA_CONTAGEM_S,
                    "latenciaNoJogoS": P.LATENCIA_NO_JOGO_S, "folgaMinimaS": P.FOLGA_MINIMA_S,
                    "perfil": None if self.perfil is None else self.perfil.origem,
                    "ultimaConferencia": self.ultima_conferencia, "lenta": lenta,
                    "blocos": [[b["inicio"], b["fim"]] for b in self.blocos if b.get("fim") is not None],
                    "voltaLentaS": R.VOLTA_LENTA_S, "contagem": dict(self.contagem),
                    # decisoes de 02/12 a tarde, itens 4 a 6: os nomes (ou os numeros) para a janela, o cartao e o mapa
                    "nomesDasCurvas": N.publico([x.nome for x in self.trechos if x.tem_curva])}

    # ── o engenheiro que ensina (ADR 0033, decisoes de 22/11) ───────────

    # decisoes de 26/11, item 13: a voz de todo o radio (a escolha do Eduardo em 28/11: o Piper cadu; a Daniel de reserva)
    CONFIG_PADRAO = {"ligado": True, "nivel": E.NIVEL_PADRAO, "escopo": "uma", "curvas": [], "treinoVoltas": E.TREINO_PADRAO,
                     "voz": VOZES.VOZ_PADRAO, "nomesDasCurvas": N.MODO_PADRAO}

    @classmethod
    def _validar(cls, c: Dict[str, Any]) -> Dict[str, Any]:
        out = dict(cls.CONFIG_PADRAO)
        out["ligado"] = bool(c.get("ligado", True))
        out["nivel"] = c.get("nivel") if c.get("nivel") in E.NIVEIS else E.NIVEL_PADRAO
        out["escopo"] = c.get("escopo") if c.get("escopo") in E.ESCOPOS else "uma"
        out["curvas"] = sorted({str(x) for x in (c.get("curvas") or []) if isinstance(x, str)})
        try:
            out["treinoVoltas"] = max(0, min(30, int(c.get("treinoVoltas", E.TREINO_PADRAO))))
        except (TypeError, ValueError):
            out["treinoVoltas"] = E.TREINO_PADRAO
        out["voz"] = c.get("voz") if VOZES.valida(c.get("voz")) else VOZES.VOZ_PADRAO
        out["nomesDasCurvas"] = c.get("nomesDasCurvas") if c.get("nomesDasCurvas") in N.MODOS else N.MODO_PADRAO
        return out

    def _ler_a_config(self) -> Dict[str, Any]:
        """Item 6: as chaves guardadas em `<pasta de dados>/data/radio/engenheiro_config.json`."""
        c = dict(self.CONFIG_PADRAO)
        if self.demonstracao:
            c.update(DEMO.CHAVES_DO_ENGENHEIRO)
        elif self.config_path and Path(self.config_path).is_file():
            try:
                c.update(json.loads(Path(self.config_path).read_text(encoding="utf-8")))
            except (OSError, ValueError) as erro:
                logger.warning("Engenheiro sem a configuracao guardada: %s", erro)
        return self._validar(c)

    def config_publica(self) -> Dict[str, Any]:
        b = self.bloco
        return {**self.config, "niveis": list(E.NIVEIS), "escopos": list(E.ESCOPOS),
                "curvasDaPista": [x.nome for x in self.trechos if x.tem_curva],
                "bloco": {"voltas": self.config.get("treinoVoltas"), "feitas": len(b["voltas"])},
                "treino": None if not self.config.get("treinoVoltas") else {"voltas": self.config.get("treinoVoltas"),
                                                                            "feitas": len(b["voltas"]), "desdeAVolta": None}}

    def mudar_config(self, novo: Dict[str, Any]) -> Dict[str, Any]:
        """Item 6: muda as chaves (o app do jogo), guarda e refaz o plano. `iniciarTreino` comeca um treino na linha
        seguinte; `pararTreino` o cancela."""
        novo = dict(novo or {})
        with self._lock:
            antes = dict(self.config)
            c = dict(self.config)
            c.update({k: v for k, v in novo.items() if k in self.CONFIG_PADRAO})
            self.config = self._validar(c)
            nomes = {x.nome for x in self.trechos if x.tem_curva}
            self.config["curvas"] = [x for x in self.config["curvas"] if x in nomes]
            # decisoes de 26/11, item 5: o botao "treinar" recomeca o bloco
            if novo.get("iniciarTreino") or novo.get("pararTreino") or self.config["treinoVoltas"] != antes.get("treinoVoltas"):
                self.bloco = self._bloco_novo()
                self._registrar({"tipo": "bloco", "evento": "recomeçou", "voltas": self.config["treinoVoltas"]})
            if self.config_path:
                try:
                    Path(self.config_path).parent.mkdir(parents=True, exist_ok=True)
                    Path(self.config_path).write_text(json.dumps(self.config, ensure_ascii=False, indent=1), encoding="utf-8")
                except OSError as erro:
                    logger.warning("Engenheiro sem gravar a configuracao: %s", erro)
            if self.foco is not None and not self._no_escopo_do_foco(self.foco["trecho"]):
                self._registrar({"tipo": "foco", "trecho": None, "saiu": self.foco["trecho"], "motivo": "fora do escopo escolhido"})
                self.foco = None
            self._registrar({"tipo": "config", **self.config})
            if self.config["voz"] != antes.get("voz"):
                # item 13: as falas sao geradas de novo na voz nova (e as duracoes, medidas nela)
                self._audios, self._medidas_no_plano = {}, set()
            if self.config["nomesDasCurvas"] != antes.get("nomesDasCurvas"):
                # decisoes de 02/12 a tarde, item 4: os textos com o nome ou com o numero, e a voz deles de novo
                N.configurar(self.config["nomesDasCurvas"])
                if self.modelo is not None and self.ativo:
                    self._preparar_as_explicacoes()
                self._audios, self._medidas_no_plano = {}, set()
            self._planejar_o_foco()
            return self.config_publica()

    def _no_escopo_do_foco(self, nome: str) -> bool:
        return self.config.get("escopo") != "algumas" or nome in self.config.get("curvas", [])

    def escopo(self) -> List[str]:
        """Item 5: as curvas do escopo (uma: o foco; algumas: a lista; inteira: todas)."""
        nomes = [x.nome for x in self.trechos if x.tem_curva]
        e = self.config.get("escopo", "uma")
        if e == "inteira":
            return nomes
        if e == "algumas":
            return [n for n in nomes if n in self.config.get("curvas", [])]
        return [self.foco["trecho"]] if self.foco else []

    def _lados_das_curvas(self) -> Dict[str, Optional[str]]:
        from ml.track.corners import detect_corners

        try:
            cs = detect_corners(self.track)
        except Exception:
            cs = []
        out: Dict[str, Optional[str]] = {}
        for x in self.trechos:
            if x.tem_curva and x.apice_s is not None:
                c = next((c for c in cs if abs(float(c.apex_s) - float(x.apice_s)) < 1.0), None)
                out[x.nome] = None if c is None else ("esquerda" if c.direction > 0 else "direita")
        return out

    # ── o erro do piloto (pedido 58; ADR 0033, emenda de 10/12) ─────────────

    def _zerar_os_erros(self) -> None:
        self.erros: Dict[str, List[Dict[str, Any]]] = {}      # trecho -> os erros da sessao
        self.cautela: Dict[str, Dict[str, Any]] = {}          # trecho -> {sFreada, limpas}
        self.limpas: Dict[str, Dict[str, float]] = {}         # trecho -> a frenagem da ultima passagem limpa
        self._fichas_com_cautela: Dict[str, Dict[str, Any]] = {}
        self._erro_em: Dict[str, float] = {}
        self._sujas: set = set()             # um erro nesta passagem, ainda por fechar
        self._ultima_suja: set = set()       # a ultima passagem fechada teve erro
        self._tracado_dito: Dict[str, int] = {}
        self._voltas_de_tracado = 0
        self._ultimo_tracado = -1
        self._parado_desde: Optional[float] = None
        self._s_da_amostra: Optional[float] = None
        self._t = 0.0

    def _errou_ha_pouco(self, nome: str, janela_s: float) -> bool:
        quando = self._erro_em.get(nome)
        return quando is not None and 0 <= self._t - quando < janela_s

    def _ficha_de(self, nome: str) -> Optional[Dict[str, Any]]:
        """A ficha em uso na curva: a do foco, a com cautela ou a de base."""
        if self.ficha is not None and nome == self.ficha["trecho"]:
            return self.ficha
        base = self.fichas_base.get(nome)
        if base is None or nome not in self.cautela:
            return base
        if nome not in self._fichas_com_cautela:
            marcos = (self.marcos or {}).get("marcos") or []
            f = F.ficha_da_curva(self._k(nome), self.modelo, self.track, self.trechos, marcos, self.pontos_dos_marcos,
                                 None, cautela=self.cautela[nome])
            self._fichas_com_cautela[nome] = f or base
        return self._fichas_com_cautela[nome]

    def _curva_de(self, s: float) -> Optional[int]:
        """A curva do erro em `s`: de 80 m antes da frenagem da referencia (sem ela, 50 m antes da entrada) a 80 m
        depois da saida; em duas, a que ja esta na frenagem ou dentro dela (uma curva de pe embaixo nao toma a freada
        da curva seguinte) e depois a de apice mais perto; em nenhuma, a mais perto."""
        melhor = None
        for k, t in enumerate(self.trechos):
            if not t.tem_curva:
                continue
            fb = self.fichas_base.get(t.nome) or {}
            de = (float(fb["sFreada"]) - ANTES_DA_FRENAGEM_DA_REFERENCIA_M if fb.get("sFreada") is not None
                  else float(t.entrada_s) - 50.0)
            ate = float(t.saida_s) + 80.0
            vao = (ate - de) % self.L
            pos = (float(s) - de) % self.L
            fora = 0.0 if pos <= vao else min(pos - vao, self.L - pos)
            apice = abs((float(s) - float(t.apice_s) + self.L / 2) % self.L - self.L / 2)
            na_freada = False
            if fb.get("sFreada") is not None:
                ini = float(fb["sFreada"]) - FOLGA_DA_FRENAGEM_M
                na_freada = (float(s) - ini) % self.L <= (float(t.saida_s) - ini) % self.L
            ordem = (fora, not na_freada, apice)
            if melhor is None or ordem < melhor[0]:
                melhor = (ordem, k)
        return None if melhor is None else melhor[1]

    def amostra(self, quadro: Dict[str, Any], pos: Dict[str, Any], ia: bool = False) -> None:
        """A cada quadro, com o carro inteiro (`PROCESSED_FRAME`): a rodada e a saida de pista, as passagens
        limpas, o tracado perdido e o debriefing com o carro parado."""
        if not self.ativo or pos.get("s") is None or not self.config.get("ligado", True):
            return
        with self._lock:
            if ia:
                self.rastreador.zerar()
                self._s_da_amostra = None
                return
            t = quadro.get("sessionTime")
            t = float(t) if isinstance(t, (int, float)) else (self._relogio() or 0.0)
            if t < self._t - 5.0:
                self._erro_em = {}          # o relogio do jogo recomecou
            self._t = t
            a = I.amostra_do_quadro(quadro, float(pos["s"]), t)
            evento = self.rastreador.quadro(a)
            if evento is not None:
                self._explicar_o_erro(evento)
            anterior, self._s_da_amostra = self._s_da_amostra, a["s"]
            if anterior is not None:
                andou = (a["s"] - anterior) % self.L
                if 0 < andou < I.SALTO_M:
                    for k, x in enumerate(self.trechos):
                        if x.tem_curva and (float(x.saida_s) + E.DEPOIS_DA_SAIDA_PARA_ANALISAR_M - anterior) % self.L <= andou:
                            self._fechar_a_passagem(k, bool(pos.get("desdeALinha", True)))
            self._debriefing_com_o_carro_parado(a["v"], t)

    def _explicar_o_erro(self, ev: Dict[str, Any]) -> None:
        k = self._curva_de(ev["s"])
        if k is None:
            return
        x = self.trechos[k]
        nome = x.nome
        if self._errou_ha_pouco(nome, MESMO_ERRO_S):
            return
        self._erro_em[nome] = self._t
        self._sujas.add(nome)
        fb = self.fichas_base.get(nome) or {}
        limpa, e_dele = self.limpas.get(nome), True
        if limpa is None and fb.get("sFreada") is not None and self.modelo is not None:
            v0, _ = A.velocidades(self.modelo["grade"], self.track, float(fb["sFreada"]), float(x.saida_s))
            limpa, e_dele = (None if v0 is None else {"sFreada": float(fb["sFreada"]), "vFreadaKmh": v0}), False
        busca = R.inicio_da_busca_da_freada(self.trechos, k)
        agora = self.rastreador.frenagem(busca, float(x.apice_s), antes_de_t=ev["tInicio"])
        c = I.causa(ev, float(x.apice_s), self.L, agora, limpa, e_dele)
        lista = self.erros.setdefault(nome, [])
        lista.append({"tipo": ev["tipo"], "causa": c["codigo"], "s": ev["s"]})
        vez, mudanca = len(lista), None
        if vez >= 2 and fb.get("sFreada") is not None:
            # o ponto seguro: o da passagem limpa dele, mas sempre ao menos 20 m antes do da referencia
            ponto = (float(fb["sFreada"]) - RECUO_MINIMO_NA_CAUTELA_M) % self.L
            if nome in self.limpas:
                dele = self.limpas[nome]["sFreada"]
                if (dele - ponto + self.L / 2) % self.L - self.L / 2 < 0:
                    ponto = dele
            self.cautela[nome] = {"sFreada": round(ponto, 1), "limpas": 0}
            self._fichas_com_cautela.pop(nome, None)
            self._planejar_o_foco()
            mudanca = (self._ficha_de(nome) or {}).get("acaoCurta")
            # o marco do ponto novo pode ser outro: sem dizer o quanto, nao se ouve que e mais cedo
            cedo = int(5 * round(((float(fb["sFreada"]) - ponto) % self.L) / 5))
            if mudanca and 0 < cedo < self.L / 2:
                mudanca = f"{mudanca}, {cedo} metros mais cedo que o normal"
        texto = I.fala_do_erro(N.falado(nome), ev["tipo"], c, vez, fb.get("acaoCurta") if vez == 1 else None, mudanca)
        self._mensagens.append(self._mensagem(f"erro · {N.escrito(nome)}", texto, 12.0, ordem=ORDEM_DO_TREINO))
        self.bloco["erros"].setdefault(nome, []).append(texto)
        self._registrar({"tipo": "erro do piloto", "erro": ev["tipo"], "trecho": nome, "vez": vez,
                         "causa": c["codigo"], "texto": texto, "s": round(ev["s"], 1), "velocidadeKmh": round(ev["v"], 1),
                         "freio": round(ev["freio"], 2), "acelerador": round(ev["acelerador"], 2),
                         "gLateral": round(ev["latg"], 2), "maisTardeM": c["maisTardeM"],
                         "maisRapidoKmh": c["maisRapidoKmh"], "cautela": self.cautela.get(nome), "t": self._relogio()})
        self.versao += 1

    def _fechar_a_passagem(self, k: int, desde_a_linha: bool) -> None:
        """A curva ficou para tras: sem erro nela, guarda a frenagem limpa, conta para sair da cautela e confere o
        tracado."""
        x = self.trechos[k]
        nome = x.nome
        if self.rastreador.pendente or nome in self._sujas:
            self._sujas.discard(nome)
            self._ultima_suja.add(nome)
            return
        self._ultima_suja.discard(nome)
        busca = R.inicio_da_busca_da_freada(self.trechos, k)
        fb = self.fichas_base.get(nome) or {}
        sf = None if fb.get("sFreada") is None else float(fb["sFreada"])
        de = busca
        if sf is not None and (float(x.apice_s) - (sf - 150.0)) % self.L > (float(x.apice_s) - busca) % self.L:
            de = sf - 150.0
        if self.rastreador.passou_mal(de, float(x.saida_s)):
            return          # nem limpa, nem tracado: o erro foi contado na curva vizinha
        fr = self.rastreador.frenagem(busca, float(x.apice_s))
        # quem chega na freada muito devagar (acabou de se recuperar) nao e comparacao para a proxima
        v0 = None
        if sf is not None and self.modelo is not None:
            v0, _ = A.velocidades(self.modelo["grade"], self.track, sf, float(x.saida_s))
        if fr is not None and (v0 is None or fr["vFreadaKmh"] >= FRACAO_DA_CHEGADA_LIMPA * v0):
            self.limpas[nome] = fr
        c = self.cautela.get(nome)
        if c is not None:
            c["limpas"] += 1
            if c["limpas"] >= LIMPAS_PARA_VOLTAR:
                del self.cautela[nome]
                self._fichas_com_cautela.pop(nome, None)
                self._registrar({"tipo": "cautela", "trecho": nome, "evento": "saiu: passou limpo", "t": self._relogio()})
                self._planejar_o_foco()
        elif desde_a_linha:
            self._conferir_o_tracado(k)

    def _conferir_o_tracado(self, k: int) -> None:
        """O tracado perdido sem rodada: o apice ou a saida longe da referencia, com tempo perdido, e o porque."""
        x = self.trechos[k]
        nome = x.nome
        exp = self.explicacoes.get(nome)
        volta = self._volta_atual()
        if (exp is None or nome not in self.escopo() or not volta or not volta.get("linhas")
                or int(volta.get("pontosDaGrade") or 0) != int(self.track.size)):
            return
        n = volta.get("volta")
        if n == self._ultimo_tracado:
            return          # um por volta
        antes = self._tracado_dito.get(nome)
        if antes is not None and isinstance(n, (int, float)) and n - antes < VOLTAS_ENTRE_AVISOS_DE_TRACADO:
            return
        from core.radio.analise import grade as _grade
        try:
            g = _grade(volta["linhas"])
            marcos = (self.marcos or {}).get("marcos") or []
            pm = E.medidas_da_curva(g, self.track, self.trechos, k, self.lados.get(nome), marcos)
            if pm is None:
                return
            difs = E.diferencas(exp["medidas"], pm, self.modelo["grade"], g, self.track, self.trechos, k)
            de = R.inicio_da_busca_da_freada(self.trechos, k)
            ate = float(x.saida_s) + E.DEPOIS_DA_SAIDA_M
            meu, ref = E._tempo(g, self.track, de, ate), E._tempo(self.modelo["grade"], self.track, de, ate)
        except Exception as erro:
            logger.warning("Engenheiro sem o tracado da %s: %s", nome, erro)
            return
        fora = [d for d in difs if d["fase"] in ("apice", "saida") and abs(d["valor"]) >= TRACADO_PERDIDO_M]
        if not fora or meu is None or ref is None or meu - ref < TRACADO_PERDIDO_S:
            return
        porque = next((d for d in difs if d["fase"] not in ("apice", "saida")), None)
        ficha = self._ficha_de(nome) or {}
        texto = f"{N.falado(nome)}: perdeu o traçado, {E._frase_da_diferenca(fora[0], 'amador')}."
        if porque is not None:
            texto += f" Por quê: {E._frase_da_diferenca(porque, 'amador')}."
        if ficha.get("acaoCurta"):
            texto += f" Na próxima, {ficha['acaoCurta']}."
        if isinstance(n, (int, float)):
            self._tracado_dito[nome] = n
        self._ultimo_tracado = n
        self._mensagens.append(self._mensagem(f"traçado · {N.escrito(nome)}", texto, 12.0, ordem=ORDEM_DA_ANALISE))
        self._registrar({"tipo": "tracado perdido", "trecho": nome, "volta": n, "texto": texto,
                         "perdaS": round(meu - ref, 3), "t": self._relogio()})

    def _debriefing_com_o_carro_parado(self, v: float, t: float) -> None:
        """Emenda de 10/12: parado por 10 s com o bloco aberto, o debriefing sai sem esperar as voltas do bloco."""
        if v >= PARADO_KMH:
            self._parado_desde = None
            return
        if self._parado_desde is None or t < self._parado_desde:
            self._parado_desde = t
        if (t - self._parado_desde < PARADO_PARA_O_DEBRIEFING_S or not int(self.config.get("treinoVoltas") or 0)
                or not (self.bloco["voltas"] or self.bloco["erros"])
                or (self.debriefing is not None and self.debriefing.get("pendente"))):
            return
        self._fechar_o_bloco(self.bloco["voltas"][-1] if self.bloco["voltas"] else None, parado=True)

    def _preparar_as_explicacoes(self) -> None:
        """As medidas da volta de referencia, os textos dos tres niveis e a ficha de cada curva (itens 1 a 3)."""
        marcos = (self.marcos or {}).get("marcos") or []
        self._fichas_com_cautela = {}
        curvas = [k for k, x in enumerate(self.trechos) if x.tem_curva]
        g = self.modelo["grade"]
        # decisoes de 02/12 a tarde, item 12: a intensidade pela desaceleracao da referencia, contra o pico da volta
        dec = A.desaceleracao(g, self.track)
        pico_volta = A.pico_da_volta(dec, self.track, self.trechos)
        self.modelo["picoDaVoltaG"] = pico_volta
        for k in curvas:
            x = self.trechos[k]
            try:
                m = E.medidas_da_curva(g, self.track, self.trechos, k, self.lados.get(x.nome), marcos)
                if m is None:
                    continue
                tipo = E.tipo_da_curva(g, self.track, self.trechos, k)
                kn = next((j for j in curvas if j > k), curvas[0])
                seguinte = E._seguinte(E.tipo_da_curva(g, self.track, self.trechos, kn), self.trechos[kn].nome)
                acao = A.da_curva(g, self.track, self.trechos, k, m.get("freada"), dec=dec, pico_volta=pico_volta)
                textos = E.textos_da_curva(m, R.numero_da_curva(x.nome), tipo, seguinte, self.L, self.pontos_dos_marcos,
                                           acao=acao)
                self.explicacoes[x.nome] = {"k": k, "medidas": m, "tipo": tipo, "textos": textos, "acao": acao}
                f = F.ficha_da_curva(k, self.modelo, self.track, self.trechos, marcos, self.pontos_dos_marcos, None)
                if f is not None:
                    self.fichas_base[x.nome] = f
            except Exception as erro:
                logger.warning("Engenheiro sem a explicacao da %s: %s", x.nome, erro)

    def _mensagem(self, titulo: str, texto: str, maximo_s: float, ordem: Optional[int] = None) -> Dict[str, Any]:
        """Uma mensagem do engenheiro para a fila do radio. `ordem` (a decisao de 26/11): 0 a orientacao do treino,
        1 os itens do relatorio, 2 a analise da volta (depois do resumo); sem ordem, o fim da fila."""
        m = {"origem": "engenheiro", "titulo": f"Engenheiro · {titulo}", "texto": texto, "fala": texto, "falas": [texto],
             "falaMaxS": float(maximo_s)}
        if ordem is not None:
            m["_ordem"] = int(ordem)
        return m

    def tirar_mensagens(self) -> List[Dict[str, Any]]:
        """As mensagens novas do engenheiro para a fila do radio (a analise, a explicacao e o treino)."""
        with self._lock:
            out, self._mensagens = self._mensagens, []
            return out

    # ── o bloco, o retorno e o debriefing (ADR 0033, decisoes de 26/11) ─────

    @staticmethod
    def _bloco_novo() -> Dict[str, Any]:
        return {"voltas": [], "perdas": {}, "analises": {}, "retornos": {}, "erros": {}}

    def _retorno_depois_da_curva(self, nome: str, k: int, s: float) -> None:
        """Item 8: a passagem pela curva instruida, medida na volta em andamento contra a instrucao principal da ficha.
        O retorno e dito no trecho da curva seguinte, antes da fala dela, se couber; senao, vai para a linha e para o
        debriefing. Ele nao passa pela fila do radio."""
        if self.rastreador.pendente or nome in self._sujas or nome in self._ultima_suja:
            return          # pedido 58: o erro ja foi explicado; nada de "freou antes do ponto" por cima
        fb = self._ficha_de(nome)
        volta = self._volta_atual()
        if fb is None or not volta or not volta.get("linhas") or int(volta.get("pontosDaGrade") or 0) != int(self.track.size):
            return
        from core.radio.analise import grade as _grade
        try:
            g = _grade(volta["linhas"])
            total = float(np.nanmax(np.asarray(g["elapsed"], float)))
            pts = R.pontos_do_trecho(g, total, self.track, self.trechos, k)
            conf = R.conferir(F.instrucao_principal(fb), pts, self.L)
        except Exception as erro:
            logger.warning("Engenheiro sem o retorno da %s: %s", nome, erro)
            return
        texto = F.fala_do_retorno(fb, conf)
        r = {"trecho": nome, "volta": volta.get("volta"), "aplicada": conf.get("aplicada"), "conf": conf, "texto": texto,
             "dito": False, "agendado": False, "motivo": None}
        self._retornos_da_volta[nome] = r
        motivo = None
        if conf.get("aplicada") is None:
            motivo = "sem a medida"
        elif self.perfil is None:
            motivo = "sem perfil"
        else:
            j = P.curva_seguinte(self.trechos, k)
            seguinte = self.trechos[j].nome
            plano = self.planos_das_curvas.get(seguinte) or {}
            ponto = plano.get("ponto")
            if ponto is None:
                fbj = self.fichas_base.get(seguinte)
                ponto = None if fbj is None else fbj["sPonto"]
            limite = self.perfil.total if ponto is None else self.perfil.dt(s, float(ponto)) - P.FOLGA_MINIMA_S
            for f in self.falas:
                if f["trechos"][0] == seguinte and f["tipo"] in ("ficha", "lembrete"):
                    limite = min(limite, self.perfil.dt(s, float(f["sFala"])) - INTERVALO_ANTES_DA_FALA_S)
            # o retorno comeca no mais tarde entre o fim da geracao do audio (a margem) e o comeco do trecho da curva
            # seguinte (a retomada desta curva), e acaba antes da fala dela
            ini = plano.get("sIniDoTrecho")
            if ini is None:
                ini = P.inicio_do_trecho_da_fala(self.perfil, self.track, self.trechos, j,
                                                 float(ponto) if ponto is not None else float(self.trechos[j].inicio_s))
            espera = self.perfil.dt(s, float(ini))
            atraso = max(MARGEM_DO_RETORNO_S, espera if espera < self.perfil.total / 2 else 0.0)
            dur = E.duracao_estimada(texto) * 1.2
            if limite - atraso >= P.LATENCIA_NO_JOGO_S + dur:
                self._pedir_a_voz(texto)
                chave = self.chave(texto)
                s_fala = round(self.perfil.s_em(self.perfil.t(s) + atraso), 1)
                self.falas.append({"tipo": "retorno", "chave": chave, "audio": f"/api/radio/engenheiro/audio/{chave}",
                                   "texto": texto, "sFala": s_fala, "duracaoS": round(dur, 2), "duracaoMedida": False,
                                   "trechos": [nome], "folgaS": {nome: round(limite - atraso - dur, 2)}})
                self.falas.sort(key=lambda f: f["sFala"])
                r["agendado"], r["sFala"] = True, s_fala
                self.versao += 1
            else:
                motivo = "não cabe antes da fala da curva seguinte"
        r["motivo"] = motivo
        self._registrar({"tipo": "retorno", "trecho": nome, "volta": r["volta"], "aplicada": conf.get("aplicada"),
                         "texto": texto, "agendado": r["agendado"], "sFala": r.get("sFala"), "motivo": motivo,
                         "t": self._relogio()})

    def _na_linha_que_conta(self, volta: Optional[Any], grade: Dict[str, np.ndarray], total: float,
                            perdas: Dict[str, float], conf: Optional[Dict[str, Any]],
                            foco_ficha: Optional[Dict[str, Any]] = None) -> None:
        """Itens 5 a 11: a fala da linha (o retorno da curva de foco, se nao foi dito depois dela, e o pedido de mais
        voltas), o bloco (as perdas, as analises e os retornos), a orientacao desobedecida e o fim do bloco."""
        if conf is not None and foco_ficha is not None and conf.get("trecho") == foco_ficha["trecho"]:
            nome = conf["trecho"]
            r = self._retornos_da_volta.get(nome)
            partes = []
            if not (r and r.get("dito")):
                partes.append(F.fala_do_retorno(foco_ficha, conf))
            if conf.get("pedidoDeMaisVoltas"):
                partes.append(F.fala_do_pedido(foco_ficha, VOLTAS_A_MAIS))
            if partes:
                texto = " ".join(partes)
                m = self._mensagem(f"retorno · {N.escrito(nome)}", texto, 8.0, ordem=ORDEM_DA_ANALISE)
                self._mensagens.append(m)
                self._registrar({"tipo": "retorno na linha", "volta": volta, "trecho": nome, "texto": texto,
                                 "ditoDepoisDaCurva": bool(r and r.get("dito"))})
            self.bloco["retornos"].setdefault(nome, []).append({"aplicada": conf.get("aplicada"), "conf": conf})
        for nome, r in self._retornos_da_volta.items():
            if foco_ficha is None or nome != foco_ficha["trecho"]:
                self.bloco["retornos"].setdefault(nome, []).append({"aplicada": r.get("aplicada"), "conf": r.get("conf")})
        # o bloco: as perdas de todas as curvas e as diferencas medidas (a analise de 22/11) na volta inteira
        b = self.bloco
        b["voltas"].append(volta)
        marcos = (self.marcos or {}).get("marcos") or []
        for k, t in enumerate(self.trechos):
            if not t.tem_curva:
                continue
            b["perdas"].setdefault(t.nome, []).append(float(perdas.get(t.nome, 0.0)))
            exp = self.explicacoes.get(t.nome)
            difs: List[Dict[str, Any]] = []
            if exp is not None and self.modelo is not None:
                try:
                    pm = E.medidas_da_curva(grade, self.track, self.trechos, k, self.lados.get(t.nome), marcos)
                    if pm is not None:
                        difs = E.diferencas(exp["medidas"], pm, self.modelo["grade"], grade, self.track, self.trechos, k)
                except Exception as erro:
                    logger.warning("Engenheiro sem a analise da %s: %s", t.nome, erro)
            b["analises"].setdefault(t.nome, []).append(difs)
        # a orientacao desobedecida: esta volta foi rapida (contou)
        d = self.debriefing
        if d is not None and d.get("pendente") and volta != d.get("volta"):
            if not d.get("repetida"):
                d["repetida"] = True
                self._mensagens.append(self._mensagem("orientação", d["orientacao"], 8.0, ordem=ORDEM_DO_TREINO))
                self._registrar({"tipo": "orientacao", "volta": volta, "evento": "repetida", "texto": d["orientacao"]})
            else:
                d.update(pendente=False, abandonado=True)
                self._registrar({"tipo": "orientacao", "volta": volta, "evento": "não obedecida de novo: fica na janela"})
        x = int(self.config.get("treinoVoltas") or 0)
        if x > 0 and len(b["voltas"]) >= x:
            self._fechar_o_bloco(volta)

    def _fechar_o_bloco(self, volta: Optional[Any], parado: bool = False) -> None:
        """Itens 6 e 7: o debriefing do bloco (o retorno das curvas instruidas e todas as curvas com perda acima do
        ruido, na ordem do tempo perdido) e a orientacao pelo volume: ate 60 s, a volta de delta; mais, os boxes."""
        b, self.bloco = self.bloco, self._bloco_novo()
        n = len(b["voltas"])
        nivel = self.config.get("nivel", E.NIVEL_PADRAO)
        itens: List[Dict[str, Any]] = []
        # pedido 58: os erros primeiro (a ultima frase de cada curva, que ja traz a causa e o que mudar)
        for nome, textos in b["erros"].items():
            texto = textos[-1]
            if " Mude: " in texto and nome not in self.cautela:     # ja saiu da cautela: o "ate passar limpo" venceu
                acao = (self.fichas_base.get(nome) or {}).get("acaoCurta")
                texto = texto[:texto.index(" Mude: ")] + " Depois você passou limpo." + (
                    f" Siga: {acao}." if acao else "")
            itens.append({"tipo": "erro", "trecho": nome, "texto": texto})
        for nome, rs in b["retornos"].items():
            fb = self._ficha_de(nome)
            if fb is None or not rs:
                continue
            aplicadas = sum(1 for r in rs if r.get("aplicada") is True)
            texto = F.fala_do_retorno_do_bloco(fb, aplicadas, len(rs), rs[-1].get("conf"))
            itens.append({"tipo": "retorno", "trecho": nome, "texto": texto})
        curvas = []
        for nome, ps in b["perdas"].items():
            if not ps or sum(ps) / len(ps) <= self.ruido_por_trecho.get(nome, float("inf")):
                continue
            rel = E.relatorio_do_treino({nome: b["analises"].get(nome, [])}, len(b["analises"].get(nome, [])) or 1)
            difs = rel[0]["diferencas"] if rel else []
            exp = self.explicacoes.get(nome) or {}
            texto = E.texto_da_curva_no_bloco(nome, R.numero_da_curva(nome), sum(ps), difs, nivel, exp.get("medidas"),
                                              self.L, self.pontos_dos_marcos,
                                              (exp.get("textos") or {}).get("iniciante") if nivel == "iniciante" else None,
                                              acao_curta=((self._ficha_de(nome) if nome in self.cautela
                                                           else self.fichas_base.get(nome)) or {}).get("acaoCurta"))
            curvas.append({"tipo": "curva", "trecho": nome, "perdaNoBlocoS": round(sum(ps), 3), "texto": texto})
        curvas.sort(key=lambda c: -c["perdaNoBlocoS"])
        itens.extend(curvas)
        volume = sum(E.duracao_estimada(i["texto"]) for i in itens)
        tipo = "delta" if volume <= E.VOLTA_LENTA_S else "box"
        orientacao = ("Mantenha o delta nesta volta." if tipo == "delta" else
                      "Box, box, venha para os boxes para a análise.")
        self.debriefing = {"tipo": tipo, "orientacao": orientacao, "itens": itens, "volumeS": round(volume, 1),
                           "volta": self._n(volta), "voltasDoBloco": [self._n(v) for v in b["voltas"]], "pendente": True,
                           "repetida": False,
                           "entregue": False, "abandonado": False}
        if not parado:
            self._mensagens.append(self._mensagem("orientação", orientacao, 8.0, ordem=ORDEM_DO_TREINO))
        self._registrar({"tipo": "bloco", "evento": "fim", "volta": volta, "voltas": list(b["voltas"]), "orientacao": tipo,
                         "volumeS": round(volume, 1), "itens": [{k2: i.get(k2) for k2 in ("tipo", "trecho", "texto", "perdaNoBlocoS")}
                                                                for i in itens]})
        if parado:
            self._entregar_o_debriefing(None, "boxes")

    def _entregar_o_debriefing(self, limite_s: Optional[float], onde: str) -> None:
        """Item 6: o debriefing vai para a fila do radio (sem a regra do pedido 45), logo atras da orientacao; na volta
        de delta, o que cabe em 60 s; nos boxes, tudo. O resto fica na janela e no app."""
        d = self.debriefing
        usado = 0.0
        ditos = 0
        for i in d["itens"]:
            dur = E.duracao_estimada(i["texto"])
            if limite_s is not None and usado + dur > limite_s:
                break
            usado += dur
            ditos += 1
            # na fila, logo atras da orientacao (a ordem dos itens do relatorio, decisao (A) de 26/11): com o carro
            # parado, o radio so fala a mensagem do engenheiro que esta na frente da fila
            self._mensagens.append(self._mensagem(f"debriefing · {N.escrito(i['trecho'])}", i["texto"], 30.0,
                                                  ordem=ORDEM_DO_RELATORIO))
        d.update(pendente=False, entregue=True, onde=onde, ditos=ditos)
        self._registrar({"tipo": "debriefing", "onde": onde, "ditos": ditos, "itens": len(d["itens"]), "volumeS": round(usado, 1)})

    def _debriefing_publico(self) -> Optional[Dict[str, Any]]:
        d = self.debriefing
        if d is None:
            return None
        return {k: d.get(k) for k in ("tipo", "orientacao", "volumeS", "volta", "voltasDoBloco", "pendente", "repetida",
                                      "entregue", "abandonado", "onde", "ditos")} | {
            "itens": [{k: i.get(k) for k in ("tipo", "trecho", "texto", "perdaNoBlocoS")} for i in d["itens"]]}

