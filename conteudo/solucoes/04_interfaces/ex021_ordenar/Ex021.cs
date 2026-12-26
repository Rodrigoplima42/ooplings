// Exercício 21: Ordenar objetos
//
// Para ordenar números, basta saber qual é o menor. Para ordenar corredores, a
// classe precisa dizer o que vem antes: aqui, o menor tempo.
//
// 1. Faça Corredor implementar IComparable<Corredor>.
// 2. Escreva CompareTo(Corredor? outro), que compara o tempo deste com o do
//    outro.
//
// Saída esperada:
//   Bia: 52s
//   Davi: 58s
//   Ana: 61s

Corredor[] chegada = [new Corredor("Ana", 61), new Corredor("Bia", 52), new Corredor("Davi", 58)];
Array.Sort(chegada);
foreach (Corredor corredor in chegada)
{
    Console.WriteLine(corredor.Descrever());
}

class Corredor : IComparable<Corredor>
{
    private string nome;
    private int tempo;

    public Corredor(string nome, int tempo)
    {
        this.nome = nome;
        this.tempo = tempo;
    }

    public int CompareTo(Corredor? outro)
    {
        return tempo.CompareTo(outro?.tempo);
    }

    public string Descrever()
    {
        return $"{nome}: {tempo}s";
    }
}
