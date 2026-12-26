// Exercício 37: Decorador (Decorator)
//
// Café com leite, com chocolate, com os dois: uma classe para cada mistura
// seria um exagero. O decorador embrulha uma bebida e também é uma bebida,
// então dá para embrulhar de novo.
//
// 1. ComLeite já está pronta e serve de modelo. ComChocolate esqueceu a bebida
//    que recebeu.
// 2. Faça os dois métodos dela partirem do que a bebida de dentro responde. O
//    chocolate acrescenta 3 ao preço.
//
// Saída esperada:
//   café: 5
//   café + leite: 7
//   café + leite + chocolate: 10

#include <iostream>
#include <string>

class Bebida {
public:
    virtual ~Bebida() = default;
    virtual std::string nome() const = 0;
    virtual int preco() const = 0;
};

class Cafe : public Bebida {
public:
    std::string nome() const override {
        return "café";
    }

    int preco() const override {
        return 5;
    }
};

class ComLeite : public Bebida {
public:
    ComLeite(const Bebida& bebida) : bebida(bebida) {}

    std::string nome() const override {
        return bebida.nome() + " + leite";
    }

    int preco() const override {
        return bebida.preco() + 2;
    }

private:
    const Bebida& bebida;
};

class ComChocolate : public Bebida {
public:
    ComChocolate(const Bebida& bebida) : bebida(bebida) {}

    std::string nome() const override {
        return bebida.nome() + " + chocolate";
    }

    int preco() const override {
        return bebida.preco() + 3;
    }

private:
    const Bebida& bebida;
};

void mostrar(const Bebida& bebida) {
    std::cout << bebida.nome() << ": " << bebida.preco() << "\n";
}

int main() {
    Cafe cafe;
    ComLeite com_leite(cafe);
    ComChocolate completo(com_leite);

    mostrar(cafe);
    mostrar(com_leite);
    mostrar(completo);
}
