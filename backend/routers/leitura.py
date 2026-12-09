"""Rotas de leitura das telas Sessoes, Volta e Evolucao (pedido 30).

So leem arquivos que ja existem na pasta do repositorio configurada na Coleta de
dados (`main.app_config.coach_root()`); nenhuma calcula um numero novo. O que
cada uma le esta em `core/leitura/arquivos.py`.
"""
import asyncio

from fastapi import APIRouter

import main
from core.leitura import arquivos

router = APIRouter()
leitor_do_store = arquivos.LeitorDoStore(volta_do_modelo=lambda: main.app_config.volta_do_modelo())


def _raiz():
    return main.app_config.coach_root()


@router.get("/api/evolucao/resumo")
async def get_evolucao_resumo():
    return await asyncio.to_thread(arquivos.ler_resumo, _raiz())


@router.get("/api/evolucao/sessoes/{sessao}")
async def get_evolucao_sessao(sessao: str):
    return await asyncio.to_thread(arquivos.ler_sessao, _raiz(), sessao)


@router.get("/api/coach/referencias")
async def get_coach_referencias():
    return await asyncio.to_thread(arquivos.ler_referencias, _raiz(), arquivos.PISTA, main.app_config.volta_do_modelo())


@router.get("/api/store/numeros")
async def get_store_numeros():
    """Pedido 45 (B.2): o numero do jogo de cada volta do store (o mesmo do radio), para a tela Volta."""
    from core.coleta.estado import numeros_do_store

    return numeros_do_store(_raiz())


@router.get("/api/curvas/nomes")
async def get_nomes_das_curvas():
    """ADR 0033, decisoes de 02/12 a tarde, itens 4 a 6: o nome de cada curva (ou o numero, com a chave
    `nomesDasCurvas` em "numeros"), para as tabelas e os mapas do app do Windows."""
    from core.engenheiro import nomes as N

    if not N._estado["nomes"]:
        N.configurar(nomes=N.ler([_raiz(), main.RUNTIME_ROOT, main.RESOURCE_ROOT], arquivos.PISTA))
    return N.publico([f"C{k:02d}" for k in range(1, 15)])


@router.get("/api/store/voltas/{lap_id}")
async def get_store_volta(lap_id: str):
    # ADR 0033, decisoes de 02/12: a volta da demonstracao vem da memoria do backend, nunca do store
    if lap_id.startswith(main.demonstracao.PREFIXO_DA_VOLTA):
        if main.voltas_da_demonstracao is None:
            return {"disponivel": False, "motivo": "o modo de demonstração está desligado"}
        return main.voltas_da_demonstracao.volta(lap_id)
    return await asyncio.to_thread(leitor_do_store.ler_volta, _raiz(), lap_id)


@router.get("/api/geometria/oficial")
async def get_geometria_oficial():
    return await asyncio.to_thread(arquivos.ler_geometria, _raiz())
