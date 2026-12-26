<?php
// Exercício 26: Enum com comportamento
//
// Um copo só pode ser pequeno, médio ou grande. Um enum é um tipo com uma
// lista fechada de valores, e o que cada valor sabe fica junto dele.
//
// 1. O preço esqueceu um dos tamanhos, e o match percebeu. O grande custa 9.
// 2. Escreva no enum temBrinde(), que só é verdade para o grande.
//
// Saída esperada:
//   pequeno: 5
//   médio: 7
//   grande: 9
//   brinde no pequeno: não
//   brinde no grande: sim

enum Tamanho
{
    case Pequeno;
    case Medio;
    case Grande;

    public function preco(): int
    {
        return match ($this) {
            Tamanho::Pequeno => 5,
            Tamanho::Medio => 7,
            Tamanho::Grande => 9,
        };
    }

    public function temBrinde(): bool
    {
        return $this === Tamanho::Grande;
    }
}

echo "pequeno: ", Tamanho::Pequeno->preco(), "\n";
echo "médio: ", Tamanho::Medio->preco(), "\n";
echo "grande: ", Tamanho::Grande->preco(), "\n";

echo "brinde no pequeno: ", Tamanho::Pequeno->temBrinde() ? "sim" : "não", "\n";
echo "brinde no grande: ", Tamanho::Grande->temBrinde() ? "sim" : "não", "\n";
