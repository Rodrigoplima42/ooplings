// Exercício 27: O fim do objeto
//
// O que foi aberto precisa ser fechado, mesmo quando algo dá errado no meio.
// Aqui, o erro pula a linha que fecharia o arquivo.
//
// 1. Faça Arquivo implementar IDisposable e troque o nome de Fechar() para
//    Dispose().
// 2. Em Processar, ponha using antes de var arquivo. O C# o fecha na saída, e
//    a linha que o fechava pode sair.
//
// Saída esperada:
//   abriu
//   lendo
//   fechou
//   erro: o arquivo está vazio

try
{
    Processar();
}
catch (InvalidOperationException erro)
{
    Console.WriteLine($"erro: {erro.Message}");
}

void Processar()
{
    var arquivo = new Arquivo();
    arquivo.Ler();
    arquivo.Fechar();
}

class Arquivo
{
    public Arquivo()
    {
        Console.WriteLine("abriu");
    }

    public void Ler()
    {
        Console.WriteLine("lendo");
        throw new InvalidOperationException("o arquivo está vazio");
    }

    public void Fechar()
    {
        Console.WriteLine("fechou");
    }
}
