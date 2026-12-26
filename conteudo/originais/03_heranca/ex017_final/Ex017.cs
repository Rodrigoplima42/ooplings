// Exercício 17: Proibir a troca
//
// Nem tudo deve poder ser trocado. A nota de uma prova sai dos acertos, e
// nenhuma filha de Prova deveria conseguir mudar isso.
//
// 1. A prova de matemática trocou a conta e dá sempre 10. Proíba isso: ponha
//    sealed no Nota() de Prova, antes do override.
// 2. Agora o C# recusa a prova de matemática. Apague a troca.
//
// Saída esperada:
//   Trabalho: 7
//   Prova: 6
//   Prova de matemática: 3

Console.WriteLine($"Trabalho: {new Trabalho().Nota()}");
Console.WriteLine($"Prova: {new Prova(6).Nota()}");
Console.WriteLine($"Prova de matemática: {new ProvaDeMatematica(3).Nota()}");

abstract class Avaliacao
{
    public abstract int Nota();
}

class Trabalho : Avaliacao
{
    public override int Nota()
    {
        return 7;
    }
}

class Prova : Avaliacao
{
    private int acertos;

    public Prova(int acertos)
    {
        this.acertos = acertos;
    }

    public override int Nota()
    {
        return acertos;
    }
}

class ProvaDeMatematica : Prova
{
    public ProvaDeMatematica(int acertos) : base(acertos) { }

    public override int Nota()
    {
        return 10;
    }
}
