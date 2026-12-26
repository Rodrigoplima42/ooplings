"""Explica em português, sem jargão, o que cada erro quer dizer."""

import re
import textwrap
from importlib import import_module

from resultado import Situacao

LARGURA = 76


def explicar(resultado, linguagem):
    """A explicação do erro que parou o programa, ou None se não houver uma."""
    if resultado.situacao is Situacao.NAO_TERMINA:
        return (
            "O programa não parou sozinho e precisei encerrá-lo. Procure um laço cuja condição\n"
            "nunca fica falsa."
        )
    if resultado.erro is None:
        return None
    erro = f"{resultado.erro.codigo}: {resultado.erro.mensagem}"
    tabela = import_module(f"explicacoes.{linguagem.id}").EXPLICACOES
    achada = next((texto for padrao, texto in tabela if re.search(padrao, erro)), None)
    return achada and textwrap.fill(" ".join(achada.split()), LARGURA, break_long_words=False)
