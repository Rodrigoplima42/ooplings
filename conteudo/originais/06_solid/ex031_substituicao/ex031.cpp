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

#include <iostream>
#include <stdexcept>
#include <string>

class Conta {
public:
    Conta(int saldo) : saldo(saldo) {}
    virtual ~Conta() = default;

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

class Poupanca : public Conta {
public:
    using Conta::Conta;

    bool sacar(int valor) override {
        if (valor + 1 > saldo) {
            throw std::runtime_error("saldo insuficiente");
        }
        saldo -= valor + 1;
        return true;
    }
};

void pagar(std::string nome, Conta&& conta, int valor) {
    std::cout << nome << ": " << (conta.sacar(valor) ? "pago" : "sem saldo") << "\n";
}

int main() {
    pagar("Conta, 50", Conta(50), 50);
    pagar("Conta, 80", Conta(50), 80);
    pagar("Poupança, 30", Poupanca(50), 30);
    pagar("Poupança, 50", Poupanca(50), 50);
}
