// Exercício 18: Interface
//
// Um e-mail e um SMS não têm nada em comum, a não ser saber enviar um aviso.
// Uma interface é esse combinado: diz o que a classe sabe fazer, e não como.
//
// 1. A função Avisar aceita qualquer IAvisador, mas Sms não prometeu ser um.
//    Faça-o implementar a interface.
// 2. O combinado pede um método Enviar. Acerte o nome no Sms.
//
// Saída esperada:
//   e-mail para ana@exemplo.com: reunião às 9h
//   SMS para 5555-0101: reunião às 9h

Avisar(new Email("ana@exemplo.com"));
Avisar(new Sms("5555-0101"));

void Avisar(IAvisador avisador)
{
    Console.WriteLine(avisador.Enviar("reunião às 9h"));
}

interface IAvisador
{
    string Enviar(string texto);
}

class Email : IAvisador
{
    private string endereco;

    public Email(string endereco)
    {
        this.endereco = endereco;
    }

    public string Enviar(string texto)
    {
        return $"e-mail para {endereco}: {texto}";
    }
}

class Sms : IAvisador
{
    private string numero;

    public Sms(string numero)
    {
        this.numero = numero;
    }

    public string Enviar(string texto)
    {
        return $"SMS para {numero}: {texto}";
    }
}
