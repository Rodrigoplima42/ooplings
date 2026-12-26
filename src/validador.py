"""Para quem mexe no conteúdo: confere se todo original falha, toda solução passa e os textos existem."""

import os
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from executor import avaliar
from explicador import explicar
from resultado import Situacao

MINIMO_DICAS = 2
MAIOR_LINHA = 76
MAIOR_TEORIA = 34  # linhas, para caber na tela


def validar(curso, exercicios):
    pares = [(e, l) for e in exercicios for l in curso.disponiveis(e)]
    for linguagem in curso.instaladas:
        linguagem.preparar()
    with ThreadPoolExecutor(os.cpu_count()) as juntos:
        rodados = juntos.map(lambda par: conferir(*par), pares)
        problemas = [f"✗ {e.nome} em {l.nome}: {p}" for (e, l), achados in zip(pares, rodados) for p in achados]
    problemas += [f"✗ {e.nome}: {p}" for e in exercicios for p in conferir_textos(e)]
    total = f"{len(exercicios)} exercícios, {len(pares)} versões conferidas, {len(problemas)} problema(s)."
    print(*problemas, total, sep="\n")
    return not problemas


def conferir(exercicio, linguagem):
    problemas = []
    original = avaliar(exercicio, linguagem, exercicio.original(linguagem))
    if original.passou:
        problemas.append("o original já passa sem o aluno fazer nada")
    if original.erro and not explicar(original, linguagem):
        problemas.append("falta explicar: " + resumir(original))
    if original.erro and not original.erro.linha:
        problemas.append("o erro não aponta uma linha: " + resumir(original))

    fonte = exercicio.solucao(linguagem)
    solucao = avaliar(exercicio, linguagem, fonte)
    if not solucao.passou:
        problemas.append("a solução não passa: " + resumir(solucao))
    if linguagem.id == "cpp":
        with tempfile.TemporaryDirectory(prefix="ooplings-") as pasta:
            inteira = linguagem.rodar(fonte, Path(pasta), com_atalho=False)
        if not inteira.passou:
            problemas.append("falta um #include na solução: " + resumir(inteira))
    return problemas


def conferir_textos(exercicio):
    primeira = exercicio.linguagens[0]
    for linguagem in exercicio.linguagens:
        if exercicio.titulo_em(linguagem) != exercicio.titulo:
            yield f"o título em {linguagem.nome} é outro"
        if exercicio.saida_esperada(linguagem) != exercicio.saida_esperada(primeira):
            yield f"a saída esperada em {linguagem.nome} não é a mesma de {primeira.nome}"
        if not exercicio.saida_esperada(linguagem):
            yield f"falta a saída esperada em {linguagem.nome}"
        if len(exercicio.dicas(linguagem)) < MINIMO_DICAS:
            yield f"tem menos de {MINIMO_DICAS} dicas em {linguagem.nome}"

        titulo, conceito, nesta = exercicio.teoria(linguagem)
        if not (titulo and conceito and nesta):
            yield f"falta a teoria em {linguagem.nome}"
        if len(f"{conceito}\n{nesta}".splitlines()) > MAIOR_TEORIA:
            yield f"a teoria em {linguagem.nome} passa de {MAIOR_TEORIA} linhas"
        comparacao = exercicio.comparacao.get(linguagem.id, "")
        if len(exercicio.linguagens) > 1 and "\n\n" not in comparacao:
            yield f"falta o trecho ou a nota da comparação em {linguagem.nome}"

        # O trecho mostrado na comparação tem de ser mesmo o da solução.
        solucao = {l.strip() for l in exercicio.solucao(linguagem).read_text(encoding="utf-8").splitlines()}
        for linha in comparacao.partition("\n\n")[0].splitlines():
            if linha.strip() not in solucao | {"...", "// ...", "# ..."}:
                yield f"a comparação em {linguagem.nome} tem uma linha que não está na solução: {linha.strip()}"
        for linha in "\n".join([conceito, nesta, comparacao, *exercicio.dicas(linguagem)]).splitlines():
            if len(linha) > MAIOR_LINHA:
                yield f"linha com mais de {MAIOR_LINHA} colunas em {linguagem.nome}: {linha}"


def resumir(r):
    """Em uma linha só, o motivo de o exercício não ter passado."""
    if r.erro:
        return f"linha {r.erro.linha}: {r.erro.codigo}: {r.erro.mensagem}"
    if r.situacao is Situacao.NAO_TERMINA:
        return "não termina"
    return (r.regra or "saída: " + r.saida).replace("\n", " ")
