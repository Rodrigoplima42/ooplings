// Exercício 33: D: receber em vez de criar
//
// O D de SOLID diz que uma classe deve depender de uma promessa, e não de uma
// classe pronta. O Cadastro cria um Email por conta própria, e não há como
// fazê-lo avisar por SMS.
//
// 1. Escreva a interface ICanal, com void Enviar(string nome), e faça Email e
//    Sms a cumprirem.
// 2. O Cadastro recebe um ICanal no construtor, em vez de criar um Email.
//
// Saída esperada:
//   e-mail para Ana
//   SMS para Davi

new Cadastro(new Email()).Inscrever("Ana");
new Cadastro(new Sms()).Inscrever("Davi");

interface ICanal
{
    void Enviar(string nome);
}

class Cadastro
{
    private ICanal canal;

    public Cadastro(ICanal canal)
    {
        this.canal = canal;
    }

    public void Inscrever(string nome)
    {
        canal.Enviar(nome);
    }
}

class Email : ICanal
{
    public void Enviar(string nome)
    {
        Console.WriteLine($"e-mail para {nome}");
    }
}

class Sms : ICanal
{
    public void Enviar(string nome)
    {
        Console.WriteLine($"SMS para {nome}");
    }
}
