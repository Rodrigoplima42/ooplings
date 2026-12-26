// Exercício 14: Completar o método da mãe
//
// Trocar um método não obriga a começar do zero. A filha pode pedir o
// resultado da mãe e só acrescentar o que falta.
//
// 1. A mãe passou a usar orégano, mas a calabresa tem uma cópia antiga da
//    lista. Faça-a partir da lista da mãe.
// 2. Faça o mesmo na portuguesa, que leva a mais presunto e ovo.
//
// Saída esperada:
//   massa, molho, queijo, orégano
//   massa, molho, queijo, orégano, calabresa
//   massa, molho, queijo, orégano, presunto, ovo

Pizza[] pedidos = [new Pizza(), new Calabresa(), new Portuguesa()];
foreach (Pizza pizza in pedidos)
{
    Console.WriteLine(pizza.Ingredientes());
}

class Pizza
{
    public virtual string Ingredientes()
    {
        return "massa, molho, queijo, orégano";
    }
}

class Calabresa : Pizza
{
    public override string Ingredientes()
    {
        return base.Ingredientes() + ", calabresa";
    }
}

class Portuguesa : Pizza
{
    public override string Ingredientes()
    {
        return base.Ingredientes() + ", presunto, ovo";
    }
}
