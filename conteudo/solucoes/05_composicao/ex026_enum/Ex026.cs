// Exercício 26: Enum com comportamento
//
// Um copo só pode ser pequeno, médio ou grande. Um enum é um tipo com uma
// lista fechada de valores, e o que cada valor sabe fica junto dele.
//
// 1. O preço esqueceu um dos tamanhos, e o C# percebeu. O grande custa 9.
// 2. Um enum do C# não tem métodos. Escreva ao lado de Preco outro método de
//    extensão, TemBrinde, que só é verdade para o grande.
//
// Saída esperada:
//   pequeno: 5
//   médio: 7
//   grande: 9
//   brinde no pequeno: não
//   brinde no grande: sim

Console.WriteLine($"pequeno: {Tamanho.Pequeno.Preco()}");
Console.WriteLine($"médio: {Tamanho.Medio.Preco()}");
Console.WriteLine($"grande: {Tamanho.Grande.Preco()}");

Console.WriteLine("brinde no pequeno: " + (Tamanho.Pequeno.TemBrinde() ? "sim" : "não"));
Console.WriteLine("brinde no grande: " + (Tamanho.Grande.TemBrinde() ? "sim" : "não"));

enum Tamanho { Pequeno, Medio, Grande }

static class RegrasDoTamanho
{
    public static int Preco(this Tamanho tamanho)
    {
        return tamanho switch
        {
            Tamanho.Pequeno => 5,
            Tamanho.Medio => 7,
            Tamanho.Grande => 9,
        };
    }

    public static bool TemBrinde(this Tamanho tamanho)
    {
        return tamanho == Tamanho.Grande;
    }
}
