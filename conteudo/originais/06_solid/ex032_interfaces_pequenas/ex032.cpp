// Exercício 32: I: interfaces pequenas
//
// O I de SOLID diz que ninguém deve ser obrigado a prometer o que não faz. A
// impressora simples só imprime, mas a interface Maquina exige que ela também
// digitalize.
//
// 1. Divida Maquina em duas classes abstratas: Impressora, com imprimir(), e
//    Digitalizadora, com digitalizar().
// 2. Simples herda só da primeira. Completa herda das duas.
//
// Saída esperada:
//   simples: imprimiu
//   completa: imprimiu
//   completa: digitalizou

#include <iostream>
#include <string>

class Maquina {
public:
    virtual ~Maquina() = default;
    virtual std::string imprimir() const = 0;
    virtual std::string digitalizar() const = 0;
};

class Simples : public Maquina {
public:
    std::string imprimir() const override {
        return "imprimiu";
    }
};

class Completa : public Maquina {
public:
    std::string imprimir() const override {
        return "imprimiu";
    }

    std::string digitalizar() const override {
        return "digitalizou";
    }
};

int main() {
    Simples simples;
    Completa completa;

    std::cout << "simples: " << simples.imprimir() << "\n";
    std::cout << "completa: " << completa.imprimir() << "\n";
    std::cout << "completa: " << completa.digitalizar() << "\n";
}
