// Exercício 15: Entre private e public
//
// A conta especial pode ficar devendo até o limite. Para isso, ela precisa
// mexer no saldo, que hoje é só da mãe.
//
// 1. Abra o saldo para as filhas de Conta, mas sem usar public.
//
// Saída esperada:
//   Comum, saque de 150: recusado
//   Especial, saque de 150: feito
//   Saldo da especial: -50

class Ex015 {
    void main() {
        Conta comum = new Conta(100);
        System.out.println("Comum, saque de 150: " + (comum.sacar(150) ? "feito" : "recusado"));

        ContaEspecial especial = new ContaEspecial(100, 200);
        System.out.println("Especial, saque de 150: " + (especial.sacar(150) ? "feito" : "recusado"));
        System.out.println("Saldo da especial: " + especial.getSaldo());
    }
}

class Conta {
    protected int saldo;

    Conta(int saldo) {
        this.saldo = saldo;
    }

    int getSaldo() {
        return saldo;
    }

    boolean sacar(int valor) {
        if (valor > saldo) {
            return false;
        }
        saldo -= valor;
        return true;
    }
}

class ContaEspecial extends Conta {
    private int limite;

    ContaEspecial(int saldo, int limite) {
        super(saldo);
        this.limite = limite;
    }

    @Override
    boolean sacar(int valor) {
        if (valor > saldo + limite) {
            return false;
        }
        saldo -= valor;
        return true;
    }
}
