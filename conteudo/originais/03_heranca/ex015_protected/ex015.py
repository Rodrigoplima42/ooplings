# Exercício 15: Entre private e public
#
# A conta especial pode ficar devendo até o limite. Para isso, ela precisa
# mexer no saldo, que hoje é só da mãe.
#
# 1. Com dois sublinhados, o nome é só da classe, e nem a filha o encontra.
#    Troque por um só, que avisa quem está de fora e deixa as filhas usarem.
#
# Saída esperada:
#   Comum, saque de 150: recusado
#   Especial, saque de 150: feito
#   Saldo da especial: -50

class Conta:
    def __init__(self, saldo):
        self.__saldo = saldo

    def ver_saldo(self):
        return self.__saldo

    def sacar(self, valor):
        if valor > self.__saldo:
            return False
        self.__saldo -= valor
        return True


class ContaEspecial(Conta):
    def __init__(self, saldo, limite):
        super().__init__(saldo)
        self.__limite = limite

    def sacar(self, valor):
        if valor > self.__saldo + self.__limite:
            return False
        self.__saldo -= valor
        return True


comum = Conta(100)
print("Comum, saque de 150:", "feito" if comum.sacar(150) else "recusado")

especial = ContaEspecial(100, 200)
print("Especial, saque de 150:", "feito" if especial.sacar(150) else "recusado")
print("Saldo da especial:", especial.ver_saldo())
