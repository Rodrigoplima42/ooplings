# Exercício 39: Método-molde (Template Method)
#
# Café e chá são feitos quase do mesmo jeito, e cada classe escreveu a receita
# inteira. A do chá esqueceu de servir. A receita deveria estar em um lugar
# só, com um espaço para o que muda.
#
# 1. Escreva preparar() na mãe, com os três passos: ferver, o passo próprio da
#    bebida e servir.
# 2. O passo próprio é um método abstrato, meio(). As filhas escrevem só ele.
#
# Saída esperada:
#   café: ferver, coar, servir
#   chá: ferver, esperar, servir

from abc import ABC, abstractmethod


class Bebida(ABC):
    """Toda bebida é feita em três passos."""

    # TODO: preparar() e meio()


class Cafe(Bebida):
    def preparar(self):
        return "ferver, coar, servir"


class Cha(Bebida):
    def preparar(self):
        return "ferver, esperar"


print("café:", Cafe().preparar())
print("chá:", Cha().preparar())
