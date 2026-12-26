<?php
// Exercício 6: Membro da classe
//
// Cada pedido tem o próprio número, mas a contagem de quantos já foram feitos
// é uma só. Ela não é de nenhum pedido: é da classe.
//
// 1. Todo pedido sai com o número 1, porque cada um tem a sua contagem. Faça a
//    contagem ser da classe.
// 2. Escreva quantos(), também da classe, que devolve a contagem, e mostre-a
//    no fim do programa.
//
// Saída esperada:
//   Pedido 1: pão
//   Pedido 2: leite
//   Pedido 3: café
//   Pedidos feitos: 3

class Pedido
{
    private int $criados = 0;
    private int $numero;
    private string $produto;

    public function __construct(string $produto)
    {
        $this->criados++;
        $this->numero = $this->criados;
        $this->produto = $produto;
    }

    // TODO: quantos()

    public function descrever(): string
    {
        return "Pedido $this->numero: $this->produto";
    }
}

echo (new Pedido("pão"))->descrever(), "\n";
echo (new Pedido("leite"))->descrever(), "\n";
echo (new Pedido("café"))->descrever(), "\n";
// TODO: mostre "Pedidos feitos: 3", perguntando à classe
