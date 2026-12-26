<?php
// Exercício 17: Proibir a troca
//
// Nem tudo deve poder ser trocado. A nota de uma prova sai dos acertos, e
// nenhuma filha de Prova deveria conseguir mudar isso.
//
// 1. A prova de matemática trocou a conta e dá sempre 10. Proíba isso: ponha
//    final no nota() de Prova.
// 2. Agora o PHP recusa a prova de matemática. Apague a troca.
//
// Saída esperada:
//   Trabalho: 7
//   Prova: 6
//   Prova de matemática: 3

abstract class Avaliacao
{
    abstract public function nota(): int;
}

class Trabalho extends Avaliacao
{
    #[\Override]
    public function nota(): int
    {
        return 7;
    }
}

class Prova extends Avaliacao
{
    public function __construct(private int $acertos)
    {
    }

    #[\Override]
    public function nota(): int
    {
        return $this->acertos;
    }
}

class ProvaDeMatematica extends Prova
{
    #[\Override]
    public function nota(): int
    {
        return 10;
    }
}

echo "Trabalho: ", (new Trabalho())->nota(), "\n";
echo "Prova: ", (new Prova(6))->nota(), "\n";
echo "Prova de matemática: ", (new ProvaDeMatematica(3))->nota(), "\n";
