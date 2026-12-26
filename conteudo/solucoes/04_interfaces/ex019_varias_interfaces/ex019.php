<?php
// Exercício 19: Várias interfaces
//
// Uma classe pode cumprir mais de um combinado. O pato nada como o peixe, mas
// também voa.
//
// 1. O pato só prometeu nadar. Faça-o prometer também voar.
// 2. Escreva o voar dele, que devolve "o pato voa".
//
// Saída esperada:
//   o peixe nada e chega à margem
//   o pato nada e chega à margem
//   o pato voa e passa pelo muro

interface Nadador
{
    public function nadar(): string;
}

interface Voador
{
    public function voar(): string;
}

class Peixe implements Nadador
{
    public function nadar(): string
    {
        return "o peixe nada";
    }
}

class Pato implements Nadador, Voador
{
    public function nadar(): string
    {
        return "o pato nada";
    }

    public function voar(): string
    {
        return "o pato voa";
    }
}

function atravessarLago(Nadador $nadador): void
{
    echo $nadador->nadar(), " e chega à margem\n";
}

function pularMuro(Voador $voador): void
{
    echo $voador->voar(), " e passa pelo muro\n";
}

$pato = new Pato();
atravessarLago(new Peixe());
atravessarLago($pato);
pularMuro($pato);
