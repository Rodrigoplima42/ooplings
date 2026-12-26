<?php
// Exercício 15: Entre private e public
//
// A conta especial pode ficar devendo até o limite. Para isso, ela precisa
// mexer no saldo, que hoje é só da mãe.
//
// 1. Abra o saldo para as filhas de Conta, mas sem usar public.
//
// Saída esperada:
//   Comum, saque de 150: recusado
//   Especial, saque de 150: feito
//   Saldo da especial: -50

class Conta
{
    protected int $saldo;

    public function __construct(int $saldo)
    {
        $this->saldo = $saldo;
    }

    public function getSaldo(): int
    {
        return $this->saldo;
    }

    public function sacar(int $valor): bool
    {
        if ($valor > $this->saldo) {
            return false;
        }
        $this->saldo -= $valor;
        return true;
    }
}

class ContaEspecial extends Conta
{
    private int $limite;

    public function __construct(int $saldo, int $limite)
    {
        parent::__construct($saldo);
        $this->limite = $limite;
    }

    #[\Override]
    public function sacar(int $valor): bool
    {
        if ($valor > $this->saldo + $this->limite) {
            return false;
        }
        $this->saldo -= $valor;
        return true;
    }
}

$comum = new Conta(100);
echo "Comum, saque de 150: ", $comum->sacar(150) ? "feito" : "recusado", "\n";

$especial = new ContaEspecial(100, 200);
echo "Especial, saque de 150: ", $especial->sacar(150) ? "feito" : "recusado", "\n";
echo "Saldo da especial: ", $especial->getSaldo(), "\n";
