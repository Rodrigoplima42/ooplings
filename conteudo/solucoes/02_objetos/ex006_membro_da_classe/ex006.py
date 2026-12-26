# Exercício 6: Membro da classe
#
# Cada pedido tem o próprio número, mas a contagem de quantos já foram feitos
# é uma só. Ela não é de nenhum pedido: é da classe.
#
# 1. Todo pedido sai com o número 1, porque cada um tem a sua contagem. Faça a
#    contagem ser da classe. A linha criados = 0 já é da classe. O engano está
#    no __init__.
# 2. Escreva quantos(), também da classe, que devolve a contagem, e mostre-a
#    no fim do programa.
#
# Saída esperada:
#   Pedido 1: pão
#   Pedido 2: leite
#   Pedido 3: café
#   Pedidos feitos: 3

class Pedido:
    criados = 0

    def __init__(self, produto):
        Pedido.criados += 1
        self.numero = Pedido.criados
        self.produto = produto

    @classmethod
    def quantos(cls):
        return cls.criados

    def descrever(self):
        return f"Pedido {self.numero}: {self.produto}"


print(Pedido("pão").descrever())
print(Pedido("leite").descrever())
print(Pedido("café").descrever())
print("Pedidos feitos:", Pedido.quantos())
