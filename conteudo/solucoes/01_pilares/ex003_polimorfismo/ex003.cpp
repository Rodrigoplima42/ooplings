// Exercício 3: Polimorfismo
//
// O laço não sabe qual animal está na lista: só pede o som. Cada classe
// responde do seu jeito, e a que não tem um som próprio usa o da mãe.
//
// 1. O gato deveria miar, mas responde com o silêncio da mãe. Conserte sem
//    mexer no laço.
// 2. Escreva também o som do cão, que é "au au".
//
// Saída esperada:
//   Mia: miau
//   Rex: au au
//   Nemo: (silêncio)

#include <iostream>
#include <string>
#include <vector>

class Animal {
public:
    std::string nome;

    Animal(std::string nome) : nome(nome) {}

    virtual std::string som() {
        return "(silêncio)";
    }
};

class Gato : public Animal {
public:
    Gato(std::string nome) : Animal(nome) {}

    std::string som() override {
        return "miau";
    }
};

class Cao : public Animal {
public:
    Cao(std::string nome) : Animal(nome) {}

    std::string som() override {
        return "au au";
    }
};

class Peixe : public Animal {
public:
    Peixe(std::string nome) : Animal(nome) {}
};

int main() {
    Gato mia("Mia");
    Cao rex("Rex");
    Peixe nemo("Nemo");

    std::vector<Animal*> animais = {&mia, &rex, &nemo};
    for (Animal* animal : animais) {
        std::cout << animal->nome << ": " << animal->som() << "\n";
    }
}
