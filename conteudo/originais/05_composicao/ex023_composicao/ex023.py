# Exercício 23: Composição
#
# Um avião não é um motor: ele tem motores, e mais de um. Quando a frase certa
# é "tem", o caminho não é herdar, e sim guardar um objeto dentro do outro.
#
# 1. Faça Aviao deixar de herdar de Motor e guardar dois motores, o esquerdo e
#    o direito.
# 2. Ao ligar o avião, os dois motores ligam. A força dele é a soma das duas.
#
# Saída esperada:
#   Força parado: 0
#   Força ligado: 200

class Motor:
    def __init__(self):
        self.__ligado = False

    def ligar(self):
        self.__ligado = True

    def forca(self):
        return 100 if self.__ligado else 0


class Aviao(Motor):
    """Tem dois motores."""

    # TODO: dois motores, ligar() e forca()


aviao = Aviao()
print("Força parado:", aviao.forca())

aviao.ligar()
print("Força ligado:", aviao.forca())
