// Exercício 22: Percorrer um objeto
//
// Uma playlist guarda músicas em uma lista private. Dá para percorrê-la com o
// laço de sempre, sem abrir a lista, se ela cumprir o combinado da linguagem.
//
// 1. Faça Playlist implementar Iterable<String>.
// 2. Escreva iterator(), que devolve um Iterator<String>. A lista já tem um: é
//    só repassar.
//
// Saída esperada:
//   Aquarela
//   Garoa
//   Trem das Onze

import java.util.Iterator;
import java.util.List;

class Ex022 {
    void main() {
        Playlist playlist = new Playlist(List.of("Aquarela", "Garoa", "Trem das Onze"));
        for (String musica : playlist) {
            System.out.println(musica);
        }
    }
}

class Playlist implements Iterable<String> {
    private List<String> musicas;

    Playlist(List<String> musicas) {
        this.musicas = musicas;
    }

    @Override
    public Iterator<String> iterator() {
        return musicas.iterator();
    }
}
