<?php
// Exercício 4: Valores padrão
//
// Nem todo mundo quer escolher tudo. Um objeto pode nascer com valores padrão
// no lugar do que não foi informado.
//
// 1. Sem o açúcar, o café deve vir com 0.
// 2. Sem nada, deve ser um café médio com 0 de açúcar. Não é preciso outro
//    construtor.
//
// Saída esperada:
//   café grande com 2 de açúcar
//   café pequeno com 0 de açúcar
//   café médio com 0 de açúcar

class Cafe
{
    private string $tamanho;
    private int $acucar;

    public function __construct(string $tamanho = "médio", int $acucar = 0)
    {
        $this->tamanho = $tamanho;
        $this->acucar = $acucar;
    }

    public function descrever(): string
    {
        return "café $this->tamanho com $this->acucar de açúcar";
    }
}

echo (new Cafe("grande", 2))->descrever(), "\n";
echo (new Cafe("pequeno"))->descrever(), "\n";
echo (new Cafe())->descrever(), "\n";
