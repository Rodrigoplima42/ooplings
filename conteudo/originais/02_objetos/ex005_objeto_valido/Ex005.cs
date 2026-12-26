// Exercício 5: Objeto sempre válido
//
// Um horário às 30h não existe. Se a classe nunca deixar um objeto assim
// nascer nem aparecer depois, ninguém mais precisa conferir.
//
// 1. O construtor deve recusar o que não estiver entre 0 e 23, lançando um
//    erro com a mensagem "não existe a hora " e o número. Use
//    ArgumentException.
// 2. Ao adiantar, depois das 23h vem a 0h de novo.
//
// Saída esperada:
//   14h
//   recusado: não existe a hora 30
//   3h

Console.WriteLine(new Horario(14).Descrever());

try
{
    Console.WriteLine(new Horario(30).Descrever());
}
catch (ArgumentException erro)
{
    Console.WriteLine("recusado: " + erro.Message);
}

var voo = new Horario(22);
voo.Adiantar(5);
Console.WriteLine(voo.Descrever());

class Horario
{
    private int hora;

    public Horario(int hora)
    {
        // TODO: recuse uma hora que não existe
        this.hora = hora;
    }

    public void Adiantar(int horas)
    {
        hora = hora + horas;
    }

    public string Descrever()
    {
        return $"{hora}h";
    }
}
