// Exercício 26: Enum com comportamento
//
// Um copo só pode ser pequeno, médio ou grande. Um enum é um tipo com uma
// lista fechada de valores, e o que cada valor sabe fica junto dele.
//
// 1. O preço esqueceu um dos tamanhos, e o C++ percebeu. O grande custa 9.
// 2. Um enum do C++ não tem métodos. Escreva ao lado de preco outra função,
//    tem_brinde, que só é verdade para o grande.
//
// Saída esperada:
//   pequeno: 5
//   médio: 7
//   grande: 9
//   brinde no pequeno: não
//   brinde no grande: sim

#include <iostream>
#include <stdexcept>

enum class Tamanho { pequeno, medio, grande };

int preco(Tamanho tamanho) {
    switch (tamanho) {
        case Tamanho::pequeno: return 5;
        case Tamanho::medio: return 7;
        case Tamanho::grande: return 9;
    }
    throw std::logic_error("tamanho que não existe");
}

bool tem_brinde(Tamanho tamanho) {
    return tamanho == Tamanho::grande;
}

int main() {
    std::cout << "pequeno: " << preco(Tamanho::pequeno) << "\n";
    std::cout << "médio: " << preco(Tamanho::medio) << "\n";
    std::cout << "grande: " << preco(Tamanho::grande) << "\n";

    std::cout << "brinde no pequeno: " << (tem_brinde(Tamanho::pequeno) ? "sim" : "não") << "\n";
    std::cout << "brinde no grande: " << (tem_brinde(Tamanho::grande) ? "sim" : "não") << "\n";
}
