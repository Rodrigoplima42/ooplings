# Exercício 5: Objeto sempre válido
#
# Um horário às 30h não existe. Se a classe nunca deixar um objeto assim
# nascer nem aparecer depois, ninguém mais precisa conferir.
#
# 1. O construtor deve recusar o que não estiver entre 0 e 23, lançando um
#    erro com a mensagem "não existe a hora " e o número. Use ValueError.
# 2. Ao adiantar, depois das 23h vem a 0h de novo.
#
# Saída esperada:
#   14h
#   recusado: não existe a hora 30
#   3h

class Horario:
    def __init__(self, hora):
        if hora < 0 or hora > 23:
            raise ValueError(f"não existe a hora {hora}")
        self.__hora = hora

    def adiantar(self, horas):
        self.__hora = (self.__hora + horas) % 24

    def descrever(self):
        return f"{self.__hora}h"


print(Horario(14).descrever())

try:
    print(Horario(30).descrever())
except ValueError as erro:
    print("recusado:", erro)

voo = Horario(22)
voo.adiantar(5)
print(voo.descrever())
