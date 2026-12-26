// Exercício 10: Valor calculado
//
// A área depende da largura e da altura. Se ela for guardada, vai ficar velha
// assim que uma das duas mudar.
//
// 1. A sala foi alargada, mas a área continua a de antes. Faça area() calcular
//    na hora, em vez de devolver um valor guardado, e apague o dado que
//    sobrou.
//
// Saída esperada:
//   Área: 12
//   Depois de alargar: 18

#include <iostream>

class Sala {
public:
    Sala(int largura, int altura) {
        this->largura = largura;
        this->altura = altura;
        area_ = largura * altura;
    }

    void alargar(int metros) {
        largura += metros;
    }

    int area() const {
        return area_;
    }

private:
    int largura;
    int altura;
    int area_;
};

int main() {
    Sala sala(4, 3);
    std::cout << "Área: " << sala.area() << "\n";

    sala.alargar(2);
    std::cout << "Depois de alargar: " << sala.area() << "\n";
}
