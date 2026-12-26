# Exercício 2: Encapsulamento
#
# O nome do saldo começa com dois sublinhados: é o jeito de o Python dizer que
# ele é só da conta. Quem está de fora pede por um método, e ela decide se
# aceita.
#
# 1. O programa tenta somar 50 direto no saldo. Troque por um depósito.
# 2. O saque aceita qualquer valor. Se for maior que o saldo, a conta deve
#    devolver False e não mexer em nada.
#
# Saída esperada:
#   Saldo: 150
#   Saque de 500: recusado
#   Saque de 30: feito
#   Saldo: 120

class Conta:
    def __init__(self, inicial):
        self.__saldo = inicial

    def ver_saldo(self):
        return self.__saldo

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor

    def sacar(self, valor):
        if valor > self.__saldo:
            return False
        self.__saldo -= valor
        return True


conta = Conta(100)
conta.depositar(50)
print("Saldo:", conta.ver_saldo())

print("Saque de 500:", "feito" if conta.sacar(500) else "recusado")
print("Saque de 30:", "feito" if conta.sacar(30) else "recusado")
print("Saldo:", conta.ver_saldo())
