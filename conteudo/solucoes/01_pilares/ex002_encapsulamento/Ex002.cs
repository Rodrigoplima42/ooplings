// Exercício 2: Encapsulamento
//
// Todos podem ler o Saldo, mas o set é private: só o código da própria conta
// o muda. Quem está de fora pede por um método, e a conta decide se aceita.
//
// 1. O programa tenta somar 50 direto no saldo. Troque por um depósito.
// 2. O saque aceita qualquer valor. Se for maior que o saldo, a conta deve
//    devolver false e não mexer em nada.
//
// Saída esperada:
//   Saldo: 150
//   Saque de 500: recusado
//   Saque de 30: feito
//   Saldo: 120

var conta = new Conta(100);
conta.Depositar(50);
Console.WriteLine($"Saldo: {conta.Saldo}");

Console.WriteLine("Saque de 500: " + (conta.Sacar(500) ? "feito" : "recusado"));
Console.WriteLine("Saque de 30: " + (conta.Sacar(30) ? "feito" : "recusado"));
Console.WriteLine($"Saldo: {conta.Saldo}");

class Conta
{
    public int Saldo { get; private set; }

    public Conta(int inicial)
    {
        Saldo = inicial;
    }

    public void Depositar(int valor)
    {
        if (valor > 0)
        {
            Saldo += valor;
        }
    }

    public bool Sacar(int valor)
    {
        if (valor > Saldo)
        {
            return false;
        }
        Saldo -= valor;
        return true;
    }
}
