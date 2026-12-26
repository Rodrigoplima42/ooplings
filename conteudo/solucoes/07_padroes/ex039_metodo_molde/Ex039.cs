// Exercício 39: Método-molde (Template Method)
//
// Café e chá são feitos quase do mesmo jeito, e cada classe escreveu a receita
// inteira. A do chá esqueceu de servir. A receita deveria estar em um lugar
// só, com um espaço para o que muda.
//
// 1. Escreva Preparar() na mãe, com os três passos: ferver, o passo próprio da
//    bebida e servir. Sem virtual, nenhuma filha muda a ordem.
// 2. O passo próprio é um método abstrato, Meio(). As filhas escrevem só ele.
//
// Saída esperada:
//   café: ferver, coar, servir
//   chá: ferver, esperar, servir

Console.WriteLine($"café: {new Cafe().Preparar()}");
Console.WriteLine($"chá: {new Cha().Preparar()}");

abstract class Bebida
{
    public string Preparar()
    {
        return $"ferver, {Meio()}, servir";
    }

    protected abstract string Meio();
}

class Cafe : Bebida
{
    protected override string Meio()
    {
        return "coar";
    }
}

class Cha : Bebida
{
    protected override string Meio()
    {
        return "esperar";
    }
}
