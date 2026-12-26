// Exercício 37: Decorador (Decorator)
//
// Café com leite, com chocolate, com os dois: uma classe para cada mistura
// seria um exagero. O decorador embrulha uma bebida e também é uma bebida,
// então dá para embrulhar de novo.
//
// 1. ComLeite já está pronta e serve de modelo. ComChocolate esqueceu a bebida
//    que recebeu.
// 2. Faça os dois métodos dela partirem do que a bebida de dentro responde. O
//    chocolate acrescenta 3 ao preço.
//
// Saída esperada:
//   café: 5
//   café + leite: 7
//   café + leite + chocolate: 10

Mostrar(new Cafe());
Mostrar(new ComLeite(new Cafe()));
Mostrar(new ComChocolate(new ComLeite(new Cafe())));

void Mostrar(IBebida bebida)
{
    Console.WriteLine($"{bebida.Nome()}: {bebida.Preco()}");
}

interface IBebida
{
    string Nome();
    int Preco();
}

class Cafe : IBebida
{
    public string Nome()
    {
        return "café";
    }

    public int Preco()
    {
        return 5;
    }
}

class ComLeite : IBebida
{
    private IBebida bebida;

    public ComLeite(IBebida bebida)
    {
        this.bebida = bebida;
    }

    public string Nome()
    {
        return bebida.Nome() + " + leite";
    }

    public int Preco()
    {
        return bebida.Preco() + 2;
    }
}

class ComChocolate : IBebida
{
    private IBebida bebida;

    public ComChocolate(IBebida bebida)
    {
        this.bebida = bebida;
    }

    public string Nome()
    {
        return bebida.Nome() + " + chocolate";
    }

    public int Preco()
    {
        return bebida.Preco() + 3;
    }
}
