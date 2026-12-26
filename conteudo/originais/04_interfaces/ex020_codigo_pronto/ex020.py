# Exercício 20: Código pronto para várias classes
#
# Um filme e um restaurante não são parentes, mas mostram as estrelas do mesmo
# jeito. Copiar o método nos dois é pedir para um deles ficar errado, e ficou:
# ao restaurante falta uma estrela.
#
# 1. Escreva uma classe Estrelas, só com o método estrelas(), que usa
#    self.nota().
# 2. Faça Filme e Restaurante herdarem dela e apague as duas cópias.
#
# Saída esperada:
#   Filme: ★★★★☆
#   Restaurante: ★★☆☆☆

# TODO: a classe Estrelas


class Filme:
    def nota(self):
        return 4

    def estrelas(self):
        return "★" * self.nota() + "☆" * (5 - self.nota())


class Restaurante:
    def nota(self):
        return 2

    def estrelas(self):
        return "★" * self.nota() + "☆" * (4 - self.nota())


print("Filme:", Filme().estrelas())
print("Restaurante:", Restaurante().estrelas())
