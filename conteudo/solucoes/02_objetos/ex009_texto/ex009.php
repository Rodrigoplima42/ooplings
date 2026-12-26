<?php
// Exercício 9: Objeto como texto
//
// Mostrar um objeto na tela não diz nada de útil, porque ninguém contou como
// ele é em texto. A própria classe pode dizer.
//
// 1. Escreva __toString() em Musica. O método duracao() já está pronto.
//
// Saída esperada:
//   Aquarela (4:07)
//   Tocando agora: Garoa (2:35)

class Musica
{
    public function __construct(private string $titulo, private int $segundos)
    {
    }

    public function duracao(): string
    {
        return sprintf("%d:%02d", intdiv($this->segundos, 60), $this->segundos % 60);
    }

    public function __toString(): string
    {
        return "$this->titulo ({$this->duracao()})";
    }
}

$primeira = new Musica("Aquarela", 247);
$segunda = new Musica("Garoa", 155);

echo $primeira, "\n";
echo "Tocando agora: $segunda\n";
