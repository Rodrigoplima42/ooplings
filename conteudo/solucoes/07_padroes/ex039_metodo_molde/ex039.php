<?php
// Exercício 39: Método-molde (Template Method)
//
// Café e chá são feitos quase do mesmo jeito, e cada classe escreveu a receita
// inteira. A do chá esqueceu de servir. A receita deveria estar em um lugar
// só, com um espaço para o que muda.
//
// 1. Escreva preparar() na mãe, com os três passos: ferver, o passo próprio da
//    bebida e servir. Com final, nenhuma filha muda a ordem.
// 2. O passo próprio é um método abstrato, meio(). As filhas escrevem só ele.
//
// Saída esperada:
//   café: ferver, coar, servir
//   chá: ferver, esperar, servir

abstract class Bebida
{
    final public function preparar(): string
    {
        return "ferver, {$this->meio()}, servir";
    }

    abstract protected function meio(): string;
}

class Cafe extends Bebida
{
    protected function meio(): string
    {
        return "coar";
    }
}

class Cha extends Bebida
{
    protected function meio(): string
    {
        return "esperar";
    }
}

echo "café: ", (new Cafe())->preparar(), "\n";
echo "chá: ", (new Cha())->preparar(), "\n";
