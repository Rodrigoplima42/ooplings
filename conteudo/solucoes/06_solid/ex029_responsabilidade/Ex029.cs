// Exercício 29: S: uma responsabilidade
//
// O S de SOLID diz que uma classe deve ter um só motivo para mudar. Pedido tem
// dois: a conta e o texto do recibo. No meio do texto, alguém refez a conta e
// esqueceu o desconto.
//
// 1. Escreva uma classe Recibo, que recebe um Pedido no construtor e tem um
//    método Texto(). A conta ela não faz: pergunta ao pedido.
// 2. Apague Recibo() de Pedido e use new Recibo(pedido).Texto() no programa.
//
// Saída esperada:
//   Cobrar: 90
//   Recibo: 3 itens, 90 reais

var pedido = new Pedido([40, 35, 25]);
Console.WriteLine($"Cobrar: {pedido.Total()}");
Console.WriteLine(new Recibo(pedido).Texto());

class Pedido
{
    private List<int> precos;

    public Pedido(List<int> precos)
    {
        this.precos = precos;
    }

    public int Quantidade()
    {
        return precos.Count;
    }

    public int Total()
    {
        int soma = 0;
        foreach (int preco in precos)
        {
            soma += preco;
        }
        return soma >= 100 ? soma - 10 : soma;
    }
}

class Recibo
{
    private Pedido pedido;

    public Recibo(Pedido pedido)
    {
        this.pedido = pedido;
    }

    public string Texto()
    {
        int itens = pedido.Quantidade();
        return $"Recibo: {itens} itens, {pedido.Total()} reais";
    }
}
