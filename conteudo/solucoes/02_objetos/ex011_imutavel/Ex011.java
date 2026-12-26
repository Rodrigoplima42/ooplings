// Exercício 11: Objeto imutável
//
// Um objeto imutável nunca muda depois de criado. No lugar de alterar o valor,
// um método devolve outro objeto, e quem tinha o antigo não leva susto.
//
// 1. somar tenta mudar o próprio objeto, e o record não deixa. Devolva um
//    Dinheiro novo.
//
// Saída esperada:
//   Salário: 100
//   Com bônus: 150
//   Com desconto: 120

class Ex011 {
    void main() {
        Dinheiro salario = new Dinheiro(100);
        Dinheiro comBonus = salario.somar(50);
        System.out.println("Salário: " + salario.reais());
        System.out.println("Com bônus: " + comBonus.reais());
        System.out.println("Com desconto: " + comBonus.tirar(30).reais());
    }
}

record Dinheiro(int reais) {
    Dinheiro somar(int valor) {
        return new Dinheiro(reais + valor);
    }

    Dinheiro tirar(int valor) {
        return new Dinheiro(reais - valor);
    }
}
