// Exercício 19: Várias interfaces
//
// Uma classe pode cumprir mais de um combinado. O pato nada como o peixe, mas
// também voa.
//
// 1. O pato só prometeu nadar. Faça-o prometer também voar.
// 2. Escreva o Voar dele, que devolve "o pato voa".
//
// Saída esperada:
//   o peixe nada e chega à margem
//   o pato nada e chega à margem
//   o pato voa e passa pelo muro

var pato = new Pato();
AtravessarLago(new Peixe());
AtravessarLago(pato);
PularMuro(pato);

void AtravessarLago(INadador nadador)
{
    Console.WriteLine($"{nadador.Nadar()} e chega à margem");
}

void PularMuro(IVoador voador)
{
    Console.WriteLine($"{voador.Voar()} e passa pelo muro");
}

interface INadador
{
    string Nadar();
}

interface IVoador
{
    string Voar();
}

class Peixe : INadador
{
    public string Nadar()
    {
        return "o peixe nada";
    }
}

class Pato : INadador, IVoador
{
    public string Nadar()
    {
        return "o pato nada";
    }

    public string Voar()
    {
        return "o pato voa";
    }
}
