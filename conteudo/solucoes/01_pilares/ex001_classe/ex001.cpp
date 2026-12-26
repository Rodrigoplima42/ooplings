// Exercício 1: Classe e objeto
//
// A classe é o molde, e cada objeto que sai dela guarda os próprios dados.
// Quem os guarda é o construtor, que roda quando o objeto é criado.
//
// 1. O construtor recebe o título e as páginas, mas não os guarda no objeto.
//    Conserte.
// 2. Crie um segundo livro, Vidas Secas, com 176 páginas, e mostre a
//    descrição dele.
//
// Saída esperada:
//   Dom Casmurro tem 256 páginas
//   Vidas Secas tem 176 páginas

#include <iostream>
#include <string>

class Livro {
public:
    std::string titulo;
    int paginas;

    Livro(std::string titulo, int paginas) {
        this->titulo = titulo;
        this->paginas = paginas;
    }

    std::string descrever() {
        return titulo + " tem " + std::to_string(paginas) + " páginas";
    }
};

int main() {
    Livro primeiro("Dom Casmurro", 256);
    std::cout << primeiro.descrever() << "\n";

    Livro segundo("Vidas Secas", 176);
    std::cout << segundo.descrever() << "\n";
}
