// Exercício 34: Estratégia (Strategy)
//
// O carrinho precisa trocar de desconto com o programa rodando. Em vez de um
// if para cada promoção, ele guarda um objeto que sabe fazer a conta, e troca
// de objeto quando muda a promoção.
//
// 1. Guarde em Carrinho o desconto em uso, em um std::unique_ptr<Desconto>.
//    Ele começa como Nenhum.
// 2. usar troca o desconto, e total devolve o preço depois de aplicá-lo.
//
// Saída esperada:
//   sem desconto: 100
//   metade: 50
//   menos quinze: 85

#include <iostream>
#include <memory>

class Desconto {
public:
    virtual ~Desconto() = default;
    virtual int aplicar(int preco) const = 0;
};

class Nenhum : public Desconto {
public:
    int aplicar(int preco) const override {
        return preco;
    }
};

class Metade : public Desconto {
public:
    int aplicar(int preco) const override {
        return preco / 2;
    }
};

class MenosQuinze : public Desconto {
public:
    int aplicar(int preco) const override {
        return preco - 15;
    }
};

class Carrinho {
public:
    Carrinho(int preco) : preco(preco) {}

    void usar(std::unique_ptr<Desconto> novo) {
        desconto = std::move(novo);
    }

    int total() const {
        return desconto->aplicar(preco);
    }

private:
    int preco;
    std::unique_ptr<Desconto> desconto = std::make_unique<Nenhum>();
};

int main() {
    Carrinho carrinho(100);
    std::cout << "sem desconto: " << carrinho.total() << "\n";

    carrinho.usar(std::make_unique<Metade>());
    std::cout << "metade: " << carrinho.total() << "\n";

    carrinho.usar(std::make_unique<MenosQuinze>());
    std::cout << "menos quinze: " << carrinho.total() << "\n";
}
