<?php
// Exercício 3: Polimorfismo
//
// O laço não sabe qual animal está na lista: só pede o som. Cada classe
// responde do seu jeito, e a que não tem um som próprio usa o da mãe.
//
// 1. O gato deveria miar, mas responde com o silêncio da mãe. Conserte sem
//    mexer no laço.
// 2. Escreva também o som do cão, que é "au au".
//
// Saída esperada:
//   Mia: miau
//   Rex: au au
//   Nemo: (silêncio)

class Animal
{
    public function __construct(public string $nome)
    {
    }

    public function som(): string
    {
        return "(silêncio)";
    }
}

class Gato extends Animal
{
    #[\Override]
    public function som(): string
    {
        return "miau";
    }
}

class Cao extends Animal
{
    #[\Override]
    public function som(): string
    {
        return "au au";
    }
}

class Peixe extends Animal
{
}

$animais = [new Gato("Mia"), new Cao("Rex"), new Peixe("Nemo")];
foreach ($animais as $animal) {
    echo $animal->nome, ": ", $animal->som(), "\n";
}
