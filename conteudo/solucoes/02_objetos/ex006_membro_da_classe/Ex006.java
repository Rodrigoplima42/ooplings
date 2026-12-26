// Exercício 6: Membro da classe
//
// Cada pedido tem o próprio número, mas a contagem de quantos já foram feitos
// é uma só. Ela não é de nenhum pedido: é da classe.
//
// 1. Todo pedido sai com o número 1, porque cada um tem a sua contagem. Faça a
//    contagem ser da classe.
// 2. Escreva quantos(), também da classe, que devolve a contagem, e mostre-a
//    no fim do programa.
//
// Saída esperada:
//   Pedido 1: pão
//   Pedido 2: leite
//   Pedido 3: café
//   Pedidos feitos: 3

class Ex006 {
    void main() {
        System.out.println(new Pedido("pão").descrever());
        System.out.println(new Pedido("leite").descrever());
        System.out.println(new Pedido("café").descrever());
        System.out.println("Pedidos feitos: " + Pedido.quantos());
    }
}

class Pedido {
    private static int criados = 0;
    private int numero;
    private String produto;

    Pedido(String produto) {
        criados++;
        numero = criados;
        this.produto = produto;
    }

    static int quantos() {
        return criados;
    }

    String descrever() {
        return "Pedido " + numero + ": " + produto;
    }
}
