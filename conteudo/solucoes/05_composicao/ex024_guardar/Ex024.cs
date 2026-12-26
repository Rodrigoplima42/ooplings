// Exercício 24: Guardar em vez de herdar
//
// Esta lista deveria contar tudo o que entra nela, mas conta demais. O
// adicionarTodos da mãe chama o adicionar, que a filha trocou, e cada item é
// contado duas vezes. Quem herda depende até do que a mãe faz por dentro.
//
// 1. Faça ListaContada deixar de herdar de Lista e guardar uma dentro de si.
// 2. Os métodos dela repassam o pedido para essa lista. Escreva também
//    Tamanho(), que antes vinha da mãe.
//
// Saída esperada:
//   Na lista: 4
//   Contados: 4

var lista = new ListaContada();
lista.Adicionar("pão");
lista.AdicionarTodos(["leite", "café", "ovos"]);

Console.WriteLine($"Na lista: {lista.Tamanho()}");
Console.WriteLine($"Contados: {lista.Contados()}");

class Lista
{
    private List<string> itens = [];

    public virtual void Adicionar(string item)
    {
        itens.Add(item);
    }

    public virtual void AdicionarTodos(List<string> novos)
    {
        foreach (string item in novos)
        {
            Adicionar(item);
        }
    }

    public int Tamanho()
    {
        return itens.Count;
    }
}

class ListaContada
{
    private Lista lista = new Lista();
    private int contados = 0;

    public void Adicionar(string item)
    {
        contados++;
        lista.Adicionar(item);
    }

    public void AdicionarTodos(List<string> novos)
    {
        contados += novos.Count;
        lista.AdicionarTodos(novos);
    }

    public int Tamanho()
    {
        return lista.Tamanho();
    }

    public int Contados()
    {
        return contados;
    }
}
