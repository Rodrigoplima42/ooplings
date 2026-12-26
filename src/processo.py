"""Roda outros programas com limite de tempo e de saída, e conversa com os que ficam abertos."""

import json
import os
import select
import selectors
import subprocess
import threading
import time
from dataclasses import dataclass

LIMITE_SEGUNDOS = 5
LIMITE_SAIDA = 50_000  # bytes
ESPERA_COMPILADOR = 60  # segundos

# Os segundos de processador só servem para o caso de o ooplings ser morto e deixar para trás um
# exercício que não termina. Cada limite no seu ulimit: o sh do Debian não aceita vários juntos.
COM_LIMITES = 'ulimit -c 0; ulimit -t {tempo}; {memoria}exec "$0" "$@"'


class Indisponivel(Exception):
    """A linguagem está instalada, mas algo de que o ooplings precisa não funcionou."""


@dataclass
class Execucao:
    saida: str
    erros: str
    codigo: int | None  # None se precisou ser encerrado


def executar(comando, *, entrada="", pasta=None, ambiente=None, segundos=LIMITE_SEGUNDOS, limite=LIMITE_SAIDA, memoria=0):
    """A memória é em KB, e 0 deixa sem limite."""
    limites = COM_LIMITES.format(tempo=segundos * 4, memoria=f"ulimit -v {memoria}; " if memoria else "")
    processo = subprocess.Popen(
        ["sh", "-c", limites, *map(str, comando)],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=pasta,
        env=ambiente,
    )
    lido = {processo.stdout: b"", processo.stderr: b""}
    prazo = time.monotonic() + segundos
    with processo, selectors.DefaultSelector() as canos:
        try:
            processo.stdin.write(entrada.encode())
            processo.stdin.close()
        except BrokenPipeError:
            pass  # terminou sem ler o que tinha para ler, e tudo bem
        for cano in lido:
            canos.register(cano, selectors.EVENT_READ)
        try:
            while canos.get_map() and max(map(len, lido.values())) <= limite and time.monotonic() < prazo:
                for pronto, _ in canos.select(max(0, prazo - time.monotonic())):
                    pedaco = os.read(pronto.fd, 65536)
                    lido[pronto.fileobj] += pedaco
                    if not pedaco:
                        canos.unregister(pronto.fileobj)
            codigo = None if canos.get_map() else processo.wait(max(0.1, prazo - time.monotonic()))
        except subprocess.TimeoutExpired:
            codigo = None
        finally:
            processo.kill()  # não faz nada se já terminou
    saida, erros = (texto.decode(errors="replace") for texto in lido.values())
    return Execucao(saida, erros, codigo)


class Servidor:
    """Um compilador que fica aberto entre um pedido e outro, porque o que demora nele é abrir.

    Ele lê um pedido por linha, com os campos separados por tab, e responde uma linha de JSON. Termina
    sozinho quando a entrada acaba, mesmo que o ooplings tenha sido morto.
    """

    def __init__(self, comando):
        self._comando = [str(parte) for parte in comando]
        self._vez = threading.Lock()
        self._processo = None

    def pedir(self, *campos):
        with self._vez:
            for _ in range(2):  # se ele caiu desde o último pedido, abre outro
                if self._processo is None or self._processo.poll() is not None:
                    self._abrir()
                resposta = self._perguntar("\t".join(map(str, campos)))
                if resposta:
                    return json.loads(resposta)
                self._encerrar()
        raise Indisponivel("O compilador parou de responder.")

    def _abrir(self):
        self._processo = subprocess.Popen(
            self._comando,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            start_new_session=True,  # um Ctrl+C é para o ooplings, que fecha a entrada dele
            encoding="utf-8",
        )

    def _perguntar(self, linha):
        try:
            self._processo.stdin.write(linha + "\n")
            self._processo.stdin.flush()
        except BrokenPipeError:
            return ""
        # A resposta é uma linha só, escrita de uma vez.
        pronto, _, _ = select.select([self._processo.stdout], [], [], ESPERA_COMPILADOR)
        return self._processo.stdout.readline() if pronto else ""

    def _encerrar(self):
        self._processo.kill()
        self._processo.wait()
        self._processo = None
