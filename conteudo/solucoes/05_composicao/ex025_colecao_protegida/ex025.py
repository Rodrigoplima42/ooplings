# Exercício 25: Coleção protegida
#
# A lista de alunos é private, mas quem está de fora consegue mudá-la mesmo
# assim. O private protege a variável, e não a lista para onde ela aponta.
#
# 1. ver_alunos() entrega a própria lista. Devolva uma cópia:
#    list(self.__alunos).
# 2. O __init__ guarda a lista que recebeu, e quem a criou ainda pode mexer
#    nela. Guarde uma cópia também ali.
#
# Saída esperada:
#   No começo: 2
#   Depois que mexeram de fora: 2

class Turma:
    def __init__(self, alunos):
        self.__alunos = list(alunos)

    def ver_alunos(self):
        return list(self.__alunos)


inscritos = ["Ana", "Bia"]
turma = Turma(inscritos)
print("No começo:", len(turma.ver_alunos()))

inscritos.append("um nome a mais")
turma.ver_alunos().append("outro nome a mais")
print("Depois que mexeram de fora:", len(turma.ver_alunos()))
