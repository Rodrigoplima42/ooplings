# Exercício 12: Herança
#
# Um mago é um personagem, com algo a mais. Ao herdar, a filha recebe tudo o
# que a mãe tem e só escreve a diferença.
#
# 1. O mago não sabe perder vida nem dizer como está, embora Personagem saiba.
#    Faça Mago herdar de Personagem.
# 2. Escreva no mago o que é só dele: curar, que soma 3 à vida.
#
# Saída esperada:
#   Vida: 6
#   Vida: 9

class Personagem:
    def __init__(self):
        self.vida = 10

    def receber(self, dano):
        self.vida -= dano

    def estado(self):
        return f"Vida: {self.vida}"


class Mago(Personagem):
    """Um personagem que sabe se curar."""

    def curar(self):
        self.vida += 3


mago = Mago()
mago.receber(4)
print(mago.estado())

mago.curar()
print(mago.estado())
