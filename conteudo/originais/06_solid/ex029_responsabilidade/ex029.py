# Exercício 29: S: uma responsabilidade
#
# O S de SOLID diz que uma classe deve ter um só motivo para mudar. Pedido tem
# dois: a conta e o texto do recibo. No meio do texto, alguém refez a conta e
# esqueceu o desconto.
#
# 1. Escreva uma classe Recibo, que recebe um Pedido no __init__ e tem um
#    método texto(). A conta ela não faz: pergunta ao pedido.
# 2. Apague recibo() de Pedido e use Recibo(pedido).texto() no programa.
#
# Saída esperada:
#   Cobrar: 90
#   Recibo: 3 itens, 90 reais

class Pedido:
    def __init__(self, precos):
        self.__precos = precos

    def quantidade(self):
        return len(self.__precos)

    def total(self):
        soma = sum(self.__precos)
        return soma - 10 if soma >= 100 else soma

    def recibo(self):
        soma = sum(self.__precos)
        return f"Recibo: {self.quantidade()} itens, {soma} reais"


# TODO: a classe Recibo


pedido = Pedido([40, 35, 25])
print("Cobrar:", pedido.total())
print(pedido.recibo())
