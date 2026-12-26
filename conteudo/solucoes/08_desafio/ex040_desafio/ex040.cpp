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

class Item {
public:
    Item(std::string titulo) : titulo(titulo) {}
    virtual ~Item() = default;

    bool tem_titulo(std::string procurado) const {
        return titulo == procurado;
    }

    bool livre() const {
        return !emprestado;
    }

    int emprestar() {
        if (emprestado) {
            throw std::runtime_error("já está emprestado");
        }
        emprestado = true;
        return prazo();
    }

protected:
    virtual int prazo() const = 0;

private:
    std::string titulo;
    bool emprestado = false;
};

class Livro : public Item {
public:
    using Item::Item;

protected:
    int prazo() const override {
        return 14;
    }
};

class Filme : public Item {
public:
    using Item::Item;

protected:
    int prazo() const override {
        return 3;
    }
};

class Biblioteca {
public:
    void guardar(std::unique_ptr<Item> item) {
        itens.push_back(std::move(item));
    }

    int emprestar(std::string titulo) {
        for (std::unique_ptr<Item>& item : itens) {
            if (item->tem_titulo(titulo)) {
                return item->emprestar();
            }
        }
        throw std::runtime_error("não existe aqui");
    }

    int livres() const {
        int total = 0;
        for (const std::unique_ptr<Item>& item : itens) {
            if (item->livre()) {
                total++;
            }
        }
        return total;
    }

private:
    std::vector<std::unique_ptr<Item>> itens;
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
