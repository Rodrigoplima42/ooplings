// Exercício 15: Entre private e public
//
// A conta especial pode ficar devendo até o limite. Para isso, ela precisa
// mexer no saldo, que hoje é só da mãe.
//
// 1. Abra o saldo para as filhas de Conta, mas sem usar public.
//
// Saída esperada:
//   Comum, saque de 150: recusado
//   Especial, saque de 150: feito
//   Saldo da especial: -50

var comum = new Conta(100);
Console.WriteLine("Comum, saque de 150: " + (comum.Sacar(150) ? "feito" : "recusado"));

var especial = new ContaEspecial(100, 200);
Console.WriteLine("Especial, saque de 150: " + (especial.Sacar(150) ? "feito" : "recusado"));
Console.WriteLine($"Saldo da especial: {especial.VerSaldo()}");

class Conta
{
    protected int saldo;

    public Conta(int saldo)
    {
        this.saldo = saldo;
    }

    public int VerSaldo()
    {
        return saldo;
    }

    public virtual bool Sacar(int valor)
    {
        if (valor > saldo)
        {
            return false;
        }
        saldo -= valor;
        return true;
    }
}

class ContaEspecial : Conta
{
    private int limite;

    public ContaEspecial(int saldo, int limite) : base(saldo)
    {
        this.limite = limite;
    }

    public override bool Sacar(int valor)
    {
        if (valor > saldo + limite)
        {
            return false;
        }
        saldo -= valor;
        return true;
    }
}
