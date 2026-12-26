// Exercício 23: Composição
//
// Um avião não é um motor: ele tem motores, e mais de um. Quando a frase certa
// é "tem", o caminho não é herdar, e sim guardar um objeto dentro do outro.
//
// 1. Faça Aviao deixar de herdar de Motor e guardar dois motores, o esquerdo e
//    o direito.
// 2. Ao ligar o avião, os dois motores ligam. A força dele é a soma das duas.
//
// Saída esperada:
//   Força parado: 0
//   Força ligado: 200

#include <iostream>

class Motor {
public:
    void ligar() {
        ligado = true;
    }

    int forca() const {
        return ligado ? 100 : 0;
    }

private:
    bool ligado = false;
};

class Aviao {
public:
    void ligar() {
        esquerdo.ligar();
        direito.ligar();
    }

    int forca() const {
        return esquerdo.forca() + direito.forca();
    }

private:
    Motor esquerdo;
    Motor direito;
};

int main() {
    Aviao aviao;
    std::cout << "Força parado: " << aviao.forca() << "\n";

    aviao.ligar();
    std::cout << "Força ligado: " << aviao.forca() << "\n";
}
