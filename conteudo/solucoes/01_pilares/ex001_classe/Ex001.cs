// Exercício 1: Classe e objeto
//
// A classe é o molde, e cada objeto que sai dela guarda os próprios dados.
// Quem os guarda é o construtor, que roda quando o objeto é criado.
//
// 1. O construtor recebe o título e as páginas, mas não os guarda no objeto.
//    Conserte.
// 2. Crie um segundo livro, Vidas Secas, com 176 páginas, e mostre a
//    descrição dele.
//
// Saída esperada:
//   Dom Casmurro tem 256 páginas
//   Vidas Secas tem 176 páginas

var primeiro = new Livro("Dom Casmurro", 256);
Console.WriteLine(primeiro.Descrever());

var segundo = new Livro("Vidas Secas", 176);
Console.WriteLine(segundo.Descrever());

class Livro
{
    string titulo;
    int paginas;

    public Livro(string titulo, int paginas)
    {
        this.titulo = titulo;
        this.paginas = paginas;
    }

    public string Descrever()
    {
        return $"{titulo} tem {paginas} páginas";
    }
}
