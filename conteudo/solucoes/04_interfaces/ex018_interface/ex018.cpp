// Exercício 18: Interface
//
// Um e-mail e um SMS não têm nada em comum, a não ser saber enviar um aviso.
// Uma interface é esse combinado: diz o que a classe sabe fazer, e não como.
//
// 1. A função avisar aceita qualquer Avisador, mas Sms não prometeu ser um.
//    Faça-o herdar da interface.
// 2. O combinado pede um método enviar. Acerte o nome no Sms.
//
// Saída esperada:
//   e-mail para ana@exemplo.com: reunião às 9h
//   SMS para 5555-0101: reunião às 9h

#include <iostream>
#include <string>

class Avisador {
public:
    virtual std::string enviar(std::string texto) const = 0;
};

class Email : public Avisador {
public:
    Email(std::string endereco) : endereco(endereco) {}

    std::string enviar(std::string texto) const override {
        return "e-mail para " + endereco + ": " + texto;
    }

private:
    std::string endereco;
};

class Sms : public Avisador {
public:
    Sms(std::string numero) : numero(numero) {}

    std::string enviar(std::string texto) const override {
        return "SMS para " + numero + ": " + texto;
    }

private:
    std::string numero;
};

void avisar(const Avisador& avisador) {
    std::cout << avisador.enviar("reunião às 9h") << "\n";
}

int main() {
    avisar(Email("ana@exemplo.com"));
    avisar(Sms("5555-0101"));
}
