<?php
// Exercício 38: Estado (State)
//
// A mesma catraca responde diferente se está travada ou livre. Cada situação
// vira uma classe, e a catraca repassa o pedido para a situação em que está.
//
// 1. Faça moeda() e empurrar() da Catraca repassarem o pedido ao estado,
//    entregando a própria catraca: $this.
// 2. Quem empurra uma catraca livre passa, e ela trava de novo. Falta isso em
//    Livre.
//
// Saída esperada:
//   empurrar: travada
//   moeda: liberou
//   moeda: já estava livre
//   empurrar: passou
//   empurrar: travada

interface Estado
{
    public function moeda(Catraca $catraca): string;
    public function empurrar(Catraca $catraca): string;
}

class Travada implements Estado
{
    public function moeda(Catraca $catraca): string
    {
        $catraca->mudar(new Livre());
        return "liberou";
    }

    public function empurrar(Catraca $catraca): string
    {
        return "travada";
    }
}

class Livre implements Estado
{
    public function moeda(Catraca $catraca): string
    {
        return "já estava livre";
    }

    public function empurrar(Catraca $catraca): string
    {
        $catraca->mudar(new Travada());
        return "passou";
    }
}

class Catraca
{
    private Estado $estado;

    public function __construct()
    {
        $this->estado = new Travada();
    }

    public function mudar(Estado $novo): void
    {
        $this->estado = $novo;
    }

    public function moeda(): string
    {
        return $this->estado->moeda($this);
    }

    public function empurrar(): string
    {
        return $this->estado->empurrar($this);
    }
}

$catraca = new Catraca();
echo "empurrar: ", $catraca->empurrar(), "\n";
echo "moeda: ", $catraca->moeda(), "\n";
echo "moeda: ", $catraca->moeda(), "\n";
echo "empurrar: ", $catraca->empurrar(), "\n";
echo "empurrar: ", $catraca->empurrar(), "\n";
