// Exercício 7: Dois nomes, um objeto
//
// A receita da festa parte da do almoço, mas mudar uma não pode mexer na
// outra.
//
// 1. Em festa = almoco nada é copiado: são dois nomes para o mesmo objeto.
//    Escreva Copiar(), que devolve uma receita nova com os mesmos dados, e
//    use-o.
//
// Saída esperada:
//   almoço: 4 porções
//   festa: 40 porções

var almoco = new Receita("almoço", 4);

var festa = almoco.Copiar();
festa.Nome = "festa";
festa.Porcoes = 20;
Dobrar(festa);

Console.WriteLine(almoco.Descrever());
Console.WriteLine(festa.Descrever());

void Dobrar(Receita receita)
{
    receita.Porcoes *= 2;
}

class Receita
{
    public string Nome { get; set; }
    public int Porcoes { get; set; }

    public Receita(string nome, int porcoes)
    {
        Nome = nome;
        Porcoes = porcoes;
    }

    public Receita Copiar()
    {
        return new Receita(Nome, Porcoes);
    }

    public string Descrever()
    {
        return $"{Nome}: {Porcoes} porções";
    }
}
