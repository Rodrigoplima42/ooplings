<?php
// Exercício 37: Decorador (Decorator)
//
// Café com leite, com chocolate, com os dois: uma classe para cada mistura
// seria um exagero. O decorador embrulha uma bebida e também é uma bebida,
// então dá para embrulhar de novo.
//
// 1. ComLeite já está pronta e serve de modelo. ComChocolate esqueceu a bebida
//    que recebeu.
// 2. Faça os dois métodos dela partirem do que a bebida de dentro responde. O
//    chocolate acrescenta 3 ao preço.
//
// Saída esperada:
//   café: 5
//   café + leite: 7
//   café + leite + chocolate: 10

interface Bebida
{
    public function nome(): string;
    public function preco(): int;
}

class Cafe implements Bebida
{
    public function nome(): string
    {
        return "café";
    }

    public function preco(): int
    {
        return 5;
    }
}

class ComLeite implements Bebida
{
    public function __construct(private Bebida $bebida)
    {
    }

    public function nome(): string
    {
        return $this->bebida->nome() . " + leite";
    }

    public function preco(): int
    {
        return $this->bebida->preco() + 2;
    }
}

class ComChocolate implements Bebida
{
    public function __construct(private Bebida $bebida)
    {
    }

    public function nome(): string
    {
        return $this->bebida->nome() . " + chocolate";
    }

    public function preco(): int
    {
        return $this->bebida->preco() + 3;
    }
}

function mostrar(Bebida $bebida): void
{
    echo $bebida->nome(), ": ", $bebida->preco(), "\n";
}

mostrar(new Cafe());
mostrar(new ComLeite(new Cafe()));
mostrar(new ComChocolate(new ComLeite(new Cafe())));
