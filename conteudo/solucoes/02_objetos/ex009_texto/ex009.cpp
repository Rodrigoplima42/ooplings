// Exercício 9: Objeto como texto
//
// Mostrar um objeto na tela não diz nada de útil, porque ninguém contou como
// ele é em texto. A própria classe pode dizer.
//
// 1. Escreva, fora da classe, o operador << para uma Musica. O método
//    duracao() já está pronto.
//
// Saída esperada:
//   Aquarela (4:07)
//   Tocando agora: Garoa (2:35)

#include <iostream>
#include <string>

class Musica {
public:
    Musica(std::string titulo, int segundos) {
        this->titulo = titulo;
        this->segundos = segundos;
    }

    std::string nome() const {
        return titulo;
    }

    std::string duracao() const {
        int resto = segundos % 60;
        return std::to_string(segundos / 60) + (resto < 10 ? ":0" : ":") + std::to_string(resto);
    }

private:
    std::string titulo;
    int segundos;
};

std::ostream& operator<<(std::ostream& saida, const Musica& musica) {
    return saida << musica.nome() << " (" << musica.duracao() << ")";
}

int main() {
    Musica primeira("Aquarela", 247);
    Musica segunda("Garoa", 155);

    std::cout << primeira << "\n";
    std::cout << "Tocando agora: " << segunda << "\n";
}
