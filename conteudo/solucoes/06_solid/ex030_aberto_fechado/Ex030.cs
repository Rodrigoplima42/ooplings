// Exercício 30: O: aberto e fechado
//
// O O de SOLID diz que o programa deve aceitar coisas novas sem que se mexa no
// que já funciona. Chegou a entrega por drone, e a conta do frete, cheia de
// if, não sabe o que fazer com ela.
//
// 1. Ponha Frete(int peso) na interface IEntrega e passe a conta de cada uma
//    para a própria classe.
// 2. O frete do drone é 3 vezes o peso.
// 3. A função Calcular agora só pergunta à entrega.
//
// Saída esperada:
//   Correio: 18
//   Moto: 15
//   Drone: 12

Console.WriteLine($"Correio: {Calcular(new Correio(), 4)}");
Console.WriteLine($"Moto: {Calcular(new Moto(), 4)}");
Console.WriteLine($"Drone: {Calcular(new Drone(), 4)}");

int Calcular(IEntrega entrega, int peso)
{
    return entrega.Frete(peso);
}

interface IEntrega
{
    int Frete(int peso);
}

class Correio : IEntrega
{
    public int Frete(int peso)
    {
        return 10 + 2 * peso;
    }
}

class Moto : IEntrega
{
    public int Frete(int peso)
    {
        return 15;
    }
}

class Drone : IEntrega
{
    public int Frete(int peso)
    {
        return 3 * peso;
    }
}
