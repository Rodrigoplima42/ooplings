// Exercício 12: Herança
//
// Um mago é um personagem, com algo a mais. Ao herdar, a filha recebe tudo o
// que a mãe tem e só escreve a diferença.
//
// 1. O mago não sabe perder vida nem dizer como está, embora Personagem saiba.
//    Faça Mago herdar de Personagem.
// 2. Escreva no mago o que é só dele: curar, que soma 3 à vida.
//
// Saída esperada:
//   Vida: 6
//   Vida: 9

var mago = new Mago();
mago.Receber(4);
Console.WriteLine(mago.Estado());

mago.Curar();
Console.WriteLine(mago.Estado());

class Personagem
{
    public int Vida = 10;

    public void Receber(int dano)
    {
        Vida -= dano;
    }

    public string Estado()
    {
        return $"Vida: {Vida}";
    }
}

class Mago : Personagem
{
    public void Curar()
    {
        Vida += 3;
    }
}
