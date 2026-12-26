// Exercício 31: L: a filha no lugar da mãe
//
// O L de SOLID diz que a filha precisa servir em todo lugar onde a mãe serve.
// Sacar de uma Conta sem saldo devolve falso, e quem paga conta com isso. A
// Poupanca, que cobra 1 de tarifa, lança um erro e derruba o programa.
//
// 1. Faça o sacar da Poupanca cumprir a mesma promessa da mãe: sem saldo para
//    o valor e a tarifa, devolve false.
//
// Saída esperada:
//   Conta, 50: pago
//   Conta, 80: sem saldo
//   Poupança, 30: pago
//   Poupança, 50: sem saldo

class Ex031 {
    void main() {
        pagar("Conta, 50", new Conta(50), 50);
        pagar("Conta, 80", new Conta(50), 80);
        pagar("Poupança, 30", new Poupanca(50), 30);
        pagar("Poupança, 50", new Poupanca(50), 50);
    }

    void pagar(String nome, Conta conta, int valor) {
        System.out.println(nome + ": " + (conta.sacar(valor) ? "pago" : "sem saldo"));
    }
}

class Conta {
    protected int saldo;

    Conta(int saldo) {
        this.saldo = saldo;
    }

    boolean sacar(int valor) {
        if (valor > saldo) {
            return false;
        }
        saldo -= valor;
        return true;
    }
}

class Poupanca extends Conta {
    Poupanca(int saldo) {
        super(saldo);
    }

    @Override
    boolean sacar(int valor) {
        if (valor + 1 > saldo) {
            throw new IllegalStateException("saldo insuficiente");
        }
        saldo -= valor + 1;
        return true;
    }
}
