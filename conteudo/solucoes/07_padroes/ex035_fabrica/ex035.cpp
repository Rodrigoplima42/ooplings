// Exercício 35: Fábrica (Factory)
//
// O programa recebe o nome de um arquivo e precisa do objeto que sabe abri-lo.
// Uma fábrica é o lugar que decide qual classe criar. O resto do programa só
// vê o resultado.
//
// 1. Complete leitor_para: nome que termina em .png dá uma Imagem, e em .mp3,
//    um Som.
// 2. Para qualquer outro, lance std::invalid_argument com o texto "não sei
//    abrir".
//
// Saída esperada:
//   praia.png: mostra a imagem
//   chuva.mp3: toca o som
//   lista.xyz: não sei abrir

#include <iostream>
#include <memory>
#include <stdexcept>
#include <string>

class Leitor {
public:
    virtual ~Leitor() = default;
    virtual std::string abrir() const = 0;
};

class Imagem : public Leitor {
public:
    std::string abrir() const override {
        return "mostra a imagem";
    }
};

class Som : public Leitor {
public:
    std::string abrir() const override {
        return "toca o som";
    }
};

std::unique_ptr<Leitor> leitor_para(std::string nome) {
    if (nome.ends_with(".png")) {
        return std::make_unique<Imagem>();
    }
    if (nome.ends_with(".mp3")) {
        return std::make_unique<Som>();
    }
    throw std::invalid_argument("não sei abrir");
}

int main() {
    for (std::string nome : {"praia.png", "chuva.mp3", "lista.xyz"}) {
        try {
            std::unique_ptr<Leitor> leitor = leitor_para(nome);
            std::cout << nome << ": " << leitor->abrir() << "\n";
        } catch (const std::invalid_argument& erro) {
            std::cout << nome << ": " << erro.what() << "\n";
        }
    }
}
