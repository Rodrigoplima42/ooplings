# Exercício 35: Fábrica (Factory)
#
# O programa recebe o nome de um arquivo e precisa do objeto que sabe abri-lo.
# Uma fábrica é o lugar que decide qual classe criar. O resto do programa só
# vê o resultado.
#
# 1. Complete leitor_para: nome que termina em .png dá uma Imagem, e em .mp3,
#    um Som.
# 2. Para qualquer outro, lance ValueError com o texto "não sei abrir".
#
# Saída esperada:
#   praia.png: mostra a imagem
#   chuva.mp3: toca o som
#   lista.xyz: não sei abrir

class Imagem:
    def abrir(self):
        return "mostra a imagem"


class Som:
    def abrir(self):
        return "toca o som"


def leitor_para(nome):
    if nome.endswith(".png"):
        return Imagem()
    if nome.endswith(".mp3"):
        return Som()
    raise ValueError("não sei abrir")


for nome in ["praia.png", "chuva.mp3", "lista.xyz"]:
    try:
        print(f"{nome}:", leitor_para(nome).abrir())
    except ValueError as erro:
        print(f"{nome}:", erro)
