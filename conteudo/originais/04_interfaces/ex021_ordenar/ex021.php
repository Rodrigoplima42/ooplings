<?php
// Exercício 21: Ordenar objetos
//
// Para ordenar números, basta saber qual é o menor. Para ordenar corredores, a
// classe precisa dizer o que vem antes: aqui, o menor tempo.
//
// 1. O sort compara as propriedades em ordem, e a primeira é o nome. Escreva
//    em Corredor o método comparar, que usa <=> entre os tempos.
// 2. Troque o sort por um usort que chame comparar.
//
// Saída esperada:
//   Bia: 52s
//   Davi: 58s
//   Ana: 61s

class Corredor
{
    public function __construct(private string $nome, private int $tempo)
    {
    }

    // TODO: comparar()

    public function descrever(): string
    {
        return "$this->nome: {$this->tempo}s";
    }
}

$chegada = [new Corredor("Ana", 61), new Corredor("Bia", 52), new Corredor("Davi", 58)];
sort($chegada);
foreach ($chegada as $corredor) {
    echo $corredor->descrever(), "\n";
}
