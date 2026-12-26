// Exercício 28: Classe genérica
//
// Uma caixa funciona igual para qualquer coisa que se guarde nela. Em vez de
// uma classe para textos e outra para números, o tipo vira um parâmetro da
// classe.
//
// 1. O programa quer uma caixa de texto e outra de número. Ponha template
//    <typename T> na linha de cima da classe e use T no lugar de std::string.
//
// Saída esperada:
//   Na carta: feliz aniversário
//   Na idade: 30
//   Um ano depois: 31

#include <iostream>
#include <string>

class Caixa {
public:
    Caixa(std::string conteudo) : conteudo(conteudo) {}

    std::string abrir() const {
        return conteudo;
    }

    void trocar(std::string novo) {
        conteudo = novo;
    }

private:
    std::string conteudo;
};

int main() {
    Caixa<std::string> carta("feliz aniversário");
    std::cout << "Na carta: " << carta.abrir() << "\n";

    Caixa<int> idade(30);
    std::cout << "Na idade: " << idade.abrir() << "\n";

    idade.trocar(idade.abrir() + 1);
    std::cout << "Um ano depois: " << idade.abrir() << "\n";
}
