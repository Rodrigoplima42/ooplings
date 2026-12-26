# Exercício 22: Percorrer um objeto
#
# Uma playlist guarda músicas em uma lista private. Dá para percorrê-la com o
# laço de sempre, sem abrir a lista, se ela cumprir o combinado da linguagem.
#
# 1. Escreva __iter__, que devolve quem percorre a lista: iter(...) dela.
#
# Saída esperada:
#   Aquarela
#   Garoa
#   Trem das Onze

class Playlist:
    def __init__(self, musicas):
        self.__musicas = musicas

    # TODO: __iter__


playlist = Playlist(["Aquarela", "Garoa", "Trem das Onze"])
for musica in playlist:
    print(musica)
