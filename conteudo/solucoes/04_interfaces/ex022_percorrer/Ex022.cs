// Exercício 22: Percorrer um objeto
//
// Uma playlist guarda músicas em uma lista private. Dá para percorrê-la com o
// laço de sempre, sem abrir a lista, se ela cumprir o combinado da linguagem.
//
// 1. Faça Playlist implementar IEnumerable<string>.
// 2. Escreva GetEnumerator(), que devolve um IEnumerator<string>. A lista já
//    tem um: é só repassar. A segunda versão dele, que a interface também
//    pede, já está pronta.
//
// Saída esperada:
//   Aquarela
//   Garoa
//   Trem das Onze

using System.Collections;

var playlist = new Playlist(["Aquarela", "Garoa", "Trem das Onze"]);
foreach (string musica in playlist)
{
    Console.WriteLine(musica);
}

class Playlist : IEnumerable<string>
{
    private List<string> musicas;

    public Playlist(List<string> musicas)
    {
        this.musicas = musicas;
    }

    public IEnumerator<string> GetEnumerator()
    {
        return musicas.GetEnumerator();
    }

    IEnumerator IEnumerable.GetEnumerator() => GetEnumerator();
}
