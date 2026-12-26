# Exercício 13: Construtor da mãe
#
# Um livro é um produto com autor. O nome e o preço são private em Produto,
# então só o construtor dele consegue guardá-los.
#
# 1. O __init__ de Livro só cuida do autor, e toma o lugar do da mãe. Chame
#    também o dela, com super(), passando o nome e o preço.
#
# Saída esperada:
#   Caderno: 12 reais
#   Dom Casmurro: 30 reais, de Machado de Assis

class Produto:
    def __init__(self, nome, preco):
        self.__nome = nome
        self.__preco = preco

    def etiqueta(self):
        return f"{self.__nome}: {self.__preco} reais"


class Livro(Produto):
    def __init__(self, nome, preco, autor):
        super().__init__(nome, preco)
        self.autor = autor


caderno = Produto("Caderno", 12)
print(caderno.etiqueta())

livro = Livro("Dom Casmurro", 30, "Machado de Assis")
print(f"{livro.etiqueta()}, de {livro.autor}")
