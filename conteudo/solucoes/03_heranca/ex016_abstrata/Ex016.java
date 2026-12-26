// Exercício 16: Classe abstrata
//
// Toda forma tem uma área, mas não existe uma conta que sirva para todas. Uma
// classe abstrata diz "toda filha precisa ter isto" sem fingir que sabe a
// resposta.
//
// 1. O triângulo ficou com a área 0, que era só um valor de mentira, e ninguém
//    avisou. Faça a classe Forma e o método area() dela serem abstract.
// 2. Agora o Java cobra a área do triângulo. Escreva: base vezes altura,
//    dividido por 2.
//
// Saída esperada:
//   quadrado: área 16
//   triângulo: área 6

class Ex016 {
    void main() {
        Forma[] formas = {new Quadrado(4), new Triangulo(3, 4)};
        for (Forma forma : formas) {
            System.out.println(forma.descrever());
        }
    }
}

abstract class Forma {
    private String nome;

    Forma(String nome) {
        this.nome = nome;
    }

    abstract int area();

    String descrever() {
        return nome + ": área " + area();
    }
}

class Quadrado extends Forma {
    private int lado;

    Quadrado(int lado) {
        super("quadrado");
        this.lado = lado;
    }

    @Override
    int area() {
        return lado * lado;
    }
}

class Triangulo extends Forma {
    private int base;
    private int altura;

    Triangulo(int base, int altura) {
        super("triângulo");
        this.base = base;
        this.altura = altura;
    }

    @Override
    int area() {
        return base * altura / 2;
    }
}
