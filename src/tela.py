"""Tudo o que é impresso na tela."""

import re
from itertools import zip_longest
from pathlib import Path

from explicador import explicar
from linguagens import LINGUAGENS
from realce import colorir
from resultado import Situacao
from terminal import amarelo, apagado, ciano, magenta, negrito, verde, vermelho

NOME_DE_ERRO = re.compile(r"CS\d{4}|[A-Z][\w\\]*|Fatal error")
MAX_LINHAS_SEM_FIM = 8
LARGURA_BARRA = 30


def cabecalho(curso, exercicio, linguagem):
    feitos, total = curso.total_feitos, len(curso.exercicios)
    cheio = feitos * LARGURA_BARRA // total
    barra = verde("█" * cheio) + apagado("░" * (LARGURA_BARRA - cheio))
    print(f"{negrito('OOPLINGS')}  {barra}  {feitos}/{total}\n")
    print(negrito(f"Exercício {exercicio.numero}: {exercicio.titulo}"))
    print(escolha_de_linguagem(curso, exercicio, linguagem))
    print(ciano(caminho(exercicio.arquivo(linguagem))) + "\n")


def escolha_de_linguagem(curso, exercicio, atual):
    """As teclas de 1 a 5, com uma marca nas linguagens em que o exercício já passou."""
    opcoes = []
    for numero, linguagem in enumerate(LINGUAGENS, start=1):
        if linguagem not in curso.disponiveis(exercicio):
            continue
        nome = f"[{numero}] {linguagem.nome}"
        nome = f"▶{negrito(magenta(nome))}" if linguagem == atual else f" {nome}"
        opcoes.append(nome + (verde(" ✓") if curso.feito(exercicio, linguagem) else "  "))
    return " ".join(opcoes).rstrip()


def resultado(r, linguagem):
    saida = r.saida
    if r.situacao is Situacao.NAO_TERMINA:
        saida = "\n".join(saida.split("\n")[:MAX_LINHAS_SEM_FIM])
    _saida(saida)

    match r.situacao:
        case Situacao.PASSOU:
            print(verde(negrito("✓ Passou!")))
        case Situacao.NAO_ENTENDEU:
            print(vermelho(negrito(f"✗ O {linguagem.nome} não aceitou o código")))
            _erro(r.erro, r.outros_erros)
        case Situacao.CAIU:
            print(vermelho(negrito("✗ Um erro derrubou o programa")))
            _erro(r.erro, 0)
        case Situacao.FALHOU:
            print(vermelho(negrito("✗ O programa terminou avisando que algo deu errado")))
        case Situacao.SAIDA_DIFERENTE:
            print(vermelho(negrito("✗ Roda, mas a saída não é a esperada")))
            _primeira_diferenca(r.esperada, r.saida)
        case Situacao.FORA_DA_REGRA:
            print(amarelo(negrito("✗ A saída está certa, mas falta o principal")))
            _recuado(r.regra)
        case Situacao.NAO_TERMINA:
            print(vermelho(negrito("✗ O programa não termina")))


def _erro(erro, outros):
    # O nome do erro faz parte do que se vê no dia a dia. Os outros códigos são só nossos.
    nome = f"{erro.codigo}: " if NOME_DE_ERRO.fullmatch(erro.codigo) else ""
    print()
    if not erro.linha:
        print(nome + erro.mensagem + "\n")
        return
    print(vermelho(f"linha {erro.linha}: ") + nome + erro.mensagem)
    if erro.linha_de_cima:
        numero, texto = erro.linha_de_cima
        print(apagado(f"{numero:5} | ") + texto.replace("\t", " "))
    margem = f"{erro.linha:5} | "
    print(apagado(margem) + erro.trecho.replace("\t", " "))
    if erro.coluna > 0:
        print(" " * (len(margem) + erro.coluna - 1) + vermelho("^"))
    if outros:
        print(apagado(f"e mais {outros} erro{'s' if outros > 1 else ''}, que pode{'m' if outros > 1 else ''} sumir com este"))
    print()


def _saida(texto):
    if not texto.strip():
        return
    print(apagado("Saída do programa:"))
    _recuado(texto)


def _primeira_diferenca(esperada, obtida):
    pares = zip_longest(esperada.split("\n"), obtida.split("\n") if obtida else [])
    for numero, (a, b) in enumerate(pares, start=1):
        if a != b:
            print(f"  A primeira diferença está na linha {numero} da saída:")
            print("    esperado:", "(nada)" if a is None else f'"{a}"')
            print("    obtido:  ", "(nada)" if b is None else f'"{b}"')
            return


