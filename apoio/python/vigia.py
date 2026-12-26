"""Roda um exercício em um processo separado e anota em um arquivo o erro que o derrubou.

Uso: vigia.py <anotação> <exercício>
"""

import json
import os
import re
import sys
import traceback
import types


def main():
    anotacao, arquivo = sys.argv[1:]

    def anotar(**erro):
        with open(anotacao, "w", encoding="utf-8") as saida:
            json.dump(erro, saida)
        return 1

    with open(arquivo, "rb") as entrada:
        fonte = entrada.read()
    try:
        codigo = compile(fonte, arquivo, "exec", dont_inherit=True)
    except SyntaxError as erro:
        codigo = type(erro).__name__
        return anotar(rodou=False, codigo=codigo, mensagem=erro.msg, linha=erro.lineno or 0, coluna=erro.offset or 0)

    # Daqui em diante, tudo deve parecer um "python3 exercicio.py" comum.
    modulo = types.ModuleType("__main__")
    modulo.__file__ = arquivo
    sys.modules["__main__"] = modulo
    sys.argv = [arquivo]
    sys.path[0] = os.path.dirname(arquivo)
    try:
        exec(codigo, modulo.__dict__)
    except SystemExit:
        raise
    except BaseException as erro:
        texto = "".join(traceback.TracebackException.from_exception(erro).format_exception_only()).strip()
        codigo = type(erro).__name__
        mensagem = re.sub(rf"^(?:\w+\.)*{codigo}(?:: )?", "", texto)  # às vezes, com o módulo na frente
        return anotar(rodou=True, codigo=codigo, mensagem=mensagem, linha=linha_no(arquivo, erro), coluna=0)
    return 0


def linha_no(arquivo, erro):
    """A linha mais funda que é do exercício, e não de um módulo que ele usa."""
    return max(
        (
            (profundidade, quadro.lineno)
            for profundidade, quadro in enumerate(traceback.extract_tb(erro.__traceback__))
            if quadro.filename == arquivo
        ),
        default=(0, 0),
    )[1]


sys.exit(main())
