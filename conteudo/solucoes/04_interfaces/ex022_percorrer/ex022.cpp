// Exercício 22: Percorrer um objeto
//
// Uma playlist guarda músicas em uma lista private. Dá para percorrê-la com o
// laço de sempre, sem abrir a lista, se ela cumprir o combinado da linguagem.
//
// 1. O laço chama begin() e end() no objeto. Escreva os dois em Playlist,
//    repassando os da lista. O tipo pode ser auto.
//
// Saída esperada:
//   Aquarela
//   Garoa
//   Trem das Onze

#include <iostream>
#include <string>
#include <vector>

class Playlist {
public:
    Playlist(std::vector<std::string> musicas) : musicas(musicas) {}

    auto begin() const {
        return musicas.begin();
    }

    auto end() const {
        return musicas.end();
    }

private:
    std::vector<std::string> musicas;
};

int main() {
    Playlist playlist({"Aquarela", "Garoa", "Trem das Onze"});
    for (const std::string& musica : playlist) {
        std::cout << musica << "\n";
    }
}
