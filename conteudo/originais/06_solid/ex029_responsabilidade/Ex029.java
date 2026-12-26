// Exercício 29: S: uma responsabilidade
//
// O S de SOLID diz que uma classe deve ter um só motivo para mudar. Pedido tem
// dois: a conta e o texto do recibo. No meio do texto, alguém refez a conta e
// esqueceu o desconto.
//
// 1. Escreva uma classe Recibo, que recebe um Pedido no construtor e tem um
//    método texto(). A conta ela não faz: pergunta ao pedido.
// 2. Apague recibo() de Pedido e use new Recibo(pedido).texto() no programa.
//
// Saída esperada:
//   Cobrar: 90
//   Recibo: 3 itens, 90 reais

import java.util.List;

class Ex029 {
    void main() {
        Pedido pedido = new Pedido(List.of(40, 35, 25));
        System.out.println("Cobrar: " + pedido.total());
        System.out.println(pedido.recibo());
    }
}

class Pedido {
    private List<Integer> precos;

    Pedido(List<Integer> precos) {
        this.precos = precos;
    }

    int quantidade() {
        return precos.size();
    }

    int total() {
        int soma = 0;
        for (int preco : precos) {
            soma += preco;
        }
        return soma >= 100 ? soma - 10 : soma;
    }

    String recibo() {
        int soma = 0;
        for (int preco : precos) {
            soma += preco;
        }
        return "Recibo: " + quantidade() + " itens, " + soma + " reais";
    }
}

// TODO: a classe Recibo
