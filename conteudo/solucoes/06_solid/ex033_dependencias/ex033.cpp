// Exercício 33: D: receber em vez de criar
//
// O D de SOLID diz que uma classe deve depender de uma promessa, e não de uma
// classe pronta. O Cadastro cria um Email por conta própria, e não há como
// fazê-lo avisar por SMS.
//
// 1. Escreva a classe abstrata Canal, com void enviar(std::string nome), e
//    faça Email e Sms herdarem dela.
// 2. O Cadastro recebe um Canal& no construtor, em vez de ter um Email.
//
// Saída esperada:
//   e-mail para Ana
//   SMS para Davi

#include <iostream>
#include <string>

class Canal {
public:
    virtual ~Canal() = default;
    virtual void enviar(std::string nome) = 0;
};

class Email : public Canal {
public:
    void enviar(std::string nome) override {
        std::cout << "e-mail para " << nome << "\n";
    }
};

class Sms : public Canal {
public:
    void enviar(std::string nome) override {
        std::cout << "SMS para " << nome << "\n";
    }
};

class Cadastro {
public:
    Cadastro(Canal& canal) : canal(canal) {}

    void inscrever(std::string nome) {
        canal.enviar(nome);
    }

private:
    Canal& canal;
};

int main() {
    Email email;
    Cadastro(email).inscrever("Ana");

    Sms sms;
    Cadastro(sms).inscrever("Davi");
}
