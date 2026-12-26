// Exercício 27: O fim do objeto
//
// O que foi aberto precisa ser fechado, mesmo quando algo dá errado no meio.
// Aqui, o erro pula a linha que fecharia o arquivo.
//
// 1. Quando um objeto some, o C++ chama o destrutor dele. Troque void fechar()
//    pelo destrutor, ~Arquivo().
// 2. A linha que o fechava pode sair.
//
// Saída esperada:
//   abriu
//   lendo
//   fechou
//   erro: o arquivo está vazio

#include <iostream>
#include <stdexcept>

class Arquivo {
public:
    Arquivo() {
        std::cout << "abriu\n";
    }

    void ler() {
        std::cout << "lendo\n";
        throw std::runtime_error("o arquivo está vazio");
    }

    void fechar() {
        std::cout << "fechou\n";
    }
};

void processar() {
    Arquivo arquivo;
    arquivo.ler();
    arquivo.fechar();
}

int main() {
    try {
        processar();
    } catch (const std::runtime_error& erro) {
        std::cout << "erro: " << erro.what() << "\n";
    }
}
