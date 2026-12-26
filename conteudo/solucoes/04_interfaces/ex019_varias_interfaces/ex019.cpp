// Exercício 19: Várias interfaces
//
// Uma classe pode cumprir mais de um combinado. O pato nada como o peixe, mas
// também voa.
//
// 1. O pato só prometeu nadar. Faça-o prometer também voar.
// 2. Escreva o voar dele, que devolve "o pato voa".
//
// Saída esperada:
//   o peixe nada e chega à margem
//   o pato nada e chega à margem
//   o pato voa e passa pelo muro

#include <iostream>
#include <string>

class Nadador {
public:
    virtual std::string nadar() const = 0;
};

class Voador {
public:
    virtual std::string voar() const = 0;
};

class Peixe : public Nadador {
public:
    std::string nadar() const override {
        return "o peixe nada";
    }
};

class Pato : public Nadador, public Voador {
public:
    std::string nadar() const override {
        return "o pato nada";
    }

    std::string voar() const override {
        return "o pato voa";
    }
};

void atravessar_lago(const Nadador& nadador) {
    std::cout << nadador.nadar() << " e chega à margem\n";
}

void pular_muro(const Voador& voador) {
    std::cout << voador.voar() << " e passa pelo muro\n";
}

int main() {
    Pato pato;
    atravessar_lago(Peixe());
    atravessar_lago(pato);
    pular_muro(pato);
}
