# Exercício 18: Interface
#
# Um e-mail e um SMS não têm nada em comum, a não ser saber enviar um aviso.
# Uma interface é esse combinado: diz o que a classe sabe fazer, e não como.
#
# 1. O combinado, em Avisador, pede um método enviar. O Sms tem um mandar, e
#    ninguém avisou. Faça-o herdar de Avisador, para o Python cobrar.
# 2. Acerte o nome do método no Sms.
#
# Saída esperada:
#   e-mail para ana@exemplo.com: reunião às 9h
#   SMS para 5555-0101: reunião às 9h

from abc import ABC, abstractmethod


class Avisador(ABC):
    @abstractmethod
    def enviar(self, texto):
        """Devolve o que foi enviado."""


class Email(Avisador):
    def __init__(self, endereco):
        self.endereco = endereco

    def enviar(self, texto):
        return f"e-mail para {self.endereco}: {texto}"


class Sms(Avisador):
    def __init__(self, numero):
        self.numero = numero

    def enviar(self, texto):
        return f"SMS para {self.numero}: {texto}"


def avisar(avisador):
    print(avisador.enviar("reunião às 9h"))


avisar(Email("ana@exemplo.com"))
avisar(Sms("5555-0101"))
