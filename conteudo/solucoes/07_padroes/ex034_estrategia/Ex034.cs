// Exercício 34: Estratégia (Strategy)
//
// O carrinho precisa trocar de desconto com o programa rodando. Em vez de um
// if para cada promoção, ele guarda um objeto que sabe fazer a conta, e troca
// de objeto quando muda a promoção.
//
// 1. Guarde em Carrinho o desconto em uso, do tipo IDesconto. Ele começa como
//    Nenhum.
// 2. Usar troca o desconto, e Total devolve o preço depois de aplicá-lo.
//
// Saída esperada:
//   sem desconto: 100
//   metade: 50
//   menos quinze: 85

var carrinho = new Carrinho(100);
Console.WriteLine($"sem desconto: {carrinho.Total()}");

carrinho.Usar(new Metade());
Console.WriteLine($"metade: {carrinho.Total()}");

carrinho.Usar(new MenosQuinze());
Console.WriteLine($"menos quinze: {carrinho.Total()}");

interface IDesconto
{
    int Aplicar(int preco);
}

class Nenhum : IDesconto
{
    public int Aplicar(int preco)
    {
        return preco;
    }
}

class Metade : IDesconto
{
    public int Aplicar(int preco)
    {
        return preco / 2;
    }
}

class MenosQuinze : IDesconto
{
    public int Aplicar(int preco)
    {
        return preco - 15;
    }
}

class Carrinho
{
    private int preco;
    private IDesconto desconto = new Nenhum();

    public Carrinho(int preco)
    {
        this.preco = preco;
    }

    public void Usar(IDesconto novo)
    {
        desconto = novo;
    }

    public int Total()
    {
        return desconto.Aplicar(preco);
    }
}
