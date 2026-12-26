# Exercício 33: D: receber em vez de criar
#
# O D de SOLID diz que uma classe deve depender de uma promessa, e não de uma
# classe pronta. O Cadastro cria um Email por conta própria, e não há como
# fazê-lo avisar por SMS.
#
# 1. O Cadastro recebe um canal no __init__, em vez de criar um Email. Serve
#    qualquer objeto que tenha enviar(nome).
#
# Saída esperada:
#   e-mail para Ana
#   SMS para Davi

class Email:
    def enviar(self, nome):
        print("e-mail para", nome)


class Sms:
    def enviar(self, nome):
        print("SMS para", nome)


class Cadastro:
    def __init__(self, canal):
        self.__canal = canal

    def inscrever(self, nome):
        self.__canal.enviar(nome)


Cadastro(Email()).inscrever("Ana")
Cadastro(Sms()).inscrever("Davi")
