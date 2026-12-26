import re
import subprocess

from processo import Indisponivel, Servidor, executar
from resultado import Resultado, Situacao

from .base import APOIO, CACHE, Linguagem, assinatura, concluir, localizar, nao_entendeu

COMPILADOR = APOIO / "java" / "Compilador.java"
RAPIDO = ["-XX:TieredStopAtLevel=1", "-XX:+UseSerialGC"]
QUEDA = re.compile(r'^Exception in thread "[^"]*" ([\w.$]+)(?:: (.*?))?\n(?=\t(?:at|\.\.\.)|Caused by|\Z)', re.S | re.M)


class Java(Linguagem):
    id = "java"
    nome = "Java"
    extensao = "java"
    minimo = (25,)
    precisa = "o JDK 25 ou mais novo"
    texto = r""" "{3}[\s\S]*?"{3}|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])+' """
    palavras = """abstract boolean break byte case catch char class continue default do double else enum
        extends false final finally float for if implements import instanceof int interface long new null
        package permits private protected public record return sealed short static super switch this throw
        throws true try var void while yield"""

    def arquivo(self, numero):
        return f"Ex{numero:03}.java"  # em Java, o arquivo costuma ter o nome da classe

    def instalada(self):
        return self._versao_serve(["javac", "-version"], r"javac (\d+)")

    def _preparar(self):
        versao = subprocess.run(["javac", "-version"], capture_output=True, text=True).stdout
        classes = CACHE / f"java-{assinatura(versao, COMPILADOR)}"
        if not (classes / "Compilador.class").exists():
            r = subprocess.run(["javac", "-d", classes, COMPILADOR], capture_output=True, text=True)
            if r.returncode != 0:
                raise Indisponivel(r.stderr)
        self._servidor = Servidor(["java", *RAPIDO, "-Xmx384m", "-cp", classes, "Compilador"])
        # O primeiro pedido é o mais lento, porque o javac ainda está carregando.
        self._servidor.pedir(COMPILADOR, classes)

    def rodar(self, fonte, pasta):
        if erros := self._servidor.pedir(fonte, pasta):
            return nao_entendeu(fonte, erros)
        # A pilha curta é porque a de um StackOverflowError passaria do limite de saída.
        opcoes = ["-Xmx256m", "-XX:MaxJavaStackTraceDepth=50", "-Dstdout.encoding=UTF-8", "-Dstderr.encoding=UTF-8"]
        r = executar(["java", *RAPIDO, *opcoes, "-cp", pasta, fonte.stem])
        queda = QUEDA.search(r.erros)
        if r.codigo is None or not queda:
            return concluir(r)
        linha = re.search(rf"\({re.escape(fonte.name)}:(\d+)\)", r.erros[queda.end() :])
        tipo = queda[1].rpartition(".")[2]
        erro = localizar(fonte, tipo, queda[2] or "", int(linha[1]) if linha else 0)
        return Resultado(Situacao.CAIU, r.saida, erro)
