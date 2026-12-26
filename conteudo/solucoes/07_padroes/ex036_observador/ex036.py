# Exercício 36: Observador (Observer)
#
# Quando sai um vídeo, o canal avisa quem se inscreveu. Ele não sabe quem são
# nem quantos: só guarda uma lista de quem quer ser avisado.
#
# 1. Guarde em Canal uma lista de inscritos.
# 2. inscrever acrescenta um à lista, e publicar chama avisar em cada um.
#
# Saída esperada:
#   Ana viu: Bolo
#   Ana viu: Pão
#   Davi viu: Pão

class Pessoa:
    def __init__(self, nome):
        self.__nome = nome

    def avisar(self, video):
        print(f"{self.__nome} viu: {video}")


class Canal:
    def __init__(self):
        self.__inscritos = []

    def inscrever(self, novo):
        self.__inscritos.append(novo)

    def publicar(self, video):
        for inscrito in self.__inscritos:
            inscrito.avisar(video)


canal = Canal()
canal.inscrever(Pessoa("Ana"))
canal.publicar("Bolo")

canal.inscrever(Pessoa("Davi"))
canal.publicar("Pão")
