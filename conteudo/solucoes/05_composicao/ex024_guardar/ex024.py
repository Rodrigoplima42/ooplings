# Exercício 24: Guardar em vez de herdar
#
# Esta lista deveria contar tudo o que entra nela, mas conta demais. O
# adicionarTodos da mãe chama o adicionar, que a filha trocou, e cada item é
# contado duas vezes. Quem herda depende até do que a mãe faz por dentro.
#
# 1. Faça ListaContada deixar de herdar de Lista e guardar uma dentro de si.
# 2. Os métodos dela repassam o pedido para essa lista. Escreva também
#    tamanho(), que antes vinha da mãe.
#
# Saída esperada:
#   Na lista: 4
#   Contados: 4

class Lista:
    def __init__(self):
        self.__itens = []

    def adicionar(self, item):
        self.__itens.append(item)

    def adicionar_todos(self, novos):
        for item in novos:
            self.adicionar(item)

    def tamanho(self):
        return len(self.__itens)


class ListaContada:
    def __init__(self):
        self.__lista = Lista()
        self.__contados = 0

    def adicionar(self, item):
        self.__contados += 1
        self.__lista.adicionar(item)

    def adicionar_todos(self, novos):
        self.__contados += len(novos)
        self.__lista.adicionar_todos(novos)

    def tamanho(self):
        return self.__lista.tamanho()

    def contados(self):
        return self.__contados


lista = ListaContada()
lista.adicionar("pão")
lista.adicionar_todos(["leite", "café", "ovos"])

print("Na lista:", lista.tamanho())
print("Contados:", lista.contados())
