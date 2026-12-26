# Exercício 9: Objeto como texto
#
# Mostrar um objeto na tela não diz nada de útil, porque ninguém contou como
# ele é em texto. A própria classe pode dizer.
#
# 1. Escreva __str__ em Musica. O método duracao() já está pronto.
#
# Saída esperada:
#   Aquarela (4:07)
#   Tocando agora: Garoa (2:35)

class Musica:
    def __init__(self, titulo, segundos):
        self.titulo = titulo
        self.segundos = segundos

    def duracao(self):
        return f"{self.segundos // 60}:{self.segundos % 60:02}"

    def __str__(self):
        return f"{self.titulo} ({self.duracao()})"


primeira = Musica("Aquarela", 247)
segunda = Musica("Garoa", 155)

print(primeira)
print(f"Tocando agora: {segunda}")
