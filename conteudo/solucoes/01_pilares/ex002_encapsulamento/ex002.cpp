// Exercício 2: Encapsulamento
//
// O saldo é private: só o código da própria conta mexe nele. Quem está de
// fora pede por um método, e a conta decide se aceita.
//
// 1. O programa tenta somar 50 direto no saldo. Troque por um depósito.
// 2. O saque aceita qualquer valor. Se for maior que o saldo, a conta deve
//    devolver false e não mexer em nada.
//
// Saída esperada:
//   Saldo: 150
//   Saque de 500: recusado
//   Saque de 30: feito
//   Saldo: 120

#include <iostream>

class Conta {
public:
    Conta(int inicial) {
        saldo = inicial;
    }

    int ver_saldo() {
        return saldo;
    }

    void depositar(int valor) {
        if (valor > 0) {
            saldo += valor;
        }
    }

    bool sacar(int valor) {
        if (valor > saldo) {
            return false;
        }
        saldo -= valor;
        return true;
    }

private:
    int saldo;
};

int main() {
    Conta conta(100);
    conta.depositar(50);
    std::cout << "Saldo: " << conta.ver_saldo() << "\n";

    std::cout << "Saque de 500: " << (conta.sacar(500) ? "feito" : "recusado") << "\n";
    std::cout << "Saque de 30: " << (conta.sacar(30) ? "feito" : "recusado") << "\n";
    std::cout << "Saldo: " << conta.ver_saldo() << "\n";
}
