# Exercício 8: Igualdade
#
# Dois objetos com os mesmos dados são iguais? Quem decide é a classe.
# Enquanto ela não diz nada, cada objeto só é igual a ele mesmo.
#
# 1. Escreva __eq__: dois pontos são iguais quando x e y são iguais.
# 2. Escreva __hash__ com hash((self.x, self.y)). O set precisa dele para
#    perceber que dois pontos são o mesmo.
#
# Saída esperada:
#   a e b: mesmo lugar
#   a e c: lugares diferentes
#   Lugares na lista: 2

class Ponto:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, outro):
        if not isinstance(outro, Ponto):
            return NotImplemented
        return self.x == outro.x and self.y == outro.y

    def __hash__(self):
        return hash((self.x, self.y))


a = Ponto(2, 3)
b = Ponto(2, 3)
c = Ponto(5, 1)

print("a e b:", "mesmo lugar" if a == b else "lugares diferentes")
print("a e c:", "mesmo lugar" if a == c else "lugares diferentes")
print("Lugares na lista:", len({a, b, c}))
