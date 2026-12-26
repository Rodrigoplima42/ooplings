// Exercício 39: Método-molde (Template Method)
//
// Café e chá são feitos quase do mesmo jeito, e cada classe escreveu a receita
// inteira. A do chá esqueceu de servir. A receita deveria estar em um lugar
// só, com um espaço para o que muda.
//
// 1. Escreva preparar() na mãe, com os três passos: ferver, o passo próprio da
//    bebida e servir. Sem virtual, nenhuma filha muda a ordem.
// 2. O passo próprio é um método virtual puro, meio(). As filhas escrevem só
//    ele.
//
// Saída esperada:
//   café: ferver, coar, servir
//   chá: ferver, esperar, servir

#include <iostream>
#include <string>

class Bebida {
public:
    virtual ~Bebida() = default;

    std::string preparar() const {
        return "ferver, " + meio() + ", servir";
    }

protected:
    virtual std::string meio() const = 0;
};

class Cafe : public Bebida {
protected:
    std::string meio() const override {
        return "coar";
    }
};

class Cha : public Bebida {
protected:
    std::string meio() const override {
        return "esperar";
    }
};

int main() {
    std::cout << "café: " << Cafe().preparar() << "\n";
    std::cout << "chá: " << Cha().preparar() << "\n";
}
