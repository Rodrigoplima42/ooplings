"""O que aconteceu ao avaliar um exercício, igual para todas as linguagens."""

from dataclasses import dataclass
from enum import Enum, auto


class Situacao(Enum):
    PASSOU = auto()
    NAO_ENTENDEU = auto()  # o compilador ou o interpretador recusou o código, que nem começou a rodar
    CAIU = auto()  # um erro derrubou o programa
    FALHOU = auto()  # o programa terminou sozinho, mas avisando que algo deu errado
    SAIDA_DIFERENTE = auto()
    FORA_DA_REGRA = auto()  # a saída está certa, mas o código não usa o que o exercício ensina
    NAO_TERMINA = auto()  # estourou o tempo ou imprimiu sem parar


@dataclass
class Erro:
    """Um problema em um ponto do exercício. A linha é 0 quando não é de nenhuma específica."""

    codigo: str  # o que identifica o tipo do erro, como CS0122 ou TypeError
    mensagem: str
    linha: int = 0
    coluna: int = 0
    trecho: str = ""
    linha_de_cima: tuple | None = None  # número e texto, quando é nela que costuma faltar algo


@dataclass
class Resultado:
    situacao: Situacao
    saida: str = ""
    erro: Erro | None = None
    esperada: str = ""
    regra: str = ""
    outros_erros: int = 0

    @property
    def passou(self):
        return self.situacao is Situacao.PASSOU
