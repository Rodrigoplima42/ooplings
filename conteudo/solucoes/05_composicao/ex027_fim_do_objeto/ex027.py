# Exercício 27: O fim do objeto
#
# O que foi aberto precisa ser fechado, mesmo quando algo dá errado no meio.
# Aqui, o erro pula a linha que fecharia o arquivo.
#
# 1. Troque fechar por __exit__, que recebe self e *erro, e escreva __enter__,
#    que devolve self.
# 2. Em processar, crie o arquivo com with ... as arquivo. O Python o fecha na
#    saída, e a linha que o fechava pode sair.
#
# Saída esperada:
#   abriu
#   lendo
#   fechou
#   erro: o arquivo está vazio

class Arquivo:
    def __init__(self):
        print("abriu")

    def ler(self):
        print("lendo")
        raise RuntimeError("o arquivo está vazio")

    def __enter__(self):
        return self

    def __exit__(self, *erro):
        print("fechou")


def processar():
    with Arquivo() as arquivo:
        arquivo.ler()


try:
    processar()
except RuntimeError as erro:
    print("erro:", erro)
