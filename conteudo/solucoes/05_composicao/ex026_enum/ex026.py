# Exercício 26: Enum com comportamento
#
# Um copo só pode ser pequeno, médio ou grande. Um enum é um tipo com uma
# lista fechada de valores, e o que cada valor sabe fica junto dele.
#
# 1. O preço esqueceu um dos tamanhos, e o método devolveu None. O grande
#    custa 9.
# 2. Escreva no enum tem_brinde(), que só é verdade para o grande.
#
# Saída esperada:
#   pequeno: 5
#   médio: 7
#   grande: 9
#   brinde no pequeno: não
#   brinde no grande: sim

from enum import Enum


class Tamanho(Enum):
    PEQUENO = "pequeno"
    MEDIO = "médio"
    GRANDE = "grande"

    def preco(self):
        match self:
            case Tamanho.PEQUENO:
                return 5
            case Tamanho.MEDIO:
                return 7
            case Tamanho.GRANDE:
                return 9

    def tem_brinde(self):
        return self is Tamanho.GRANDE


print("pequeno:", Tamanho.PEQUENO.preco())
print("médio:", Tamanho.MEDIO.preco())
print("grande:", Tamanho.GRANDE.preco())

print("brinde no pequeno:", "sim" if Tamanho.PEQUENO.tem_brinde() else "não")
print("brinde no grande:", "sim" if Tamanho.GRANDE.tem_brinde() else "não")
