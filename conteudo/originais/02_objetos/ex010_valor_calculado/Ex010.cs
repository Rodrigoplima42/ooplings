// Exercício 10: Valor calculado
//
// A área depende da largura e da altura. Se ela for guardada, vai ficar velha
// assim que uma das duas mudar.
//
// 1. A sala foi alargada, mas a área continua a de antes. Faça Area ser
//    calculada na hora, em vez de guardada. O programa continua lendo
//    sala.Area, sem parênteses.
//
// Saída esperada:
//   Área: 12
//   Depois de alargar: 18

var sala = new Sala(4, 3);
Console.WriteLine($"Área: {sala.Area}");

sala.Alargar(2);
Console.WriteLine($"Depois de alargar: {sala.Area}");

class Sala
{
    private int largura;
    private int altura;

    public int Area { get; }

    public Sala(int largura, int altura)
    {
        this.largura = largura;
        this.altura = altura;
        Area = largura * altura;
    }

    public void Alargar(int metros)
    {
        largura += metros;
    }
}
