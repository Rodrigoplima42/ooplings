"""Avalia um exercício em uma linguagem: roda, compara a saída e confere as regras."""

import tempfile
from pathlib import Path

from processo import Indisponivel
from realce import sem_comentarios
from resultado import Resultado, Situacao


def avaliar(exercicio, linguagem, fonte=None):
    """A fonte é o arquivo do aluno, o original ou a solução do exercício."""
    fonte = fonte or exercicio.arquivo(linguagem)
    linguagem.preparar()
    with tempfile.TemporaryDirectory(prefix="ooplings-") as pasta:
        resultado = linguagem.rodar(fonte, Path(pasta))
    if resultado.situacao is not Situacao.NAO_TERMINA:
        resultado.saida = normalizar(resultado.saida)
    if not resultado.passou:
        return resultado

    esperada = normalizar(exercicio.saida_esperada(linguagem))
    if esperada != resultado.saida:
        return Resultado(Situacao.SAIDA_DIFERENTE, resultado.saida, esperada=esperada)
    codigo = sem_comentarios(fonte.read_text(encoding="utf-8", errors="replace"), linguagem)
    for regra in exercicio.regras:
        if regra.quebrada(codigo, linguagem):
            return Resultado(Situacao.FORA_DA_REGRA, resultado.saida, regra=regra.mensagem)
    return resultado


def aquecer(linguagens):
    """Abre os compiladores antes de alguém precisar deles, para a troca de linguagem ser na hora."""
    for linguagem in linguagens:
        try:
            linguagem.preparar()
        except Indisponivel:
            pass  # quem escolher essa linguagem vai ver o problema


def normalizar(texto):
    """Ignora espaços no fim das linhas e linhas em branco no fim do texto."""
    return "\n".join(linha.rstrip() for linha in texto.split("\n")).rstrip()
