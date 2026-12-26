<?php
// Exercício 14: Completar o método da mãe
//
// Trocar um método não obriga a começar do zero. A filha pode pedir o
// resultado da mãe e só acrescentar o que falta.
//
// 1. A mãe passou a usar orégano, mas a calabresa tem uma cópia antiga da
//    lista. Faça-a partir da lista da mãe.
// 2. Faça o mesmo na portuguesa, que leva a mais presunto e ovo.
//
// Saída esperada:
//   massa, molho, queijo, orégano
//   massa, molho, queijo, orégano, calabresa
//   massa, molho, queijo, orégano, presunto, ovo

class Pizza
{
    public function ingredientes(): string
    {
        return "massa, molho, queijo, orégano";
    }
}

class Calabresa extends Pizza
{
    #[\Override]
    public function ingredientes(): string
    {
        return parent::ingredientes() . ", calabresa";
    }
}

class Portuguesa extends Pizza
{
    #[\Override]
    public function ingredientes(): string
    {
        return parent::ingredientes() . ", presunto, ovo";
    }
}

foreach ([new Pizza(), new Calabresa(), new Portuguesa()] as $pizza) {
    echo $pizza->ingredientes(), "\n";
}
