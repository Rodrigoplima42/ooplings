// Exercício 17: Proibir a troca
//
// Nem tudo deve poder ser trocado. A nota de uma prova sai dos acertos, e
// nenhuma filha de Prova deveria conseguir mudar isso.
//
// 1. A prova de matemática trocou a conta e dá sempre 10. Proíba isso: ponha
//    final no nota() de Prova, no lugar do override.
// 2. Agora o C++ recusa a prova de matemática. Apague a troca.
//
// Saída esperada:
//   Trabalho: 7
//   Prova: 6
//   Prova de matemática: 3

#include <iostream>

class Avaliacao {
public:
    virtual int nota() = 0;
};

class Trabalho : public Avaliacao {
public:
    int nota() override {
        return 7;
    }
};

class Prova : public Avaliacao {
public:
    Prova(int acertos) : acertos(acertos) {}

    int nota() override {
        return acertos;
    }

private:
    int acertos;
};

class ProvaDeMatematica : public Prova {
public:
    ProvaDeMatematica(int acertos) : Prova(acertos) {}

    int nota() override {
        return 10;
    }
};

int main() {
    std::cout << "Trabalho: " << Trabalho().nota() << "\n";
    std::cout << "Prova: " << Prova(6).nota() << "\n";
    std::cout << "Prova de matemática: " << ProvaDeMatematica(3).nota() << "\n";
}
