// Exercício 30: O: aberto e fechado
//
// O O de SOLID diz que o programa deve aceitar coisas novas sem que se mexa no
// que já funciona. Chegou a entrega por drone, e a conta do frete, cheia de
// if, não sabe o que fazer com ela.
//
// 1. Ponha frete(int peso) em Entrega e passe a conta de cada uma para a
//    própria classe.
// 2. O frete do drone é 3 vezes o peso.
// 3. A função calcular agora só pergunta à entrega.
//
// Saída esperada:
//   Correio: 18
//   Moto: 15
//   Drone: 12

#include <iostream>

class Entrega {
public:
    virtual ~Entrega() = default;
    virtual int frete(int peso) const = 0;
};

class Correio : public Entrega {
public:
    int frete(int peso) const override {
        return 10 + 2 * peso;
    }
};

class Moto : public Entrega {
public:
    int frete(int peso) const override {
        return 15;
    }
};

class Drone : public Entrega {
public:
    int frete(int peso) const override {
        return 3 * peso;
    }
};

int calcular(const Entrega& entrega, int peso) {
    return entrega.frete(peso);
}

int main() {
    std::cout << "Correio: " << calcular(Correio(), 4) << "\n";
    std::cout << "Moto: " << calcular(Moto(), 4) << "\n";
    std::cout << "Drone: " << calcular(Drone(), 4) << "\n";
}
