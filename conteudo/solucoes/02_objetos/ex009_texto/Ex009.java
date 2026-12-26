// Exercício 9: Objeto como texto
//
// Mostrar um objeto na tela não diz nada de útil, porque ninguém contou como
// ele é em texto. A própria classe pode dizer.
//
// 1. Escreva toString() em Musica. O método duracao() já está pronto.
//
// Saída esperada:
//   Aquarela (4:07)
//   Tocando agora: Garoa (2:35)

class Ex009 {
    void main() {
        Musica primeira = new Musica("Aquarela", 247);
        Musica segunda = new Musica("Garoa", 155);

        System.out.println(primeira);
        System.out.println("Tocando agora: " + segunda);
    }
}

class Musica {
    private String titulo;
    private int segundos;

    Musica(String titulo, int segundos) {
        this.titulo = titulo;
        this.segundos = segundos;
    }

    String duracao() {
        return "%d:%02d".formatted(segundos / 60, segundos % 60);
    }

    @Override
    public String toString() {
        return titulo + " (" + duracao() + ")";
    }
}
