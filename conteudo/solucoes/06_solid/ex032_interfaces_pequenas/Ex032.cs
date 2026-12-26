// Exercício 32: I: interfaces pequenas
//
// O I de SOLID diz que ninguém deve ser obrigado a prometer o que não faz. A
// impressora simples só imprime, mas a interface Maquina exige que ela também
// digitalize.
//
// 1. Divida IMaquina em duas interfaces: IImpressora, com Imprimir(), e
//    IDigitalizadora, com Digitalizar().
// 2. Simples cumpre só a primeira. Completa cumpre as duas.
//
// Saída esperada:
//   simples: imprimiu
//   completa: imprimiu
//   completa: digitalizou

var simples = new Simples();
var completa = new Completa();

Console.WriteLine($"simples: {simples.Imprimir()}");
Console.WriteLine($"completa: {completa.Imprimir()}");
Console.WriteLine($"completa: {completa.Digitalizar()}");

interface IImpressora
{
    string Imprimir();
}

interface IDigitalizadora
{
    string Digitalizar();
}

class Simples : IImpressora
{
    public string Imprimir()
    {
        return "imprimiu";
    }
}

class Completa : IImpressora, IDigitalizadora
{
    public string Imprimir()
    {
        return "imprimiu";
    }

    public string Digitalizar()
    {
        return "digitalizou";
    }
}
