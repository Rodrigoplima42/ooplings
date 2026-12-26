# Exercício 4: Valores padrão
#
# Nem todo mundo quer escolher tudo. Um objeto pode nascer com valores padrão
# no lugar do que não foi informado.
#
# 1. Sem o açúcar, o café deve vir com 0.
# 2. Sem nada, deve ser um café médio com 0 de açúcar. Não é preciso outro
#    __init__.
#
# Saída esperada:
#   café grande com 2 de açúcar
#   café pequeno com 0 de açúcar
#   café médio com 0 de açúcar

class Cafe:
    def __init__(self, tamanho="médio", acucar=0):
        self.tamanho = tamanho
        self.acucar = acucar

    def descrever(self):
        return f"café {self.tamanho} com {self.acucar} de açúcar"


print(Cafe("grande", 2).descrever())
print(Cafe("pequeno").descrever())
print(Cafe().descrever())
