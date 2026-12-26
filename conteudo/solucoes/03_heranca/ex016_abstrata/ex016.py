# Exercício 16: Classe abstrata
#
# Toda forma tem uma área, mas não existe uma conta que sirva para todas. Uma
# classe abstrata diz "toda filha precisa ter isto" sem fingir que sabe a
# resposta.
#
# 1. O triângulo ficou com a área 0, que era só um valor de mentira, e ninguém
#    avisou. Faça Forma herdar de ABC e marque o area() dela com
#    @abstractmethod.
# 2. Agora o Python cobra a área do triângulo. Escreva: base vezes altura,
#    dividido por 2 com //.
#
# Saída esperada:
#   quadrado: área 16
#   triângulo: área 6

from abc import ABC, abstractmethod


class Forma(ABC):
    def __init__(self, nome):
        self.nome = nome

    @abstractmethod
    def area(self):
        """Cada forma sabe calcular a sua."""

    def descrever(self):
        return f"{self.nome}: área {self.area()}"


class Quadrado(Forma):
    def __init__(self, lado):
        super().__init__("quadrado")
        self.lado = lado

    def area(self):
        return self.lado * self.lado


class Triangulo(Forma):
    def __init__(self, base, altura):
        super().__init__("triângulo")
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura // 2


for forma in [Quadrado(4), Triangulo(3, 4)]:
    print(forma.descrever())
