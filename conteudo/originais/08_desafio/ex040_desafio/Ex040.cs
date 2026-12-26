// Exercício 40: Desafio: a biblioteca
//
// O programa já usa uma biblioteca que ainda não existe. Escreva as classes
// que faltam, com o que você viu até aqui.
//
// 1. Item é abstrata. Guarda, em private, o título e se está emprestado, e tem
//    Prazo(), que cada filha responde: Livro, 14 dias, e Filme, 3.
// 2. Emprestar() de Item marca o item e devolve o prazo. Se já estiver
//    emprestado, lança InvalidOperationException: "já está emprestado".
// 3. Biblioteca guarda os itens. Seu Emprestar(titulo) acha o item e o
//    empresta. Se não há, lança InvalidOperationException: "não existe aqui".
// 4. Livres() diz quantos não estão emprestados.
//
// Saída esperada:
//   O Cortiço: 14 dias
//   Central do Brasil: 3 dias
//   O Cortiço: já está emprestado
//   Dom Casmurro: não existe aqui
//   Livres: 1

var biblioteca = new Biblioteca();
biblioteca.Guardar(new Livro("O Cortiço"));
biblioteca.Guardar(new Livro("Iracema"));
biblioteca.Guardar(new Filme("Central do Brasil"));

Pedir("O Cortiço");
Pedir("Central do Brasil");
Pedir("O Cortiço");
Pedir("Dom Casmurro");
Console.WriteLine($"Livres: {biblioteca.Livres()}");

void Pedir(string titulo)
{
    try
    {
        Console.WriteLine($"{titulo}: {biblioteca.Emprestar(titulo)} dias");
    }
    catch (InvalidOperationException erro)
    {
        Console.WriteLine($"{titulo}: {erro.Message}");
    }
}

// TODO: Item, Livro, Filme e Biblioteca
