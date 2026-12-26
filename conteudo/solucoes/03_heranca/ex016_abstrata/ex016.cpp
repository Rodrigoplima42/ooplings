// Exercício 16: Classe abstrata
//
// Toda forma tem uma área, mas não existe uma conta que sirva para todas. Uma
// classe abstrata diz "toda filha precisa ter isto" sem fingir que sabe a
// resposta.
//
// 1. O triângulo ficou com a área 0, que era só um valor de mentira, e ninguém
//    avisou. Troque o corpo do area() de Forma por = 0, que quer dizer "sem
//    corpo".
// 2. Agora o C++ cobra a área do triângulo. Escreva: base vezes altura,
//    dividido por 2.
//
// Saída esperada:
//   quadrado: área 16
//   triângulo: área 6

#include <iostream>
#include <string>
#include <vector>

class Forma {
public:
    Forma(std::string nome) : nome(nome) {}

    virtual int area() = 0;

    std::string descrever() {
        return nome + ": área " + std::to_string(area());
    }

private:
    std::string nome;
};

class Quadrado : public Forma {
public:
    Quadrado(int lado) : Forma("quadrado"), lado(lado) {}

    int area() override {
        return lado * lado;
    }

private:
    int lado;
};

class Triangulo : public Forma {
public:
    Triangulo(int base, int altura) : Forma("triângulo"), base(base), altura(altura) {}

    int area() override {
        return base * altura / 2;
    }

private:
    int base;
    int altura;
};

int main() {
    Quadrado quadrado(4);
    Triangulo triangulo(3, 4);

    std::vector<Forma*> formas = {&quadrado, &triangulo};
    for (Forma* forma : formas) {
        std::cout << forma->descrever() << "\n";
    }
}
