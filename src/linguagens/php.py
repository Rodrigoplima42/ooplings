import json
import re

from processo import executar
from resultado import Resultado, Situacao

from .base import APOIO, Linguagem, concluir, localizar

# O que não depende da configuração de cada máquina.
OPCOES = [
    "display_errors=0", "log_errors=0", "error_reporting=-1", "memory_limit=128M", "output_buffering=0",
    "short_open_tag=0", "zend.assertions=1", "date.timezone=UTC", "precision=14", "serialize_precision=-1",
    "auto_prepend_file=", "auto_append_file=", "xdebug.mode=off",
]
CHAMADA = re.compile(r"(?:, called| passed(?= in)) in (.+?) on line (\d+)(?: and defined.*)?")


class Php(Linguagem):
    id = "php"
    nome = "PHP"
    extensao = "php"
    minimo = (8, 3)
    precisa = "o PHP 8.3 ou mais novo, o de linha de comando"
    marca_comentario = r"//.*|/\*[\s\S]*?\*/|\#(?!\[).*"
    texto = r""" "(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*' """
    palavras = r"""<\?php abstract and array as bool break callable case catch class clone const continue
        declare default do echo else elseif enum exit extends false final finally float fn for foreach
        function global if implements instanceof int interface isset iterable match mixed namespace never
        new null object or parent print private protected public readonly require return self static string
        switch throw trait true try unset use void while yield"""

    def instalada(self):
        return self._versao_serve(["php", "--version"], r"^PHP (\d+\.\d+)")

    def rodar(self, fonte, pasta):
        anotacao = pasta / "erro.json"
        comando = ["php"]
        for opcao in OPCOES:
            comando += ["-d", opcao]
        r = executar([*comando, APOIO / "php" / "vigia.php", fonte, anotacao], pasta=pasta)
        if r.codigo is None or not anotacao.exists():
            return concluir(r)
        relato = json.loads(anotacao.read_text(encoding="utf-8"))
        situacao = Situacao.NAO_ENTENDEU if relato["tipo"] == "leitura" else Situacao.CAIU
        return Resultado(situacao, r.saida, _localizar(fonte, relato))


def _localizar(fonte, relato):
    mensagem, locais = relato["mensagem"], relato["locais"]
    # Se faltou um valor para uma função ou se ele é do tipo errado, quem errou foi quem a chamou.
    if chamada := CHAMADA.search(mensagem):
        locais = [[chamada[1], int(chamada[2])], *locais]
        mensagem = CHAMADA.sub(" passed" if " passed in" in chamada[0] else "", mensagem)
    mensagem = mensagem.replace(f" in {fonte}:", " on line ")
    linha = next((numero for arquivo, numero in locais if arquivo == str(fonte)), 0)
    # Um bloco sem fim só é percebido no fim do arquivo, mas a mensagem diz onde ele começa.
    if comeco := re.match(r"Unclosed .* on line (\d+)", mensagem):
        linha = int(comeco[1])
    erro = localizar(fonte, relato["nome"], mensagem, linha)
    erro.linha_de_cima = _linha_de_cima(fonte, erro)
    return erro


def _linha_de_cima(fonte, erro):
    """Se o que o PHP estranhou é a primeira coisa da linha, o que falta deve estar no fim da de cima."""
    achado = re.match(r'syntax error, unexpected [^",]*"(.+?)"(,|$)', erro.mensagem)
    if not achado or not erro.trecho.lstrip(" \t\"'").startswith(achado[1]):
        return None
    linhas = fonte.read_text(encoding="utf-8", errors="replace").splitlines()
    for numero in range(erro.linha - 1, 0, -1):
        texto = linhas[numero - 1].strip()
        if texto and not texto.startswith("//"):
            return None if texto == "<?php" else (numero, linhas[numero - 1])
    return None
