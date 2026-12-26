// Exercício 7: Dois nomes, um objeto
//
// A receita da festa parte da do almoço, mas mudar uma não pode mexer na
// outra.
//
// 1. O C++ copiaria sozinho, mas o & faz de festa só outro nome para o almoço.
//    Conserte.
// 2. A função dobrar recebe uma cópia, e o que ela muda se perde. Faça-a
//    receber a própria receita.
//
// Saída esperada:
//   almoço: 4 porções
//   festa: 40 porções

#include <iostream>
#include <string>

class Receita {
public:
    std::string nome;
    int porcoes;

    Receita(std::string nome, int porcoes) {
        this->nome = nome;
        this->porcoes = porcoes;
    }

    std::string descrever() {
        return nome + ": " + std::to_string(porcoes) + " porções";
    }
};

void dobrar(Receita receita) {
    receita.porcoes *= 2;
}

int main() {
    Receita almoco("almoço", 4);

    Receita& festa = almoco;
    festa.nome = "festa";
    festa.porcoes = 20;
    dobrar(festa);

    std::cout << almoco.descrever() << "\n";
    std::cout << festa.descrever() << "\n";
}
