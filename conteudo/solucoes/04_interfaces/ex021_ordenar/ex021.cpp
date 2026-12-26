// Exercício 21: Ordenar objetos
//
// Para ordenar números, basta saber qual é o menor. Para ordenar corredores, a
// classe precisa dizer o que vem antes: aqui, o menor tempo.
//
// 1. Escreva o operador < em Corredor: ele diz se o tempo deste é menor que o
//    do outro.
//
// Saída esperada:
//   Bia: 52s
//   Davi: 58s
//   Ana: 61s

#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

class Corredor {
public:
    Corredor(std::string nome, int tempo) : nome(nome), tempo(tempo) {}

    bool operator<(const Corredor& outro) const {
        return tempo < outro.tempo;
    }

    std::string descrever() const {
        return nome + ": " + std::to_string(tempo) + "s";
    }

private:
    std::string nome;
    int tempo;
};

int main() {
    std::vector<Corredor> chegada = {{"Ana", 61}, {"Bia", 52}, {"Davi", 58}};
    std::sort(chegada.begin(), chegada.end());
    for (const Corredor& corredor : chegada) {
        std::cout << corredor.descrever() << "\n";
    }
}
