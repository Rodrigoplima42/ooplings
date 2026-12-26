// Exercício 34: Estratégia (Strategy)
//
// O carrinho precisa trocar de desconto com o programa rodando. Em vez de um
// if para cada promoção, ele guarda um objeto que sabe fazer a conta, e troca
// de objeto quando muda a promoção.
//
// 1. Guarde em Carrinho o desconto em uso, do tipo Desconto. Ele começa como
//    Nenhum.
// 2. usar troca o desconto, e total devolve o preço depois de aplicá-lo.
//
// Saída esperada:
//   sem desconto: 100
//   metade: 50
//   menos quinze: 85

class Ex034 {
    void main() {
        Carrinho carrinho = new Carrinho(100);
        System.out.println("sem desconto: " + carrinho.total());

        carrinho.usar(new Metade());
        System.out.println("metade: " + carrinho.total());

        carrinho.usar(new MenosQuinze());
        System.out.println("menos quinze: " + carrinho.total());
    }
}

interface Desconto {
    int aplicar(int preco);
}

class Nenhum implements Desconto {
    @Override
    public int aplicar(int preco) {
        return preco;
    }
}

class Metade implements Desconto {
    @Override
    public int aplicar(int preco) {
        return preco / 2;
    }
}

class MenosQuinze implements Desconto {
    @Override
    public int aplicar(int preco) {
        return preco - 15;
    }
}

class Carrinho {
    private int preco;
    private Desconto desconto = new Nenhum();

    Carrinho(int preco) {
        this.preco = preco;
    }

    void usar(Desconto novo) {
        desconto = novo;
    }

    int total() {
        return desconto.aplicar(preco);
    }
}
