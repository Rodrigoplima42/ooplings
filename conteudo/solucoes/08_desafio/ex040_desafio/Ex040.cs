// Exercício 40: Desafio: a biblioteca
//
// O programa já usa uma biblioteca que ainda não existe. Escreva as classes
// que faltam, com o que você viu até aqui.
//
// 1. Item é abstrata. Guarda, em private, o título e se está emprestado, e tem
//    Prazo(), que cada filha responde: Livro, 14 dias, e Filme, 3.
// 2. Emprestar() de Item marca o item e devolve o prazo. Se já estiver
//    emprestado, lança InvalidOperationException: "já está emprestado".
// 3. Biblioteca guarda os itens. Seu Emprestar(titulo) acha o item e o
//    empresta. Se não há, lança InvalidOperationException: "não existe aqui".
// 4. Livres() diz quantos não estão emprestados.
//
// Saída esperada:
//   O Cortiço: 14 dias
//   Central do Brasil: 3 dias
//   O Cortiço: já está emprestado
//   Dom Casmurro: não existe aqui
//   Livres: 1

var biblioteca = new Biblioteca();
biblioteca.Guardar(new Livro("O Cortiço"));
biblioteca.Guardar(new Livro("Iracema"));
biblioteca.Guardar(new Filme("Central do Brasil"));

Pedir("O Cortiço");
Pedir("Central do Brasil");
Pedir("O Cortiço");
Pedir("Dom Casmurro");
Console.WriteLine($"Livres: {biblioteca.Livres()}");

void Pedir(string titulo)
{
    try
    {
        Console.WriteLine($"{titulo}: {biblioteca.Emprestar(titulo)} dias");
    }
    catch (InvalidOperationException erro)
    {
        Console.WriteLine($"{titulo}: {erro.Message}");
    }
}

abstract class Item
{
    private string titulo;
    private bool emprestado = false;

    public Item(string titulo)
    {
        this.titulo = titulo;
    }

    protected abstract int Prazo();

    public bool TemTitulo(string procurado)
    {
        return titulo == procurado;
    }

    public bool Livre()
    {
        return !emprestado;
    }

    public int Emprestar()
    {
        if (emprestado)
        {
            throw new InvalidOperationException("já está emprestado");
        }
        emprestado = true;
        return Prazo();
    }
}

class Livro : Item
{
    public Livro(string titulo) : base(titulo)
    {
    }

    protected override int Prazo()
    {
        return 14;
    }
}

class Filme : Item
{
    public Filme(string titulo) : base(titulo)
    {
    }

    protected override int Prazo()
    {
        return 3;
    }
}

class Biblioteca
{
    private List<Item> itens = [];

    public void Guardar(Item item)
    {
        itens.Add(item);
    }

    public int Emprestar(string titulo)
    {
        foreach (Item item in itens)
        {
            if (item.TemTitulo(titulo))
            {
                return item.Emprestar();
            }
        }
        throw new InvalidOperationException("não existe aqui");
    }

    public int Livres()
    {
        int total = 0;
        foreach (Item item in itens)
        {
            if (item.Livre())
            {
                total++;
            }
        }
        return total;
    }
}
