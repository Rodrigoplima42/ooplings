// Exercício 13: Construtor da mãe
//
// Um livro é um produto com autor. O nome e o preço são private em Produto,
// então só o construtor dele consegue guardá-los.
//
// 1. O construtor de Livro só cuida do autor. Passe o nome e o preço para o
//    construtor da mãe, com base(...), depois dos parênteses.
//
// Saída esperada:
//   Caderno: 12 reais
//   Dom Casmurro: 30 reais, de Machado de Assis

var caderno = new Produto("Caderno", 12);
Console.WriteLine(caderno.Etiqueta());

var livro = new Livro("Dom Casmurro", 30, "Machado de Assis");
Console.WriteLine($"{livro.Etiqueta()}, de {livro.Autor}");

class Produto
{
    private string nome;
    private int preco;

    public Produto(string nome, int preco)
    {
        this.nome = nome;
        this.preco = preco;
    }

    public string Etiqueta()
    {
        return $"{nome}: {preco} reais";
    }
}

class Livro : Produto
{
    public string Autor { get; }

    public Livro(string nome, int preco, string autor) : base(nome, preco)
    {
        Autor = autor;
    }
}
