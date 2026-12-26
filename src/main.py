"""O ooplings mostra um exercício de orientação a objetos por vez, na linguagem que você escolher, e o
reavalia sempre que o arquivo é salvo."""

import signal
import sys
from pathlib import Path

import linguagens
import tela
from curso import Curso
from executor import avaliar
from interativo import Interativo
from processo import Indisponivel
from terminal import Terminal
from validador import validar

AJUDA = """\
Uso: ./ooplings [comando]

  (sem comando)                 modo interativo: reavalia a cada vez que você salva o arquivo
  rodar [n] [linguagem]         avalia um exercício uma vez
  dica [n] [linguagem]          explica o erro atual e mostra a primeira dica
  teoria [n] [linguagem]        explica a teoria por trás do exercício
  lista                         mostra os exercícios e em quais linguagens você já passou
  recomecar <n> [linguagem]     devolve o exercício ao estado original
  validar [n...]                confere o conteúdo do curso (para quem edita os exercícios)
  ajuda                         mostra este texto

As linguagens são java, c#, python, php e c++. Sem ela, vale a última que você usou. Sem o
número, vale o primeiro exercício pendente."""


def main(argumentos):
    """Devolve se deu certo: em rodar, se o exercício passou; em validar, se não há problemas."""
    comando, *resto = argumentos or [""]
    if comando in ("ajuda", "-h", "--help"):
        print(AJUDA)
        return True

    curso = Curso(Path(__file__).resolve().parent.parent, linguagens.instaladas())
    curso.preparar_exercicios()

    match comando:
        case "":
            # Com tudo feito, abre no último: é pelo menu que se revê um exercício ou se reseta tudo.
            inicial = curso.primeiro_pendente() or curso.exercicios[-1]
            with Terminal() as terminal:
                Interativo(curso, terminal).rodar(inicial)
        case "rodar" | "dica" | "teoria":
            exercicio, linguagem = escolher(curso, resto)
            if exercicio is None:
                tela.fim()
                return True
            if comando == "teoria":
                tela.cabecalho(curso, exercicio, linguagem)
                tela.teoria(exercicio, linguagem)
                return True
            resultado = avaliar(exercicio, linguagem)
            if comando == "rodar" and resultado.passou:
                curso.marcar_feito(exercicio, linguagem)
            tela.cabecalho(curso, exercicio, linguagem)
            if comando == "dica":
                tela.dicas(exercicio, linguagem, resultado, 1)
                return True
            tela.resultado(resultado, linguagem)
            if resultado.passou:
                tela.solucao(exercicio, linguagem)
                tela.conclusao(curso, exercicio)
            return resultado.passou
        case "lista":
            tela.lista(curso)
        case "recomecar":
            if not any(map(str.isdecimal, resto)):
                sys.exit("Diga qual exercício: ./ooplings recomecar 2 java")
            exercicio, linguagem = escolher(curso, resto)
            curso.recomecar(exercicio, linguagem)
            print(f"Pronto: {tela.caminho(exercicio.arquivo(linguagem))} voltou ao original.")
        case "validar":
            return validar(curso, [escolher(curso, [pedido])[0] for pedido in resto] or curso.exercicios)
        case _:
            sys.exit(f'Não conheço o comando "{comando}".\n\n{AJUDA}')
    return True


def escolher(curso, pedidos):
    """O exercício e a linguagem pedidos, em qualquer ordem."""
    exercicio, linguagem = curso.primeiro_pendente(), None
    for pedido in pedidos:
        if pedido.isdecimal():
            exercicio = curso.por_numero(int(pedido)) or sys.exit(f"Não existe o exercício {pedido}.")
        else:
            linguagem = linguagens.por_nome(pedido) or sys.exit(f'Não conheço a linguagem "{pedido}".')
    if exercicio is None:
        return None, None
    if linguagem is None:
        return exercicio, curso.linguagem_para(exercicio)
    if linguagem not in curso.instaladas:
        sys.exit(f"Para usar {linguagem.nome}, instale {linguagem.precisa}.")
    if linguagem not in exercicio.linguagens:
        sys.exit(f"O exercício {exercicio.numero} não existe em {linguagem.nome}.")
    return exercicio, linguagem


if __name__ == "__main__":
    # Um kill vira uma saída comum, que devolve o terminal como estava e apaga os temporários.
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
    signal.signal(signal.SIGHUP, lambda *_: sys.exit(129))
    try:
        sys.exit(not main(sys.argv[1:]))
    except KeyboardInterrupt:
        sys.exit(130)
    except Indisponivel as problema:
        sys.exit(f"Não consegui preparar o compilador:\n\n{problema}")
