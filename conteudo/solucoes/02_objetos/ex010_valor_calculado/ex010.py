# Exercício 10: Valor calculado
#
# A área depende da largura e da altura. Se ela for guardada, vai ficar velha
# assim que uma das duas mudar.
#
# 1. A sala foi alargada, mas a área continua a de antes. Faça area ser
#    calculada na hora, em vez de guardada. O programa continua lendo
#    sala.area, sem parênteses.
#
# Saída esperada:
#   Área: 12
#   Depois de alargar: 18

class Sala:
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura

    @property
    def area(self):
        return self.largura * self.altura

    def alargar(self, metros):
        self.largura += metros


sala = Sala(4, 3)
print("Área:", sala.area)

sala.alargar(2)
print("Depois de alargar:", sala.area)
