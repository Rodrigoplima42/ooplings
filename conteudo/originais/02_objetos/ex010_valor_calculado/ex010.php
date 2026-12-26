<?php
// Exercício 10: Valor calculado
//
// A área depende da largura e da altura. Se ela for guardada, vai ficar velha
// assim que uma das duas mudar.
//
// 1. A sala foi alargada, mas a área continua a de antes. Faça area() calcular
//    na hora, em vez de devolver um valor guardado, e apague o dado que
//    sobrou.
//
// Saída esperada:
//   Área: 12
//   Depois de alargar: 18

class Sala
{
    private int $largura;
    private int $altura;
    private int $area;

    public function __construct(int $largura, int $altura)
    {
        $this->largura = $largura;
        $this->altura = $altura;
        $this->area = $largura * $altura;
    }

    public function alargar(int $metros): void
    {
        $this->largura += $metros;
    }

    public function area(): int
    {
        return $this->area;
    }
}

$sala = new Sala(4, 3);
echo "Área: ", $sala->area(), "\n";

$sala->alargar(2);
echo "Depois de alargar: ", $sala->area(), "\n";
