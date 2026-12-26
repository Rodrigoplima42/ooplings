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
    // TODO: preparar() e meio()
};

class Cafe : public Bebida {
public:
    std::string preparar() const {
        return "ferver, coar, servir";
    }
};

class Cha : public Bebida {
public:
    std::string preparar() const {
        return "ferver, esperar";
    }
};

int main() {
    std::cout << "café: " << Cafe().preparar() << "\n";
    std::cout << "chá: " << Cha().preparar() << "\n";
}
