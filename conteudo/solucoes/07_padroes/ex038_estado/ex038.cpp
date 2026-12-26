// Exercício 38: Estado (State)
//
// A mesma catraca responde diferente se está travada ou livre. Cada situação
// vira uma classe, e a catraca repassa o pedido para a situação em que está.
//
// 1. Faça moeda() e empurrar() da Catraca repassarem o pedido ao estado,
//    entregando a própria catraca: *this.
// 2. Quem empurra uma catraca livre passa, e ela trava de novo. Falta isso em
//    Livre.
//
// Saída esperada:
//   empurrar: travada
//   moeda: liberou
//   moeda: já estava livre
//   empurrar: passou
//   empurrar: travada

#include <iostream>
#include <string>

class Catraca; // está mais abaixo, mas os estados já falam dela

class Estado {
public:
    virtual ~Estado() = default;
    virtual std::string moeda(Catraca& catraca) const = 0;
    virtual std::string empurrar(Catraca& catraca) const = 0;
};

class Travada : public Estado {
public:
    std::string moeda(Catraca& catraca) const override;
    std::string empurrar(Catraca& catraca) const override;
};

class Livre : public Estado {
public:
    std::string moeda(Catraca& catraca) const override;
    std::string empurrar(Catraca& catraca) const override;
};

const Travada travada{};
const Livre livre{};

class Catraca {
public:
    void mudar(const Estado& novo) {
        estado = &novo;
    }

    std::string moeda() {
        return estado->moeda(*this);
    }

    std::string empurrar() {
        return estado->empurrar(*this);
    }

private:
    const Estado* estado = &travada;
};

std::string Travada::moeda(Catraca& catraca) const {
    catraca.mudar(livre);
    return "liberou";
}

std::string Travada::empurrar(Catraca& catraca) const {
    return "travada";
}

std::string Livre::moeda(Catraca& catraca) const {
    return "já estava livre";
}

std::string Livre::empurrar(Catraca& catraca) const {
    catraca.mudar(travada);
    return "passou";
}

int main() {
    Catraca catraca;
    std::cout << "empurrar: " << catraca.empurrar() << "\n";
    std::cout << "moeda: " << catraca.moeda() << "\n";
    std::cout << "moeda: " << catraca.moeda() << "\n";
    std::cout << "empurrar: " << catraca.empurrar() << "\n";
    std::cout << "empurrar: " << catraca.empurrar() << "\n";
}
