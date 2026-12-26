// Exercício 20: Código pronto para várias classes
//
// Um filme e um restaurante não são parentes, mas mostram as estrelas do mesmo
// jeito. Copiar o método nos dois é pedir para um deles ficar errado, e ficou:
// ao restaurante falta uma estrela.
//
// 1. Escreva o corpo de estrelas() uma vez só, na interface, com default.
// 2. Apague as duas cópias.
//
// Saída esperada:
//   Filme: ★★★★☆
//   Restaurante: ★★☆☆☆

class Ex020 {
    void main() {
        System.out.println("Filme: " + new Filme().estrelas());
        System.out.println("Restaurante: " + new Restaurante().estrelas());
    }
}

interface Avaliavel {
    int nota();

    String estrelas();
}

class Filme implements Avaliavel {
    @Override
    public int nota() {
        return 4;
    }

    @Override
    public String estrelas() {
        return "★".repeat(nota()) + "☆".repeat(5 - nota());
    }
}

class Restaurante implements Avaliavel {
    @Override
    public int nota() {
        return 2;
    }

    @Override
    public String estrelas() {
        return "★".repeat(nota()) + "☆".repeat(4 - nota());
    }
}
