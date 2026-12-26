// Exercício 20: Código pronto para várias classes
//
// Um filme e um restaurante não são parentes, mas mostram as estrelas do mesmo
// jeito. Copiar o método nos dois é pedir para um deles ficar errado, e ficou:
// ao restaurante falta uma estrela.
//
// 1. Escreva o corpo de estrelas() uma vez só, em Avaliavel, no lugar do = 0.
// 2. Apague as duas cópias.
//
// Saída esperada:
//   Filme: ★★★★☆
//   Restaurante: ★★☆☆☆

#include <iostream>
#include <string>

class Avaliavel {
public:
    virtual int nota() const = 0;

    std::string estrelas() const {
        std::string texto;
        for (int i = 1; i <= 5; i++) {
            texto += i <= nota() ? "★" : "☆";
        }
        return texto;
    }
};

class Filme : public Avaliavel {
public:
    int nota() const override {
        return 4;
    }
};

class Restaurante : public Avaliavel {
public:
    int nota() const override {
        return 2;
    }
};

int main() {
    std::cout << "Filme: " << Filme().estrelas() << "\n";
    std::cout << "Restaurante: " << Restaurante().estrelas() << "\n";
}
