# Exercício 3: Polimorfismo
#
# O laço não sabe qual animal está na lista: só pede o som. Cada classe
# responde do seu jeito, e a que não tem um som próprio usa o da mãe.
#
# 1. O gato deveria miar, mas responde com o silêncio da mãe. Conserte sem
#    mexer no laço.
# 2. Escreva também o som do cão, que é "au au".
#
# Saída esperada:
#   Mia: miau
#   Rex: au au
#   Nemo: (silêncio)

class Animal:
    def __init__(self, nome):
        self.nome = nome

    def som(self):
        return "(silêncio)"


class Gato(Animal):
    """Herda o nome e o __init__ de Animal."""

    def som(self):
        return "miau"


class Cao(Animal):
    """Herda o nome e o __init__ de Animal."""

    def som(self):
        return "au au"


class Peixe(Animal):
    """Herda tudo de Animal."""


animais = [Gato("Mia"), Cao("Rex"), Peixe("Nemo")]
for animal in animais:
    print(f"{animal.nome}: {animal.som()}")
