// Exercício 35: Fábrica (Factory)
//
// O programa recebe o nome de um arquivo e precisa do objeto que sabe abri-lo.
// Uma fábrica é o lugar que decide qual classe criar. O resto do programa só
// vê o resultado.
//
// 1. Complete Leitores.Para: nome que termina em .png dá uma Imagem, e em
//    .mp3, um Som.
// 2. Para qualquer outro, lance ArgumentException com o texto "não sei abrir".
//
// Saída esperada:
//   praia.png: mostra a imagem
//   chuva.mp3: toca o som
//   lista.xyz: não sei abrir

foreach (string nome in new[] { "praia.png", "chuva.mp3", "lista.xyz" })
{
    try
    {
        Console.WriteLine($"{nome}: {Leitores.Para(nome).Abrir()}");
    }
    catch (ArgumentException erro)
    {
        Console.WriteLine($"{nome}: {erro.Message}");
    }
}

interface ILeitor
{
    string Abrir();
}

class Imagem : ILeitor
{
    public string Abrir()
    {
        return "mostra a imagem";
    }
}

class Som : ILeitor
{
    public string Abrir()
    {
        return "toca o som";
    }
}

static class Leitores
{
    public static ILeitor Para(string nome)
    {
        if (nome.EndsWith(".png"))
        {
            return new Imagem();
        }
        if (nome.EndsWith(".mp3"))
        {
            return new Som();
        }
        throw new ArgumentException("não sei abrir");
    }
}
