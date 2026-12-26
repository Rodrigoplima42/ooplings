// Exercício 6: Membro da classe
//
// Cada pedido tem o próprio número, mas a contagem de quantos já foram feitos
// é uma só. Ela não é de nenhum pedido: é da classe.
//
// 1. Todo pedido sai com o número 1, porque cada um tem a sua contagem. Faça a
//    contagem ser da classe.
// 2. Escreva quantos(), também da classe, que devolve a contagem, e mostre-a
//    no fim do programa.
//
// Saída esperada:
//   Pedido 1: pão
//   Pedido 2: leite
//   Pedido 3: café
//   Pedidos feitos: 3

Console.WriteLine(new Pedido("pão").Descrever());
Console.WriteLine(new Pedido("leite").Descrever());
Console.WriteLine(new Pedido("café").Descrever());
Console.WriteLine($"Pedidos feitos: {Pedido.Quantos()}");

class Pedido
{
    private static int criados = 0;
    private int numero;
    private string produto;

    public Pedido(string produto)
    {
        criados++;
        numero = criados;
        this.produto = produto;
    }

    public static int Quantos()
    {
        return criados;
    }

    public string Descrever()
    {
        return $"Pedido {numero}: {produto}";
    }
}
