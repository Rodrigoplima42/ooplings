// Exercício 6: Membro da classe
//
// Cada pedido tem o próprio número, mas a contagem de quantos já foram feitos
// é uma só. Ela não é de nenhum pedido: é da classe.
//
// 1. Todo pedido sai com o número 1, porque cada um tem a sua contagem. Faça a
//    contagem ser da classe.
// 2. Escreva quantos(), também da classe, que devolve a contagem, e mostre-a
//    no fim do programa.
//
// Saída esperada:
//   Pedido 1: pão
//   Pedido 2: leite
//   Pedido 3: café
//   Pedidos feitos: 3

#include <iostream>
#include <string>

class Pedido {
public:
    Pedido(std::string produto) {
        criados++;
        numero = criados;
        this->produto = produto;
    }

    // TODO: quantos()

    std::string descrever() {
        return "Pedido " + std::to_string(numero) + ": " + produto;
    }

private:
    int criados = 0;
    int numero;
    std::string produto;
};

int main() {
    std::cout << Pedido("pão").descrever() << "\n";
    std::cout << Pedido("leite").descrever() << "\n";
    std::cout << Pedido("café").descrever() << "\n";
    // TODO: mostre "Pedidos feitos: 3", perguntando à classe
}
