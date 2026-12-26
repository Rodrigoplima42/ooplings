# Exercício 32: I: interfaces pequenas
#
# O I de SOLID diz que ninguém deve ser obrigado a prometer o que não faz. A
# impressora simples só imprime, mas a interface Maquina exige que ela também
# digitalize.
#
# 1. Divida Maquina em duas classes abstratas: Impressora, com imprimir(), e
#    Digitalizadora, com digitalizar().
# 2. Simples herda só da primeira. Completa herda das duas.
#
# Saída esperada:
#   simples: imprimiu
#   completa: imprimiu
#   completa: digitalizou

from abc import ABC, abstractmethod


class Impressora(ABC):
    @abstractmethod
    def imprimir(self):
        pass


class Digitalizadora(ABC):
    @abstractmethod
    def digitalizar(self):
        pass


class Simples(Impressora):
    def imprimir(self):
        return "imprimiu"


class Completa(Impressora, Digitalizadora):
    def imprimir(self):
        return "imprimiu"

    def digitalizar(self):
        return "digitalizou"


simples = Simples()
completa = Completa()

print("simples:", simples.imprimir())
print("completa:", completa.imprimir())
print("completa:", completa.digitalizar())
