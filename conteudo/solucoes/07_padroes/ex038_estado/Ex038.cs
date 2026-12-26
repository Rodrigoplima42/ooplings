// Exercício 38: Estado (State)
//
// A mesma catraca responde diferente se está travada ou livre. Cada situação
// vira uma classe, e a catraca repassa o pedido para a situação em que está.
//
// 1. Faça Moeda() e Empurrar() da Catraca repassarem o pedido ao estado,
//    entregando a própria catraca: this.
// 2. Quem empurra uma catraca livre passa, e ela trava de novo. Falta isso em
//    Livre.
//
// Saída esperada:
//   empurrar: travada
//   moeda: liberou
//   moeda: já estava livre
//   empurrar: passou
//   empurrar: travada

var catraca = new Catraca();
Console.WriteLine($"empurrar: {catraca.Empurrar()}");
Console.WriteLine($"moeda: {catraca.Moeda()}");
Console.WriteLine($"moeda: {catraca.Moeda()}");
Console.WriteLine($"empurrar: {catraca.Empurrar()}");
Console.WriteLine($"empurrar: {catraca.Empurrar()}");

interface IEstado
{
    string Moeda(Catraca catraca);
    string Empurrar(Catraca catraca);
}

class Travada : IEstado
{
    public string Moeda(Catraca catraca)
    {
        catraca.Mudar(new Livre());
        return "liberou";
    }

    public string Empurrar(Catraca catraca)
    {
        return "travada";
    }
}

class Livre : IEstado
{
    public string Moeda(Catraca catraca)
    {
        return "já estava livre";
    }

    public string Empurrar(Catraca catraca)
    {
        catraca.Mudar(new Travada());
        return "passou";
    }
}

class Catraca
{
    private IEstado estado = new Travada();

    public void Mudar(IEstado novo)
    {
        estado = novo;
    }

    public string Moeda()
    {
        return estado.Moeda(this);
    }

    public string Empurrar()
    {
        return estado.Empurrar(this);
    }
}