def dicas(exercicio, linguagem, r, quantas):
    """O botão de dica: explica o erro atual e mostra as primeiras dicas do exercício."""
    print()
    if explicacao := explicar(r, linguagem):
        print(amarelo(negrito("O que esse erro quer dizer")))
        _recuado(explicacao)
    todas = exercicio.dicas(linguagem)
    for numero, dica in enumerate(todas[: max(quantas, 0)], start=1):
        print(amarelo(negrito(f"Dica {numero} de {len(todas)}")))
        _recuado(dica)


def teoria(exercicio, linguagem):
    """O botão de teoria: o conceito, e como ele é nesta linguagem, sem entregar a resposta."""
    titulo, conceito, nesta = exercicio.teoria(linguagem)
    print(amarelo(negrito(f"Teoria: {titulo}")) + "\n")
    _com_codigo(conceito, linguagem)
    print("\n" + amarelo(negrito(f"Em {linguagem.nome}")) + "\n")
    _com_codigo(nesta, linguagem)


def comparacao(exercicio, linguagem, outra):
    """O botão de comparar: o mesmo trecho em duas linguagens, e o que é só da segunda."""
    print(amarelo(negrito(f"Comparação: {linguagem.nome} e {outra.nome}")) + "\n")
    print(exercicio.comparacao[""] + "\n")
    for qual in (linguagem, outra):
        codigo, _, nota = exercicio.comparacao[qual.id].partition("\n\n")
        print(negrito(qual.nome))
        _com_codigo(codigo, qual)
        print()
        if qual is outra:
            _com_codigo(nota, qual)
            print(apagado(f"\nA solução inteira: {caminho(exercicio.solucao(outra))}"))


def _com_codigo(texto, linguagem):
    """Os exemplos de código são as linhas recuadas."""
    for linha in texto.split("\n"):
        print("  " + (colorir(linha, linguagem) if linha.startswith("    ") else linha) if linha else "")


def _recuado(texto):
    for linha in texto.split("\n"):
        print("  " + linha)
    print()


def solucao(exercicio, linguagem):
    print(apagado(f"Compare com: {caminho(exercicio.solucao(linguagem))}"))


def conclusao(curso, exercicio):
    """O exercício só conta como feito depois de passar em todas as linguagens."""
    if faltam := curso.faltam(exercicio):
        print("\n" + amarelo(f"Para concluir, falta passar em {nomes(faltam)}."))
    else:
        print("\n" + verde(negrito("Exercício concluído!")))


def nomes(linguagens):
    *varias, ultima = (linguagem.nome for linguagem in linguagens)
    return f"{', '.join(varias)} e {ultima}" if varias else ultima


def mapa(curso, atual):
    print(negrito(f"Progresso: {curso.total_feitos}/{len(curso.exercicios)}") + "\n")
    _tabela(curso, atual)


def lista(curso):
    _tabela(curso, None)
    print(f"Feitos: {curso.total_feitos}/{len(curso.exercicios)}")


def _tabela(curso, atual):
    """Uma linha por exercício, com uma coluna para cada linguagem instalada."""
    titulo = max(24, *(len(e.titulo) for e in curso.exercicios))
    nomes = "  ".join(l.nome for l in curso.instaladas)
    for topico, grupo in curso.por_topico:
        print(f"{negrito(f'{topico:<{titulo + 9}}')}{apagado(nomes)}")
        for e in grupo:
            marcas = "  ".join(_marca(curso, e, l) + " " * (len(l.nome) - 1) for l in curso.instaladas)
            seta = amarelo("▶") if e == atual else " "
            feito = verde("✓") if curso.feito(e) else apagado("·")
            print(f" {seta}{feito} {e.numero:3}  {e.titulo:<{titulo}} {marcas}".rstrip())
        print()


def _marca(curso, exercicio, linguagem):
    if linguagem not in exercicio.linguagens:
        return " "
    return verde("✓") if curso.feito(exercicio, linguagem) else apagado("·")


def fim():
    print(verde(negrito("Você terminou todos os exercícios. Parabéns!")))


def caminho(arquivo):
    """Relativo à pasta atual, se estiver dentro dela."""
    atual = Path.cwd()
    return str(arquivo.relative_to(atual) if arquivo.is_relative_to(atual) else arquivo)
