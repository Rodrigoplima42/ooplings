// Exercício 25: Coleção protegida
//
// A lista de alunos é private, mas quem está de fora consegue mudá-la mesmo
// assim. O private protege a variável, e não a lista para onde ela aponta.
//
// 1. VerAlunos() entrega a própria lista. Devolva uma cópia: new
//    List<string>(alunos).
// 2. O construtor guarda a lista que recebeu, e quem a criou ainda pode mexer
//    nela. Guarde uma cópia também ali.
//
// Saída esperada:
//   No começo: 2
//   Depois que mexeram de fora: 2

List<string> inscritos = ["Ana", "Bia"];
var turma = new Turma(inscritos);
Console.WriteLine($"No começo: {turma.VerAlunos().Count}");

inscritos.Add("um nome a mais");
turma.VerAlunos().Add("outro nome a mais");
Console.WriteLine($"Depois que mexeram de fora: {turma.VerAlunos().Count}");

class Turma
{
    private List<string> alunos;

    public Turma(List<string> alunos)
    {
        this.alunos = new List<string>(alunos);
    }

    public List<string> VerAlunos()
    {
        return new List<string>(alunos);
    }
}
