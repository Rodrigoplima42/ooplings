<?php
// Exercício 20: Código pronto para várias classes
//
// Um filme e um restaurante não são parentes, mas mostram as estrelas do mesmo
// jeito. Copiar o método nos dois é pedir para um deles ficar errado, e ficou:
// ao restaurante falta uma estrela.
//
// 1. Escreva um trait Estrelas, com o método estrelas(), que usa
//    $this->nota().
// 2. Ponha use Estrelas; nas duas classes e apague as duas cópias.
//
// Saída esperada:
//   Filme: ★★★★☆
//   Restaurante: ★★☆☆☆

// TODO: o trait Estrelas

class Filme
{
    public function nota(): int
    {
        return 4;
    }

    public function estrelas(): string
    {
        return str_repeat("★", $this->nota()) . str_repeat("☆", 5 - $this->nota());
    }
}

class Restaurante
{
    public function nota(): int
    {
        return 2;
    }

    public function estrelas(): string
    {
        return str_repeat("★", $this->nota()) . str_repeat("☆", 4 - $this->nota());
    }
}

echo "Filme: ", (new Filme())->estrelas(), "\n";
echo "Restaurante: ", (new Restaurante())->estrelas(), "\n";
