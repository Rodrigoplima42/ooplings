# Exercício 19: Várias interfaces
#
# Uma classe pode cumprir mais de um combinado. O pato nada como o peixe, mas
# também voa.
#
# 1. O pato só prometeu nadar. Faça-o prometer também voar.
# 2. Escreva o voar dele, que devolve "o pato voa".
#
# Saída esperada:
#   o peixe nada e chega à margem
#   o pato nada e chega à margem
#   o pato voa e passa pelo muro

from abc import ABC, abstractmethod


class Nadador(ABC):
    @abstractmethod
    def nadar(self):
        """Diz quem nada."""


class Voador(ABC):
    @abstractmethod
    def voar(self):
        """Diz quem voa."""


class Peixe(Nadador):
    def nadar(self):
        return "o peixe nada"


class Pato(Nadador, Voador):
    def nadar(self):
        return "o pato nada"

    def voar(self):
        return "o pato voa"


def atravessar_lago(nadador):
    print(nadador.nadar(), "e chega à margem")


def pular_muro(voador):
    print(voador.voar(), "e passa pelo muro")


pato = Pato()
atravessar_lago(Peixe())
atravessar_lago(pato)
pular_muro(pato)
