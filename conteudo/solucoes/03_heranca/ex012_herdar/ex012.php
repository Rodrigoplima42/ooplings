<?php
// Exercício 12: Herança
//
// Um mago é um personagem, com algo a mais. Ao herdar, a filha recebe tudo o
// que a mãe tem e só escreve a diferença.
//
// 1. O mago não sabe perder vida nem dizer como está, embora Personagem saiba.
//    Faça Mago herdar de Personagem.
// 2. Escreva no mago o que é só dele: curar, que soma 3 à vida.
//
// Saída esperada:
//   Vida: 6
//   Vida: 9

class Personagem
{
    public int $vida = 10;

    public function receber(int $dano): void
    {
        $this->vida -= $dano;
    }

    public function estado(): string
    {
        return "Vida: $this->vida";
    }
}

class Mago extends Personagem
{
    public function curar(): void
    {
        $this->vida += 3;
    }
}

$mago = new Mago();
$mago->receber(4);
echo $mago->estado(), "\n";

$mago->curar();
echo $mago->estado(), "\n";
