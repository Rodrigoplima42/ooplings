<?php
// Exercício 2: Encapsulamento
//
// O saldo é private: só o código da própria conta mexe nele. Quem está de
// fora pede por um método, e a conta decide se aceita.
//
// 1. O programa tenta somar 50 direto no saldo. Troque por um depósito.
// 2. O saque aceita qualquer valor. Se for maior que o saldo, a conta deve
//    devolver false e não mexer em nada.
//
// Saída esperada:
//   Saldo: 150
//   Saque de 500: recusado
//   Saque de 30: feito
//   Saldo: 120

class Conta
{
    private int $saldo;

    public function __construct(int $inicial)
    {
        $this->saldo = $inicial;
    }

    public function getSaldo(): int
    {
        return $this->saldo;
    }

    public function depositar(int $valor): void
    {
        if ($valor > 0) {
            $this->saldo += $valor;
        }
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

$conta = new Conta(100);
$conta->depositar(50);
echo "Saldo: ", $conta->getSaldo(), "\n";

echo "Saque de 500: ", $conta->sacar(500) ? "feito" : "recusado", "\n";
echo "Saque de 30: ", $conta->sacar(30) ? "feito" : "recusado", "\n";
echo "Saldo: ", $conta->getSaldo(), "\n";
