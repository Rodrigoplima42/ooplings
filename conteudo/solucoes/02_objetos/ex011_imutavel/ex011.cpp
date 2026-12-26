// Exercício 11: Objeto imutável
//
// Um objeto imutável nunca muda depois de criado. No lugar de alterar o valor,
// um método devolve outro objeto, e quem tinha o antigo não leva susto.
//
// 1. somar tenta mudar o próprio objeto, e o const não deixa. Devolva um
//    Dinheiro novo.
// 2. Escreva também tirar e use-o para tirar 30 do valor com bônus.
//
// Saída esperada:
//   Salário: 100
//   Com bônus: 150
//   Com desconto: 120

#include <iostream>

class Dinheiro {
public:
    const int reais;

    Dinheiro(int reais) : reais(reais) {}

    Dinheiro somar(int valor) const {
        return Dinheiro(reais + valor);
    }

    Dinheiro tirar(int valor) const {
        return Dinheiro(reais - valor);
    }
};

int main() {
    Dinheiro salario(100);
    Dinheiro com_bonus = salario.somar(50);
    std::cout << "Salário: " << salario.reais << "\n";
    std::cout << "Com bônus: " << com_bonus.reais << "\n";
    std::cout << "Com desconto: " << com_bonus.tirar(30).reais << "\n";
}
