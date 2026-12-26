"""As linguagens do ooplings, na ordem das teclas de 1 a 5."""

from concurrent.futures import ThreadPoolExecutor

from .cpp import Cpp
from .csharp import CSharp
from .java import Java
from .php import Php
from .python import Python

LINGUAGENS = (Java(), CSharp(), Python(), Php(), Cpp())


def por_id(id):
    return next((linguagem for linguagem in LINGUAGENS if linguagem.id == id), None)


def por_nome(nome):
    """Aceita o nome, como em C#, e também a extensão do arquivo, como em cs."""
    nome = nome.lower()
    return next((l for l in LINGUAGENS if nome in (l.id, l.nome.lower(), l.extensao)), None)


def instaladas():
    with ThreadPoolExecutor(len(LINGUAGENS)) as juntas:
        return [l for l, tem in zip(LINGUAGENS, juntas.map(lambda l: l.instalada(), LINGUAGENS)) if tem]
