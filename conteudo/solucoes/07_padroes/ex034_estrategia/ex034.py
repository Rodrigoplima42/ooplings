# Exercício 34: Estratégia (Strategy)
#
# O carrinho precisa trocar de desconto com o programa rodando. Em vez de um
# if para cada promoção, ele guarda um objeto que sabe fazer a conta, e troca
# de objeto quando muda a promoção.
#
# 1. Guarde em Carrinho o desconto em uso. Ele começa como Nenhum.
# 2. usar troca o desconto, e total devolve o preço depois de aplicá-lo.
#
# Saída esperada:
#   sem desconto: 100
#   metade: 50
#   menos quinze: 85

class Nenhum:
    def aplicar(self, preco):
        return preco


class Metade:
    def aplicar(self, preco):
        return preco // 2


class MenosQuinze:
    def aplicar(self, preco):
        return preco - 15


class Carrinho:
    def __init__(self, preco):
        self.__preco = preco
        self.__desconto = Nenhum()

    def usar(self, novo):
        self.__desconto = novo

    def total(self):
        return self.__desconto.aplicar(self.__preco)


carrinho = Carrinho(100)
print("sem desconto:", carrinho.total())

carrinho.usar(Metade())
print("metade:", carrinho.total())

carrinho.usar(MenosQuinze())
print("menos quinze:", carrinho.total())
