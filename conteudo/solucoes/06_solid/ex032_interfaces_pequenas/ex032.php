<?php
// Exercício 32: I: interfaces pequenas
//
// O I de SOLID diz que ninguém deve ser obrigado a prometer o que não faz. A
// impressora simples só imprime, mas a interface Maquina exige que ela também
// digitalize.
//
// 1. Divida Maquina em duas interfaces: Impressora, com imprimir(), e
//    Digitalizadora, com digitalizar().
// 2. Simples cumpre só a primeira. Completa cumpre as duas.
//
// Saída esperada:
//   simples: imprimiu
//   completa: imprimiu
//   completa: digitalizou

interface Impressora
{
    public function imprimir(): string;
}

interface Digitalizadora
{
    public function digitalizar(): string;
}

class Simples implements Impressora
{
    public function imprimir(): string
    {
        return "imprimiu";
    }
}

class Completa implements Impressora, Digitalizadora
{
    public function imprimir(): string
    {
        return "imprimiu";
    }

    public function digitalizar(): string
    {
        return "digitalizou";
    }
}

$simples = new Simples();
$completa = new Completa();

echo "simples: ", $simples->imprimir(), "\n";
echo "completa: ", $completa->imprimir(), "\n";
echo "completa: ", $completa->digitalizar(), "\n";
