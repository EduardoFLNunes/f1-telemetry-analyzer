"""02/12, 19h39: o backend da demonstracao parou de aceitar conexoes depois de um `WinError 64` no `accept` (o laco
Proactor do Python 3.9 fechava o socket do servidor). Com `servidor_no_windows.instalar()`, ele continua aceitando."""
from __future__ import annotations

import asyncio
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from core import servidor_no_windows as S  # noqa: E402

pytestmark = pytest.mark.skipif(sys.platform != "win32", reason="o laco Proactor e so do Windows")


def _erro_64() -> OSError:
    e = OSError(22, "O nome da rede especificado não está mais disponível")
    e.winerror = 64
    return e


def test_os_erros_do_cliente():
    assert S.erro_do_cliente(_erro_64())
    assert S.erro_do_cliente(ConnectionResetError())
    outro = OSError(9, "bad file descriptor")
    assert not S.erro_do_cliente(outro)


async def _servidor_responde_depois_de_um_accept_que_falhou():
    loop = asyncio.get_running_loop()
    original = loop._proactor.accept
    falhou = {"n": 0}

    def accept_que_falha_uma_vez(sock):
        if falhou["n"] == 0:
            falhou["n"] += 1
            f = loop.create_future()
            f.set_exception(_erro_64())
            return f
        return original(sock)

    loop._proactor.accept = accept_que_falha_uma_vez

    async def atender(reader, writer):
        writer.write(b"ok")
        await writer.drain()
        writer.close()

    servidor = await asyncio.start_server(atender, "127.0.0.1", 0)
    porta = servidor.sockets[0].getsockname()[1]
    try:
        await asyncio.sleep(0.2)                         # o accept que falha ja passou
        assert falhou["n"] == 1
        reader, writer = await asyncio.wait_for(asyncio.open_connection("127.0.0.1", porta), 3)
        dados = await asyncio.wait_for(reader.read(10), 3)
        writer.close()
        return dados
    finally:
        servidor.close()


def test_o_servidor_continua_aceitando_depois_do_winerror_64():
    assert S.instalar() is True and S.instalar() is True          # instalar duas vezes nao muda nada
    loop = asyncio.ProactorEventLoop()
    try:
        assert loop.run_until_complete(_servidor_responde_depois_de_um_accept_que_falhou()) == b"ok"
    finally:
        loop.close()


def test_o_main_instala_a_correcao():
    src = (Path(__file__).resolve().parents[1] / "main.py").read_text("utf-8")
    assert "servidor_no_windows.instalar()" in src
