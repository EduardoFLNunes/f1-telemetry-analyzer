"""O servidor HTTP que nao para de aceitar conexoes no Windows (pedido 52, 02/12, a demonstracao das 19h37).

No Python 3.9 com o laco Proactor do asyncio (o padrao no Windows), um cliente que abandona a conexao no meio do
`accept` (o `WinError 64`, ERROR_NETNAME_DELETED; ou a conexao resetada/abortada) faz o laco de aceitar registrar
"Accept failed on a socket" e **fechar o socket do servidor**: o processo continua vivo, mas a porta deixa de
existir e o app do jogo e a janela nao falam mais com o backend. Aconteceu em 02/12 as 19h39m17s, quando o jogo
tropecou (a memoria do jogo sem o processo por 2 s) e as conexoes do app do jogo cairam.

`instalar()` troca o `_start_serving` do laco Proactor por uma copia do original com uma unica diferenca: nesses
erros de conexao do lado do cliente, ele registra um aviso e volta a aceitar, sem fechar o servidor. Qualquer outro
`OSError` segue o caminho original. So no Windows; instalar duas vezes nao muda nada.
"""
from __future__ import annotations

import logging
import sys

logger = logging.getLogger(__name__)

ERROS_DO_CLIENTE_WIN = {64, 10053, 10054}     # ERROR_NETNAME_DELETED, WSAECONNABORTED, WSAECONNRESET
_instalado = False


def erro_do_cliente(exc: BaseException) -> bool:
    """O erro e da conexao que estava chegando (o cliente desistiu), e nao do socket do servidor?"""
    if isinstance(exc, (ConnectionResetError, ConnectionAbortedError)):
        return True
    return isinstance(exc, OSError) and getattr(exc, "winerror", None) in ERROS_DO_CLIENTE_WIN


def instalar() -> bool:
    """Instala a correcao no laco Proactor (so no Windows). Devolve True se esta instalada."""
    global _instalado
    if _instalado:
        return True
    if sys.platform != "win32":
        return False
    from asyncio import exceptions, proactor_events, trsock

    def _start_serving(self, protocol_factory, sock, sslcontext=None, server=None, backlog=100,
                       ssl_handshake_timeout=None):

        def loop(f=None):
            try:
                if f is not None:
                    conn, addr = f.result()
                    protocol = protocol_factory()
                    if sslcontext is not None:
                        self._make_ssl_transport(conn, protocol, sslcontext, server_side=True,
                                                 extra={"peername": addr}, server=server,
                                                 ssl_handshake_timeout=ssl_handshake_timeout)
                    else:
                        self._make_socket_transport(conn, protocol, extra={"peername": addr}, server=server)
                if self.is_closed():
                    return
                f = self._proactor.accept(sock)
            except OSError as exc:
                if sock.fileno() != -1 and erro_do_cliente(exc) and not self.is_closed():
                    # a diferenca: o cliente desistiu da conexao; o servidor continua aceitando
                    logger.warning("Uma conexao caiu no accept (%s); o servidor continua aceitando", exc)
                    self.call_soon(loop)
                    return
                if sock.fileno() != -1:
                    self.call_exception_handler({"message": "Accept failed on a socket", "exception": exc,
                                                 "socket": trsock.TransportSocket(sock)})
                    sock.close()
            except exceptions.CancelledError:
                sock.close()
            else:
                self._accept_futures[sock.fileno()] = f
                f.add_done_callback(loop)

        self.call_soon(loop)

    proactor_events.BaseProactorEventLoop._start_serving = _start_serving
    _instalado = True
    return True
