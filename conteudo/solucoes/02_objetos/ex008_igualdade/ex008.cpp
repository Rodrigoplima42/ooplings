// Exercício 8: Igualdade
//
// Dois objetos com os mesmos dados são iguais? Quem decide é a classe.
// Enquanto ela não diz nada, cada objeto só é igual a ele mesmo.
//
// 1. O C++ nem compara dois objetos de uma classe se ela não disser como.
//    Escreva o operador ==: dois pontos são iguais quando x e y são iguais.
//
// Saída esperada:
//   a e b: mesmo lugar
//   a e c: lugares diferentes
//   Lugares na lista: 2

#include <algorithm>
#include <iostream>
#include <vector>

class Ponto {
public:
    Ponto(int x, int y) {
        this->x = x;
        this->y = y;
    }

    bool operator==(const Ponto& outro) const {
        return x == outro.x && y == outro.y;
    }

private:
    int x;
    int y;
};

int main() {
    Ponto a(2, 3);
    Ponto b(2, 3);
    Ponto c(5, 1);

    std::cout << "a e b: " << (a == b ? "mesmo lugar" : "lugares diferentes") << "\n";
    std::cout << "a e c: " << (a == c ? "mesmo lugar" : "lugares diferentes") << "\n";

    std::vector<Ponto> lugares;
    for (const Ponto& ponto : {a, b, c}) {
        if (std::find(lugares.begin(), lugares.end(), ponto) == lugares.end()) {
            lugares.push_back(ponto);
        }
    }
    std::cout << "Lugares na lista: " << lugares.size() << "\n";
}
