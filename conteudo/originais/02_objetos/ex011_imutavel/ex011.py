# Exercício 11: Objeto imutável
#
# Um objeto imutável nunca muda depois de criado. No lugar de alterar o valor,
# um método devolve outro objeto, e quem tinha o antigo não leva susto.
#
# 1. somar tenta mudar o próprio objeto, e o frozen=True não deixa. Devolva um
#    Dinheiro novo.
#
# Saída esperada:
#   Salário: 100
#   Com bônus: 150
#   Com desconto: 120

from dataclasses import dataclass


@dataclass(frozen=True)
class Dinheiro:
    reais: int

    def somar(self, valor):
        self.reais += valor
        return self

    # TODO: tirar


salario = Dinheiro(100)
com_bonus = salario.somar(50)
print("Salário:", salario.reais)
print("Com bônus:", com_bonus.reais)
# TODO: mostre "Com desconto", com 30 a menos que o bônus
