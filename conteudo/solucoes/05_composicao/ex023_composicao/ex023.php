<?php
// Exercício 23: Composição
//
// Um avião não é um motor: ele tem motores, e mais de um. Quando a frase certa
// é "tem", o caminho não é herdar, e sim guardar um objeto dentro do outro.
//
// 1. Faça Aviao deixar de herdar de Motor e guardar dois motores, o esquerdo e
//    o direito.
// 2. Ao ligar o avião, os dois motores ligam. A força dele é a soma das duas.
//
// Saída esperada:
//   Força parado: 0
//   Força ligado: 200

class Motor
{
    private bool $ligado = false;

    public function ligar(): void
    {
        $this->ligado = true;
    }

    public function forca(): int
    {
        return $this->ligado ? 100 : 0;
    }
}

class Aviao
{
    private Motor $esquerdo;
    private Motor $direito;

    public function __construct()
    {
        $this->esquerdo = new Motor();
        $this->direito = new Motor();
    }

    public function ligar(): void
    {
        $this->esquerdo->ligar();
        $this->direito->ligar();
    }

    public function forca(): int
    {
        return $this->esquerdo->forca() + $this->direito->forca();
    }
}

$aviao = new Aviao();
echo "Força parado: ", $aviao->forca(), "\n";

$aviao->ligar();
echo "Força ligado: ", $aviao->forca(), "\n";
