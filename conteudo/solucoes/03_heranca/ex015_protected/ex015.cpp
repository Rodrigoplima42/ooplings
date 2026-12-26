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

#include <iostream>

class Conta {
public:
    Conta(int saldo) {
        this->saldo = saldo;
    }

    int ver_saldo() {
        return saldo;
    }

    virtual bool sacar(int valor) {
        if (valor > saldo) {
            return false;
        }
        saldo -= valor;
        return true;
    }

protected:
    int saldo;
};

class ContaEspecial : public Conta {
public:
    ContaEspecial(int saldo, int limite) : Conta(saldo) {
        this->limite = limite;
    }

    bool sacar(int valor) override {
        if (valor > saldo + limite) {
            return false;
        }
        saldo -= valor;
        return true;
    }

private:
    int limite;
};

int main() {
    Conta comum(100);
    std::cout << "Comum, saque de 150: " << (comum.sacar(150) ? "feito" : "recusado") << "\n";

    ContaEspecial especial(100, 200);
    std::cout << "Especial, saque de 150: " << (especial.sacar(150) ? "feito" : "recusado") << "\n";
    std::cout << "Saldo da especial: " << especial.ver_saldo() << "\n";
}
