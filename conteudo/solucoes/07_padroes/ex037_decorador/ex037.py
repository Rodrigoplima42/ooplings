# Exercício 37: Decorador (Decorator)
#
# Café com leite, com chocolate, com os dois: uma classe para cada mistura
# seria um exagero. O decorador embrulha uma bebida e também é uma bebida,
# então dá para embrulhar de novo.
#
# 1. ComLeite já está pronta e serve de modelo. ComChocolate esqueceu a bebida
#    que recebeu.
# 2. Faça os dois métodos dela partirem do que a bebida de dentro responde. O
#    chocolate acrescenta 3 ao preço.
#
# Saída esperada:
#   café: 5
#   café + leite: 7
#   café + leite + chocolate: 10

class Cafe:
    def nome(self):
        return "café"

    def preco(self):
        return 5


class ComLeite:
    def __init__(self, bebida):
        self.__bebida = bebida

    def nome(self):
        return self.__bebida.nome() + " + leite"

    def preco(self):
        return self.__bebida.preco() + 2


class ComChocolate:
    def __init__(self, bebida):
        self.__bebida = bebida

    def nome(self):
        return self.__bebida.nome() + " + chocolate"

    def preco(self):
        return self.__bebida.preco() + 3


def mostrar(bebida):
    print(f"{bebida.nome()}: {bebida.preco()}")


mostrar(Cafe())
mostrar(ComLeite(Cafe()))
mostrar(ComChocolate(ComLeite(Cafe())))
