# Exercício 31: L: a filha no lugar da mãe
#
# O L de SOLID diz que a filha precisa servir em todo lugar onde a mãe serve.
# Sacar de uma Conta sem saldo devolve falso, e quem paga conta com isso. A
# Poupanca, que cobra 1 de tarifa, lança um erro e derruba o programa.
#
# 1. Faça o sacar da Poupanca cumprir a mesma promessa da mãe: sem saldo para
#    o valor e a tarifa, devolve False.
#
# Saída esperada:
#   Conta, 50: pago
#   Conta, 80: sem saldo
#   Poupança, 30: pago
#   Poupança, 50: sem saldo

class Conta:
    def __init__(self, saldo):
        self._saldo = saldo

    def sacar(self, valor):
        if valor > self._saldo:
            return False
        self._saldo -= valor
        return True


class Poupanca(Conta):
    def sacar(self, valor):
        if valor + 1 > self._saldo:
            raise RuntimeError("saldo insuficiente")
        self._saldo -= valor + 1
        return True


def pagar(nome, conta, valor):
    print(f"{nome}:", "pago" if conta.sacar(valor) else "sem saldo")


pagar("Conta, 50", Conta(50), 50)
pagar("Conta, 80", Conta(50), 80)
pagar("Poupança, 30", Poupanca(50), 30)
pagar("Poupança, 50", Poupanca(50), 50)
