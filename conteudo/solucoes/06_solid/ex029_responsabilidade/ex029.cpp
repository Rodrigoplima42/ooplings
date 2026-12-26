// Exercício 29: S: uma responsabilidade
//
// O S de SOLID diz que uma classe deve ter um só motivo para mudar. Pedido tem
// dois: a conta e o texto do recibo. No meio do texto, alguém refez a conta e
// esqueceu o desconto.
//
// 1. Escreva uma classe Recibo, que recebe um const Pedido& no construtor e
//    tem um método texto(). A conta ela não faz: pergunta ao pedido.
// 2. Apague recibo() de Pedido e use Recibo(pedido).texto() no programa.
//
// Saída esperada:
//   Cobrar: 90
//   Recibo: 3 itens, 90 reais

#include <iostream>
#include <string>
#include <vector>

class Pedido {
public:
    Pedido(std::vector<int> precos) : precos(precos) {}

    int quantidade() const {
        return precos.size();
    }

    int total() const {
        int soma = 0;
        for (int preco : precos) {
            soma += preco;
        }
        return soma >= 100 ? soma - 10 : soma;
    }

private:
    std::vector<int> precos;
};

class Recibo {
public:
    Recibo(const Pedido& pedido) : pedido(pedido) {}

    std::string texto() const {
        std::string itens = std::to_string(pedido.quantidade());
        std::string total = std::to_string(pedido.total());
        return "Recibo: " + itens + " itens, " + total + " reais";
    }

private:
    const Pedido& pedido;
};

int main() {
    Pedido pedido({40, 35, 25});
    std::cout << "Cobrar: " << pedido.total() << "\n";
    std::cout << Recibo(pedido).texto() << "\n";
}
