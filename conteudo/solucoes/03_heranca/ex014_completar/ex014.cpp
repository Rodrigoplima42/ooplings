// Exercício 14: Completar o método da mãe
//
// Trocar um método não obriga a começar do zero. A filha pode pedir o
// resultado da mãe e só acrescentar o que falta.
//
// 1. A mãe passou a usar orégano, mas a calabresa tem uma cópia antiga da
//    lista. Faça-a partir da lista da mãe.
// 2. Faça o mesmo na portuguesa, que leva a mais presunto e ovo.
//
// Saída esperada:
//   massa, molho, queijo, orégano
//   massa, molho, queijo, orégano, calabresa
//   massa, molho, queijo, orégano, presunto, ovo

#include <iostream>
#include <string>
#include <vector>

class Pizza {
public:
    virtual std::string ingredientes() {
        return "massa, molho, queijo, orégano";
    }
};

class Calabresa : public Pizza {
public:
    std::string ingredientes() override {
        return Pizza::ingredientes() + ", calabresa";
    }
};

class Portuguesa : public Pizza {
public:
    std::string ingredientes() override {
        return Pizza::ingredientes() + ", presunto, ovo";
    }
};

int main() {
    Pizza simples;
    Calabresa calabresa;
    Portuguesa portuguesa;

    std::vector<Pizza*> pedidos = {&simples, &calabresa, &portuguesa};
    for (Pizza* pizza : pedidos) {
        std::cout << pizza->ingredientes() << "\n";
    }
}
