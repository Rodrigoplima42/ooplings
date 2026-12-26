// Exercício 8: Igualdade
//
// Dois objetos com os mesmos dados são iguais? Quem decide é a classe.
// Enquanto ela não diz nada, cada objeto só é igual a ele mesmo.
//
// 1. Escreva equals: dois pontos são iguais quando x e y são iguais.
// 2. Escreva hashCode com java.util.Objects.hash(x, y). O HashSet precisa dele
//    para perceber que dois pontos são o mesmo.
//
// Saída esperada:
//   a e b: mesmo lugar
//   a e c: lugares diferentes
//   Lugares na lista: 2

import java.util.HashSet;
import java.util.List;

class Ex008 {
    void main() {
        Ponto a = new Ponto(2, 3);
        Ponto b = new Ponto(2, 3);
        Ponto c = new Ponto(5, 1);

        System.out.println("a e b: " + (a.equals(b) ? "mesmo lugar" : "lugares diferentes"));
        System.out.println("a e c: " + (a.equals(c) ? "mesmo lugar" : "lugares diferentes"));
        System.out.println("Lugares na lista: " + new HashSet<>(List.of(a, b, c)).size());
    }
}

class Ponto {
    private int x;
    private int y;

    Ponto(int x, int y) {
        this.x = x;
        this.y = y;
    }

    @Override
    public boolean equals(Object outro) {
        return outro instanceof Ponto ponto && x == ponto.x && y == ponto.y;
    }

    @Override
    public int hashCode() {
        return java.util.Objects.hash(x, y);
    }
}
