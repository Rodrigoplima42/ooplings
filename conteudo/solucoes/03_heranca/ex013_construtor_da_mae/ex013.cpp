// Exercício 13: Construtor da mãe
//
// Um livro é um produto com autor. O nome e o preço são private em Produto,
// então só o construtor dele consegue guardá-los.
//
// 1. O construtor de Livro só cuida do autor. Passe o nome e o preço para o
//    construtor da mãe, depois dos parênteses, com dois pontos.
//
// Saída esperada:
//   Caderno: 12 reais
//   Dom Casmurro: 30 reais, de Machado de Assis

#include <iostream>
#include <string>

class Produto {
public:
    Produto(std::string nome, int preco) {
        this->nome = nome;
        this->preco = preco;
    }

    std::string etiqueta() {
        return nome + ": " + std::to_string(preco) + " reais";
    }

private:
    std::string nome;
    int preco;
};

class Livro : public Produto {
public:
    std::string autor;

    Livro(std::string nome, int preco, std::string autor)
        : Produto(nome, preco) {
        this->autor = autor;
    }
};

int main() {
    Produto caderno("Caderno", 12);
    std::cout << caderno.etiqueta() << "\n";

    Livro livro("Dom Casmurro", 30, "Machado de Assis");
    std::cout << livro.etiqueta() << ", de " << livro.autor << "\n";
}
