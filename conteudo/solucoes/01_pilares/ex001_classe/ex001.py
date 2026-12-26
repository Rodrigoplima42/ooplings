# Exercício 1: Classe e objeto
#
# A classe é o molde, e cada objeto que sai dela guarda os próprios dados.
# Quem os guarda é o construtor, que roda quando o objeto é criado.
#
# 1. O construtor recebe o título e as páginas, mas não os guarda no objeto.
#    Conserte.
# 2. Crie um segundo livro, Vidas Secas, com 176 páginas, e mostre a
#    descrição dele.
#
# Saída esperada:
#   Dom Casmurro tem 256 páginas
#   Vidas Secas tem 176 páginas

class Livro:
    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.paginas = paginas

    def descrever(self):
        return f"{self.titulo} tem {self.paginas} páginas"


primeiro = Livro("Dom Casmurro", 256)
print(primeiro.descrever())

segundo = Livro("Vidas Secas", 176)
print(segundo.descrever())
