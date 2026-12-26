<?php
// Exercício 33: D: receber em vez de criar
//
// O D de SOLID diz que uma classe deve depender de uma promessa, e não de uma
// classe pronta. O Cadastro cria um Email por conta própria, e não há como
// fazê-lo avisar por SMS.
//
// 1. Escreva a interface Canal, com enviar(string $nome): void, e faça Email e
//    Sms a cumprirem.
// 2. O Cadastro recebe um Canal no construtor, em vez de criar um Email.
//
// Saída esperada:
//   e-mail para Ana
//   SMS para Davi

interface Canal
{
    public function enviar(string $nome): void;
}

class Cadastro
{
    public function __construct(private Canal $canal)
    {
    }

    public function inscrever(string $nome): void
    {
        $this->canal->enviar($nome);
    }
}

class Email implements Canal
{
    public function enviar(string $nome): void
    {
        echo "e-mail para $nome\n";
    }
}

class Sms implements Canal
{
    public function enviar(string $nome): void
    {
        echo "SMS para $nome\n";
    }
}

(new Cadastro(new Email()))->inscrever("Ana");
(new Cadastro(new Sms()))->inscrever("Davi");
