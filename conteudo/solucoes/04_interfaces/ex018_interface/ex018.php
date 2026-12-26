<?php
// Exercício 18: Interface
//
// Um e-mail e um SMS não têm nada em comum, a não ser saber enviar um aviso.
// Uma interface é esse combinado: diz o que a classe sabe fazer, e não como.
//
// 1. A função avisar aceita qualquer Avisador, mas Sms não prometeu ser um.
//    Faça-o implementar a interface.
// 2. O combinado pede um método enviar. Acerte o nome no Sms.
//
// Saída esperada:
//   e-mail para ana@exemplo.com: reunião às 9h
//   SMS para 5555-0101: reunião às 9h

interface Avisador
{
    public function enviar(string $texto): string;
}

class Email implements Avisador
{
    public function __construct(private string $endereco)
    {
    }

    public function enviar(string $texto): string
    {
        return "e-mail para $this->endereco: $texto";
    }
}

class Sms implements Avisador
{
    public function __construct(private string $numero)
    {
    }

    public function enviar(string $texto): string
    {
        return "SMS para $this->numero: $texto";
    }
}

function avisar(Avisador $avisador): void
{
    echo $avisador->enviar("reunião às 9h"), "\n";
}

avisar(new Email("ana@exemplo.com"));
avisar(new Sms("5555-0101"));
