// Exercício 23: Composição
//
// Um avião não é um motor: ele tem motores, e mais de um. Quando a frase certa
// é "tem", o caminho não é herdar, e sim guardar um objeto dentro do outro.
//
// 1. Faça Aviao deixar de herdar de Motor e guardar dois motores, o esquerdo e
//    o direito.
// 2. Ao ligar o avião, os dois motores ligam. A força dele é a soma das duas.
//
// Saída esperada:
//   Força parado: 0
//   Força ligado: 200

var aviao = new Aviao();
Console.WriteLine($"Força parado: {aviao.Forca()}");

aviao.Ligar();
Console.WriteLine($"Força ligado: {aviao.Forca()}");

class Motor
{
    private bool ligado = false;

    public void Ligar()
    {
        ligado = true;
    }

    public int Forca()
    {
        return ligado ? 100 : 0;
    }
}

class Aviao
{
    private Motor esquerdo = new Motor();
    private Motor direito = new Motor();

    public void Ligar()
    {
        esquerdo.Ligar();
        direito.Ligar();
    }

    public int Forca()
    {
        return esquerdo.Forca() + direito.Forca();
    }
}
