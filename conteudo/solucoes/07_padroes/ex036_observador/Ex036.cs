// Exercício 36: Observador (Observer)
//
// Quando sai um vídeo, o canal avisa quem se inscreveu. Ele não sabe quem são
// nem quantos: só guarda uma lista de quem quer ser avisado.
//
// 1. Guarde em Canal uma lista de IInscrito.
// 2. Inscrever acrescenta um à lista, e Publicar chama Avisar em cada um.
//
// Saída esperada:
//   Ana viu: Bolo
//   Ana viu: Pão
//   Davi viu: Pão

var canal = new Canal();
canal.Inscrever(new Pessoa("Ana"));
canal.Publicar("Bolo");

canal.Inscrever(new Pessoa("Davi"));
canal.Publicar("Pão");

interface IInscrito
{
    void Avisar(string video);
}

class Pessoa : IInscrito
{
    private string nome;

    public Pessoa(string nome)
    {
        this.nome = nome;
    }

    public void Avisar(string video)
    {
        Console.WriteLine($"{nome} viu: {video}");
    }
}

class Canal
{
    private List<IInscrito> inscritos = [];

    public void Inscrever(IInscrito novo)
    {
        inscritos.Add(novo);
    }

    public void Publicar(string video)
    {
        foreach (IInscrito inscrito in inscritos)
        {
            inscrito.Avisar(video);
        }
    }
}
