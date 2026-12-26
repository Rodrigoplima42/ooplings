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


# TODO: Item, Livro, Filme e Biblioteca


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
