// Exercício 9: Objeto como texto
//
// Mostrar um objeto na tela não diz nada de útil, porque ninguém contou como
// ele é em texto. A própria classe pode dizer.
//
// 1. Escreva ToString() em Musica. O método Duracao() já está pronto.
//
// Saída esperada:
//   Aquarela (4:07)
//   Tocando agora: Garoa (2:35)

var primeira = new Musica("Aquarela", 247);
var segunda = new Musica("Garoa", 155);

Console.WriteLine(primeira);
Console.WriteLine($"Tocando agora: {segunda}");

class Musica
{
    private string titulo;
    private int segundos;

    public Musica(string titulo, int segundos)
    {
        this.titulo = titulo;
        this.segundos = segundos;
    }

    public string Duracao()
    {
        return $"{segundos / 60}:{segundos % 60:00}";
    }

    public override string ToString()
    {
        return $"{titulo} ({Duracao()})";
    }
}
