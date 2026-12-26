# Exercício 21: Ordenar objetos
#
# Para ordenar números, basta saber qual é o menor. Para ordenar corredores, a
# classe precisa dizer o que vem antes: aqui, o menor tempo.
#
# 1. Escreva __lt__, o método por trás do <: ele diz se o tempo deste é menor
#    que o do outro.
#
# Saída esperada:
#   Bia: 52s
#   Davi: 58s
#   Ana: 61s

class Corredor:
    def __init__(self, nome, tempo):
        self.nome = nome
        self.tempo = tempo

    def __lt__(self, outro):
        return self.tempo < outro.tempo

    def descrever(self):
        return f"{self.nome}: {self.tempo}s"


chegada = [Corredor("Ana", 61), Corredor("Bia", 52), Corredor("Davi", 58)]
for corredor in sorted(chegada):
    print(corredor.descrever())
