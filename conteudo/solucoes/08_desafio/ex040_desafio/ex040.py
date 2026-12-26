# Exercício 40: Desafio: a biblioteca
#
# O programa já usa uma biblioteca que ainda não existe. Escreva as classes
# que faltam, com o que você viu até aqui.
#
# 1. Item é abstrata. Guarda, com dois sublinhados, o título e se está
#    emprestado, e tem prazo(), que cada filha responde: Livro, 14 dias, e
#    Filme, 3.
# 2. emprestar() de Item marca o item e devolve o prazo. Se já estiver
#    emprestado, lança RuntimeError: "já está emprestado".
# 3. Biblioteca guarda os itens. Seu emprestar(titulo) acha o item e o
#    empresta. Se não há, lança RuntimeError: "não existe aqui".
# 4. livres() diz quantos não estão emprestados.
#
# Saída esperada:
#   O Cortiço: 14 dias
#   Central do Brasil: 3 dias
#   O Cortiço: já está emprestado
#   Dom Casmurro: não existe aqui
#   Livres: 1

from abc import ABC, abstractmethod


class Item(ABC):
    def __init__(self, titulo):
        self.__titulo = titulo
        self.__emprestado = False

    @abstractmethod
    def prazo(self):
        pass

    def tem_titulo(self, procurado):
        return self.__titulo == procurado

    def livre(self):
        return not self.__emprestado

    def emprestar(self):
        if self.__emprestado:
            raise RuntimeError("já está emprestado")
        self.__emprestado = True
        return self.prazo()


class Livro(Item):
    def prazo(self):
        return 14


class Filme(Item):
    def prazo(self):
        return 3


class Biblioteca:
    def __init__(self):
        self.__itens = []

    def guardar(self, item):
        self.__itens.append(item)

    def emprestar(self, titulo):
        for item in self.__itens:
            if item.tem_titulo(titulo):
                return item.emprestar()
        raise RuntimeError("não existe aqui")

    def livres(self):
        return len([item for item in self.__itens if item.livre()])


def pedir(biblioteca, titulo):
    try:
        print(f"{titulo}:", biblioteca.emprestar(titulo), "dias")
    except RuntimeError as erro:
        print(f"{titulo}:", erro)


biblioteca = Biblioteca()
biblioteca.guardar(Livro("O Cortiço"))
biblioteca.guardar(Livro("Iracema"))
biblioteca.guardar(Filme("Central do Brasil"))

pedir(biblioteca, "O Cortiço")
pedir(biblioteca, "Central do Brasil")
pedir(biblioteca, "O Cortiço")
pedir(biblioteca, "Dom Casmurro")
print("Livres:", biblioteca.livres())
