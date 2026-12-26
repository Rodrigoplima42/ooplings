// Exercício 4: Valores padrão
//
// Nem todo mundo quer escolher tudo. Um objeto pode nascer com valores padrão
// no lugar do que não foi informado.
//
// 1. Sem o açúcar, o café deve vir com 0.
// 2. Sem nada, deve ser um café médio com 0 de açúcar. Não é preciso outro
//    construtor.
//
// Saída esperada:
//   café grande com 2 de açúcar
//   café pequeno com 0 de açúcar
//   café médio com 0 de açúcar

#include <iostream>
#include <string>

class Cafe {
public:
    Cafe(std::string tamanho = "médio", int acucar = 0) {
        this->tamanho = tamanho;
        this->acucar = acucar;
    }

    std::string descrever() {
        return "café " + tamanho + " com " + std::to_string(acucar) + " de açúcar";
    }

private:
    std::string tamanho;
    int acucar;
};

int main() {
    std::cout << Cafe("grande", 2).descrever() << "\n";
    std::cout << Cafe("pequeno").descrever() << "\n";
    std::cout << Cafe().descrever() << "\n";
}
