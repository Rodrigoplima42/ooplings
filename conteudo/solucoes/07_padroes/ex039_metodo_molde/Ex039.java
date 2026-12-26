// Exercício 39: Método-molde (Template Method)
//
// Café e chá são feitos quase do mesmo jeito, e cada classe escreveu a receita
// inteira. A do chá esqueceu de servir. A receita deveria estar em um lugar
// só, com um espaço para o que muda.
//
// 1. Escreva preparar() na mãe, com os três passos: ferver, o passo próprio da
//    bebida e servir. Com final, nenhuma filha muda a ordem.
// 2. O passo próprio é um método abstrato, meio(). As filhas escrevem só ele.
//
// Saída esperada:
//   café: ferver, coar, servir
//   chá: ferver, esperar, servir

class Ex039 {
    void main() {
        System.out.println("café: " + new Cafe().preparar());
        System.out.println("chá: " + new Cha().preparar());
    }
}

abstract class Bebida {
    final String preparar() {
        return "ferver, " + meio() + ", servir";
    }

    protected abstract String meio();
}

class Cafe extends Bebida {
    @Override
    protected String meio() {
        return "coar";
    }
}

class Cha extends Bebida {
    @Override
    protected String meio() {
        return "esperar";
    }
}
