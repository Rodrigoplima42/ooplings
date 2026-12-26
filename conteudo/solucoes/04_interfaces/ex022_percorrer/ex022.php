<?php
// Exercício 22: Percorrer um objeto
//
// Uma playlist guarda músicas em uma lista private. Dá para percorrê-la com o
// laço de sempre, sem abrir a lista, se ela cumprir o combinado da linguagem.
//
// 1. Faça Playlist implementar IteratorAggregate.
// 2. Escreva getIterator(), com o tipo Iterator, que devolve um new
//    ArrayIterator da lista.
//
// Saída esperada:
//   Aquarela
//   Garoa
//   Trem das Onze

class Playlist implements IteratorAggregate
{
    public function __construct(private array $musicas)
    {
    }

    public function getIterator(): Iterator
    {
        return new ArrayIterator($this->musicas);
    }
}

$playlist = new Playlist(["Aquarela", "Garoa", "Trem das Onze"]);
foreach ($playlist as $musica) {
    echo $musica, "\n";
}
