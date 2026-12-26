// Exercício 3: Polimorfismo
//
// O laço não sabe qual animal está na lista: só pede o som. Cada classe
// responde do seu jeito, e a que não tem um som próprio usa o da mãe.
//
// 1. O gato deveria miar, mas responde com o silêncio da mãe. Conserte sem
//    mexer no laço.
// 2. Escreva também o som do cão, que é "au au".
//
// Saída esperada:
//   Mia: miau
//   Rex: au au
//   Nemo: (silêncio)

Animal[] animais = [new Gato("Mia"), new Cao("Rex"), new Peixe("Nemo")];
foreach (Animal animal in animais)
{
    Console.WriteLine($"{animal.Nome}: {animal.Som()}");
}

class Animal
{
    public string Nome { get; }

    public Animal(string nome)
    {
        Nome = nome;
    }

    public virtual string Som()
    {
        return "(silêncio)";
    }
}

class Gato : Animal
{
    public Gato(string nome) : base(nome) { }

    public override string Som()
    {
        return "miau";
    }
}

class Cao : Animal
{
    public Cao(string nome) : base(nome) { }

    public override string Som()
    {
        return "au au";
    }
}

class Peixe : Animal
{
    public Peixe(string nome) : base(nome) { }
}
