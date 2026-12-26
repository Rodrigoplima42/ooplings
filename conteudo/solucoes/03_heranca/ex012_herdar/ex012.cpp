// Exercício 12: Herança
//
// Um mago é um personagem, com algo a mais. Ao herdar, a filha recebe tudo o
// que a mãe tem e só escreve a diferença.
//
// 1. O mago não sabe perder vida nem dizer como está, embora Personagem saiba.
//    Faça Mago herdar de Personagem.
// 2. Escreva no mago o que é só dele: curar, que soma 3 à vida.
//
// Saída esperada:
//   Vida: 6
//   Vida: 9

#include <iostream>
#include <string>

class Personagem {
public:
    int vida = 10;

    void receber(int dano) {
        vida -= dano;
    }

    std::string estado() {
        return "Vida: " + std::to_string(vida);
    }
};

class Mago : public Personagem {
public:
    void curar() {
        vida += 3;
    }
};

int main() {
    Mago mago;
    mago.receber(4);
    std::cout << mago.estado() << "\n";

    mago.curar();
    std::cout << mago.estado() << "\n";
}
