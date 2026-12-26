# Exercício 38: Estado (State)
#
# A mesma catraca responde diferente se está travada ou livre. Cada situação
# vira uma classe, e a catraca repassa o pedido para a situação em que está.
#
# 1. Faça moeda() e empurrar() da Catraca repassarem o pedido ao estado,
#    entregando a própria catraca: self.
# 2. Quem empurra uma catraca livre passa, e ela trava de novo. Falta isso em
#    Livre.
#
# Saída esperada:
#   empurrar: travada
#   moeda: liberou
#   moeda: já estava livre
#   empurrar: passou
#   empurrar: travada

class Travada:
    def moeda(self, catraca):
        catraca.mudar(Livre())
        return "liberou"

    def empurrar(self, catraca):
        return "travada"


class Livre:
    def moeda(self, catraca):
        return "já estava livre"

    def empurrar(self, catraca):
        catraca.mudar(Travada())
        return "passou"


class Catraca:
    def __init__(self):
        self.__estado = Travada()

    def mudar(self, novo):
        self.__estado = novo

    def moeda(self):
        return self.__estado.moeda(self)

    def empurrar(self):
        return self.__estado.empurrar(self)


catraca = Catraca()
print("empurrar:", catraca.empurrar())
print("moeda:", catraca.moeda())
print("moeda:", catraca.moeda())
print("empurrar:", catraca.empurrar())
print("empurrar:", catraca.empurrar())
