<?php
// Exercício 29: S: uma responsabilidade
//
// O S de SOLID diz que uma classe deve ter um só motivo para mudar. Pedido tem
// dois: a conta e o texto do recibo. No meio do texto, alguém refez a conta e
// esqueceu o desconto.
//
// 1. Escreva uma classe Recibo, que recebe um Pedido no construtor e tem um
//    método texto(). A conta ela não faz: pergunta ao pedido.
// 2. Apague recibo() de Pedido e use (new Recibo($pedido))->texto() no
//    programa.
//
// Saída esperada:
//   Cobrar: 90
//   Recibo: 3 itens, 90 reais

class Pedido
{
    public function __construct(private array $precos)
    {
    }

    public function quantidade(): int
    {
        return count($this->precos);
    }

    public function total(): int
    {
        $soma = array_sum($this->precos);
        return $soma >= 100 ? $soma - 10 : $soma;
    }

    public function recibo(): string
    {
        $soma = array_sum($this->precos);
        return "Recibo: {$this->quantidade()} itens, $soma reais";
    }
}

// TODO: a classe Recibo

$pedido = new Pedido([40, 35, 25]);
echo "Cobrar: ", $pedido->total(), "\n";
echo $pedido->recibo(), "\n";
