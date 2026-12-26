"""Separa o código em partes, para colorir como um editor faria e para ignorar os comentários."""

import re
from functools import cache

from terminal import amarelo, ciano, magenta, verde

CORES = {"texto": amarelo, "comentario": verde, "palavra": magenta, "tipo": ciano, "numero": amarelo}


@cache
def _partes(linguagem):
    # A ordem importa: dentro de um texto ou de um comentário, nada mais é colorido.
    return re.compile(
        rf"""
        (?P<texto>{linguagem.texto})
        |(?P<comentario>{linguagem.marca_comentario})
        |(?P<palavra>(?<![$\w])(?:{"|".join(linguagem.palavras.split())})\b)
        |(?P<tipo>(?<![$\w])[A-Z]\w*|(?<!\w)@\w+|\bstd::\w+)
        |(?P<numero>\b\d[\d_]*(?:\.\d+)?\b)
        """,
        re.VERBOSE,
    )


def colorir(codigo, linguagem):
    return _partes(linguagem).sub(lambda parte: CORES[parte.lastgroup](parte[0]), codigo)


def sem_comentarios(codigo, linguagem):
    return _partes(linguagem).sub(lambda parte: "" if parte.lastgroup == "comentario" else parte[0], codigo)
