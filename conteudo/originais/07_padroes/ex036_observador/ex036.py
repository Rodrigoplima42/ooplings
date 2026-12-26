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
    # TODO: a lista de inscritos, no __init__

    def inscrever(self, novo):
        pass  # TODO

    def publicar(self, video):
        pass  # TODO


canal = Canal()
canal.inscrever(Pessoa("Ana"))
canal.publicar("Bolo")

canal.inscrever(Pessoa("Davi"))
canal.publicar("Pão")
