// Exercício 8: Igualdade
//
// Dois objetos com os mesmos dados são iguais? Quem decide é a classe.
// Enquanto ela não diz nada, cada objeto só é igual a ele mesmo.
//
// 1. Escreva Equals: dois pontos são iguais quando X e Y são iguais.
// 2. Escreva GetHashCode com HashCode.Combine(X, Y). O Distinct precisa dele
//    para perceber que dois pontos são o mesmo.
//
// Saída esperada:
//   a e b: mesmo lugar
//   a e c: lugares diferentes
//   Lugares na lista: 2

var a = new Ponto(2, 3);
var b = new Ponto(2, 3);
var c = new Ponto(5, 1);

Console.WriteLine("a e b: " + (a.Equals(b) ? "mesmo lugar" : "lugares diferentes"));
Console.WriteLine("a e c: " + (a.Equals(c) ? "mesmo lugar" : "lugares diferentes"));
Ponto[] lista = [a, b, c];
Console.WriteLine($"Lugares na lista: {lista.Distinct().Count()}");

class Ponto
{
    private int x;
    private int y;

    public Ponto(int x, int y)
    {
        this.x = x;
        this.y = y;
    }

    public override bool Equals(object? outro)
    {
        return outro is Ponto ponto && x == ponto.x && y == ponto.y;
    }

    public override int GetHashCode()
    {
        return HashCode.Combine(x, y);
    }
}
