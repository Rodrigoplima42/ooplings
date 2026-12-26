// Exercício 11: Objeto imutável
//
// Um objeto imutável nunca muda depois de criado. No lugar de alterar o valor,
// um método devolve outro objeto, e quem tinha o antigo não leva susto.
//
// 1. Somar tenta mudar o próprio objeto, e o record não deixa. Devolva um
//    Dinheiro novo.
//
// Saída esperada:
//   Salário: 100
//   Com bônus: 150
//   Com desconto: 120

var salario = new Dinheiro(100);
var comBonus = salario.Somar(50);
Console.WriteLine($"Salário: {salario.Reais}");
Console.WriteLine($"Com bônus: {comBonus.Reais}");
Console.WriteLine($"Com desconto: {comBonus.Tirar(30).Reais}");

record Dinheiro(int Reais)
{
    public Dinheiro Somar(int valor)
    {
        return this with { Reais = Reais + valor };
    }

    public Dinheiro Tirar(int valor)
    {
        return this with { Reais = Reais - valor };
    }
}
