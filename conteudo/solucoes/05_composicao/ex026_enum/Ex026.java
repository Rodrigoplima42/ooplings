// Exercício 26: Enum com comportamento
//
// Um copo só pode ser pequeno, médio ou grande. Um enum é um tipo com uma
// lista fechada de valores, e o que cada valor sabe fica junto dele.
//
// 1. O preço esqueceu um dos tamanhos, e o Java percebeu. O grande custa 9.
// 2. Escreva no enum temBrinde(), que só é verdade para o grande.
//
// Saída esperada:
//   pequeno: 5
//   médio: 7
//   grande: 9
//   brinde no pequeno: não
//   brinde no grande: sim

class Ex026 {
    void main() {
        System.out.println("pequeno: " + Tamanho.PEQUENO.preco());
        System.out.println("médio: " + Tamanho.MEDIO.preco());
        System.out.println("grande: " + Tamanho.GRANDE.preco());

        System.out.println("brinde no pequeno: " + (Tamanho.PEQUENO.temBrinde() ? "sim" : "não"));
        System.out.println("brinde no grande: " + (Tamanho.GRANDE.temBrinde() ? "sim" : "não"));
    }
}

enum Tamanho {
    PEQUENO, MEDIO, GRANDE;

    int preco() {
        return switch (this) {
            case PEQUENO -> 5;
            case MEDIO -> 7;
            case GRANDE -> 9;
        };
    }

    boolean temBrinde() {
        return this == GRANDE;
    }
}
