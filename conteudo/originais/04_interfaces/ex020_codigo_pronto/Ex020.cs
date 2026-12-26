// Exercício 20: Código pronto para várias classes
//
// Um filme e um restaurante não são parentes, mas mostram as estrelas do mesmo
// jeito. Copiar o método nos dois é pedir para um deles ficar errado, e ficou:
// ao restaurante falta uma estrela.
//
// 1. Escreva o corpo de Estrelas() uma vez só, na interface.
// 2. Apague as duas cópias.
//
// Saída esperada:
//   Filme: ★★★★☆
//   Restaurante: ★★☆☆☆

IAvaliavel filme = new Filme();
IAvaliavel restaurante = new Restaurante();
Console.WriteLine($"Filme: {filme.Estrelas()}");
Console.WriteLine($"Restaurante: {restaurante.Estrelas()}");

interface IAvaliavel
{
    int Nota();

    string Estrelas();
}

class Filme : IAvaliavel
{
    public int Nota()
    {
        return 4;
    }

    public string Estrelas()
    {
        return new string('★', Nota()) + new string('☆', 5 - Nota());
    }
}

class Restaurante : IAvaliavel
{
    public int Nota()
    {
        return 2;
    }

    public string Estrelas()
    {
        return new string('★', Nota()) + new string('☆', 4 - Nota());
    }
}
