<?php
// Exercício 11: Objeto imutável
//
// Um objeto imutável nunca muda depois de criado. No lugar de alterar o valor,
// um método devolve outro objeto, e quem tinha o antigo não leva susto.
//
// 1. somar tenta mudar o próprio objeto, e o readonly não deixa. Devolva um
//    Dinheiro novo.
//
// Saída esperada:
//   Salário: 100
//   Com bônus: 150
//   Com desconto: 120

final readonly class Dinheiro
{
    public function __construct(public int $reais)
    {
    }

    public function somar(int $valor): Dinheiro
    {
        $this->reais += $valor;
        return $this;
    }

    // TODO: tirar
}

$salario = new Dinheiro(100);
$comBonus = $salario->somar(50);
echo "Salário: ", $salario->reais, "\n";
echo "Com bônus: ", $comBonus->reais, "\n";
// TODO: mostre "Com desconto", com 30 a menos que o bônus
