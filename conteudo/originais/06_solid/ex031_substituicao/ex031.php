<?php
// Exercício 31: L: a filha no lugar da mãe
//
// O L de SOLID diz que a filha precisa servir em todo lugar onde a mãe serve.
// Sacar de uma Conta sem saldo devolve falso, e quem paga conta com isso. A
// Poupanca, que cobra 1 de tarifa, lança um erro e derruba o programa.
//
// 1. Faça o sacar da Poupanca cumprir a mesma promessa da mãe: sem saldo para
//    o valor e a tarifa, devolve false.
//
// Saída esperada:
//   Conta, 50: pago
//   Conta, 80: sem saldo
//   Poupança, 30: pago
//   Poupança, 50: sem saldo

class Conta
{
    public function __construct(protected int $saldo)
    {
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

class Poupanca extends Conta
{
    #[\Override]
    public function sacar(int $valor): bool
    {
        if ($valor + 1 > $this->saldo) {
            throw new RuntimeException("saldo insuficiente");
        }
        $this->saldo -= $valor + 1;
        return true;
    }
}

function pagar(string $nome, Conta $conta, int $valor): void
{
    echo "$nome: ", $conta->sacar($valor) ? "pago" : "sem saldo", "\n";
}

pagar("Conta, 50", new Conta(50), 50);
pagar("Conta, 80", new Conta(50), 80);
pagar("Poupança, 30", new Poupanca(50), 30);
pagar("Poupança, 50", new Poupanca(50), 50);
