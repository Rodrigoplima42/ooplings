// Exercício 37: Decorador (Decorator)
//
// Café com leite, com chocolate, com os dois: uma classe para cada mistura
// seria um exagero. O decorador embrulha uma bebida e também é uma bebida,
// então dá para embrulhar de novo.
//
// 1. ComLeite já está pronta e serve de modelo. ComChocolate esqueceu a bebida
//    que recebeu.
// 2. Faça os dois métodos dela partirem do que a bebida de dentro responde. O
//    chocolate acrescenta 3 ao preço.
//
// Saída esperada:
//   café: 5
//   café + leite: 7
//   café + leite + chocolate: 10

class Ex037 {
    void main() {
        mostrar(new Cafe());
        mostrar(new ComLeite(new Cafe()));
        mostrar(new ComChocolate(new ComLeite(new Cafe())));
    }

    void mostrar(Bebida bebida) {
        System.out.println(bebida.nome() + ": " + bebida.preco());
    }
}

interface Bebida {
    String nome();
    int preco();
}

class Cafe implements Bebida {
    @Override
    public String nome() {
        return "café";
    }

    @Override
    public int preco() {
        return 5;
    }
}

class ComLeite implements Bebida {
    private Bebida bebida;

    ComLeite(Bebida bebida) {
        this.bebida = bebida;
    }

    @Override
    public String nome() {
        return bebida.nome() + " + leite";
    }

    @Override
    public int preco() {
        return bebida.preco() + 2;
    }
}

class ComChocolate implements Bebida {
    private Bebida bebida;

    ComChocolate(Bebida bebida) {
        this.bebida = bebida;
    }

    @Override
    public String nome() {
        return bebida.nome() + " + chocolate";
    }

    @Override
    public int preco() {
        return bebida.preco() + 3;
    }
}
