<?php
// Exercício 16: Classe abstrata
//
// Toda forma tem uma área, mas não existe uma conta que sirva para todas. Uma
// classe abstrata diz "toda filha precisa ter isto" sem fingir que sabe a
// resposta.
//
// 1. O triângulo ficou com a área 0, que era só um valor de mentira, e ninguém
//    avisou. Faça a classe Forma e o método area() dela serem abstract.
// 2. Agora o PHP cobra a área do triângulo. Escreva: base vezes altura,
//    dividido por 2 com intdiv.
//
// Saída esperada:
//   quadrado: área 16
//   triângulo: área 6

abstract class Forma
{
    public function __construct(private string $nome)
    {
    }

    abstract public function area(): int;

    public function descrever(): string
    {
        return "$this->nome: área {$this->area()}";
    }
}

class Quadrado extends Forma
{
    public function __construct(private int $lado)
    {
        parent::__construct("quadrado");
    }

    #[\Override]
    public function area(): int
    {
        return $this->lado * $this->lado;
    }
}

class Triangulo extends Forma
{
    public function __construct(private int $base, private int $altura)
    {
        parent::__construct("triângulo");
    }

    #[\Override]
    public function area(): int
    {
        return intdiv($this->base * $this->altura, 2);
    }
}

foreach ([new Quadrado(4), new Triangulo(3, 4)] as $forma) {
    echo $forma->descrever(), "\n";
}
