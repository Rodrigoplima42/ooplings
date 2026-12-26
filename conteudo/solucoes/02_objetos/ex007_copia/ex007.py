# Exercício 7: Dois nomes, um objeto
#
# A receita da festa parte da do almoço, mas mudar uma não pode mexer na
# outra.
#
# 1. Em festa = almoco nada é copiado: são dois nomes para o mesmo objeto.
#    Escreva copiar(), que devolve uma receita nova com os mesmos dados, e
#    use-o.
#
# Saída esperada:
#   almoço: 4 porções
#   festa: 40 porções

class Receita:
    def __init__(self, nome, porcoes):
        self.nome = nome
        self.porcoes = porcoes

    def copiar(self):
        return Receita(self.nome, self.porcoes)

    def descrever(self):
        return f"{self.nome}: {self.porcoes} porções"


def dobrar(receita):
    receita.porcoes *= 2


almoco = Receita("almoço", 4)

festa = almoco.copiar()
festa.nome = "festa"
festa.porcoes = 20
dobrar(festa)

print(almoco.descrever())
print(festa.descrever())
