// Exercício 28: Classe genérica
//
// Uma caixa funciona igual para qualquer coisa que se guarde nela. Em vez de
// uma classe para textos e outra para números, o tipo vira um parâmetro da
// classe.
//
// 1. O programa quer uma caixa de texto e outra de número. Faça a classe ser
//    Caixa<T> e use T no lugar de string.
//
// Saída esperada:
//   Na carta: feliz aniversário
//   Na idade: 30
//   Um ano depois: 31

var carta = new Caixa<string>("feliz aniversário");
Console.WriteLine($"Na carta: {carta.Abrir()}");

var idade = new Caixa<int>(30);
Console.WriteLine($"Na idade: {idade.Abrir()}");

idade.Trocar(idade.Abrir() + 1);
Console.WriteLine($"Um ano depois: {idade.Abrir()}");

class Caixa
{
    private string conteudo;

    public Caixa(string conteudo)
    {
        this.conteudo = conteudo;
    }

    public string Abrir()
    {
        return conteudo;
    }

    public void Trocar(string novo)
    {
        conteudo = novo;
    }
}
