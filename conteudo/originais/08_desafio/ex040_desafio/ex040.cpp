// Exercício 40: Desafio: a biblioteca
//
// O programa já usa uma biblioteca que ainda não existe. Escreva as classes
// que faltam, com o que você viu até aqui.
//
// 1. Item é abstrata. Guarda, em private, o título e se está emprestado, e tem
//    prazo(), que cada filha responde: Livro, 14 dias, e Filme, 3.
// 2. emprestar() de Item marca o item e devolve o prazo. Se já estiver
//    emprestado, lança std::runtime_error: "já está emprestado".
// 3. Biblioteca guarda os itens, em std::unique_ptr<Item>. Seu
//    emprestar(titulo) acha o item e o empresta. Se não há, lança
//    std::runtime_error: "não existe aqui".
// 4. livres() diz quantos não estão emprestados.
//
// Saída esperada:
//   O Cortiço: 14 dias
//   Central do Brasil: 3 dias
//   O Cortiço: já está emprestado
//   Dom Casmurro: não existe aqui
//   Livres: 1

#include <iostream>
#include <memory>
#include <stdexcept>
#include <string>
#include <vector>

// TODO: Item, Livro e Filme

class Biblioteca {
    // TODO
};

void pedir(Biblioteca& biblioteca, std::string titulo) {
    try {
        int dias = biblioteca.emprestar(titulo);
        std::cout << titulo << ": " << dias << " dias\n";
    } catch (const std::runtime_error& erro) {
        std::cout << titulo << ": " << erro.what() << "\n";
    }
}

int main() {
    Biblioteca biblioteca;
    biblioteca.guardar(std::make_unique<Livro>("O Cortiço"));
    biblioteca.guardar(std::make_unique<Livro>("Iracema"));
    biblioteca.guardar(std::make_unique<Filme>("Central do Brasil"));

    pedir(biblioteca, "O Cortiço");
    pedir(biblioteca, "Central do Brasil");
    pedir(biblioteca, "O Cortiço");
    pedir(biblioteca, "Dom Casmurro");
    std::cout << "Livres: " << biblioteca.livres() << "\n";
}
