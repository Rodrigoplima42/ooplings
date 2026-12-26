// Exercício 16: Classe abstrata
//
// Toda forma tem uma área, mas não existe uma conta que sirva para todas. Uma
// classe abstrata diz "toda filha precisa ter isto" sem fingir que sabe a
// resposta.
//
// 1. O triângulo ficou com a área 0, que era só um valor de mentira, e ninguém
//    avisou. Faça a classe Forma e o método Area() dela serem abstract.
// 2. Agora o C# cobra a área do triângulo. Escreva: lado vezes altura,
//    dividido por 2.
//
// Saída esperada:
//   quadrado: área 16
//   triângulo: área 6

Forma[] formas = [new Quadrado(4), new Triangulo(3, 4)];
foreach (Forma forma in formas)
{
    Console.WriteLine(forma.Descrever());
}

abstract class Forma
{
    private string nome;

    public Forma(string nome)
    {
        this.nome = nome;
    }

    public abstract int Area();

    public string Descrever()
    {
        return $"{nome}: área {Area()}";
    }
}

class Quadrado : Forma
{
    private int lado;

    public Quadrado(int lado) : base("quadrado")
    {
        this.lado = lado;
    }

    public override int Area()
    {
        return lado * lado;
    }
}

class Triangulo : Forma
{
    private int lado;
    private int altura;

    public Triangulo(int lado, int altura) : base("triângulo")
    {
        this.lado = lado;
        this.altura = altura;
    }

    public override int Area()
    {
        return lado * altura / 2;
    }
}
