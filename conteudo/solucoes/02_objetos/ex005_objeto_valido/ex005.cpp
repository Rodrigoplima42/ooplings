// Exercício 5: Objeto sempre válido
//
// Um horário às 30h não existe. Se a classe nunca deixar um objeto assim
// nascer nem aparecer depois, ninguém mais precisa conferir.
//
// 1. O construtor deve recusar o que não estiver entre 0 e 23, lançando um
//    erro com a mensagem "não existe a hora " e o número. Use
//    std::invalid_argument.
// 2. Ao adiantar, depois das 23h vem a 0h de novo.
//
// Saída esperada:
//   14h
//   recusado: não existe a hora 30
//   3h

#include <iostream>
#include <stdexcept>
#include <string>

class Horario {
public:
    Horario(int hora) {
        if (hora < 0 || hora > 23) {
            std::string texto = std::to_string(hora);
            throw std::invalid_argument("não existe a hora " + texto);
        }
        this->hora = hora;
    }

    void adiantar(int horas) {
        hora = (hora + horas) % 24;
    }

    std::string descrever() {
        return std::to_string(hora) + "h";
    }

private:
    int hora;
};

int main() {
    std::cout << Horario(14).descrever() << "\n";

    try {
        std::cout << Horario(30).descrever() << "\n";
    } catch (const std::invalid_argument& erro) {
        std::cout << "recusado: " << erro.what() << "\n";
    }

    Horario voo(22);
    voo.adiantar(5);
    std::cout << voo.descrever() << "\n";
}
