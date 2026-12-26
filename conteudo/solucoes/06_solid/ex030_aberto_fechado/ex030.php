<?php
// Exercício 30: O: aberto e fechado
//
// O O de SOLID diz que o programa deve aceitar coisas novas sem que se mexa no
// que já funciona. Chegou a entrega por drone, e a conta do frete, cheia de
// if, não sabe o que fazer com ela.
//
// 1. Ponha frete(int $peso) na interface Entrega e passe a conta de cada uma
//    para a própria classe.
// 2. O frete do drone é 3 vezes o peso.
// 3. A função calcular agora só pergunta à entrega.
//
// Saída esperada:
//   Correio: 18
//   Moto: 15
//   Drone: 12

interface Entrega
{
    public function frete(int $peso): int;
}

class Correio implements Entrega
{
    public function frete(int $peso): int
    {
        return 10 + 2 * $peso;
    }
}

class Moto implements Entrega
{
    public function frete(int $peso): int
    {
        return 15;
    }
}

class Drone implements Entrega
{
    public function frete(int $peso): int
    {
        return 3 * $peso;
    }
}

function calcular(Entrega $entrega, int $peso): int
{
    return $entrega->frete($peso);
}

echo "Correio: ", calcular(new Correio(), 4), "\n";
echo "Moto: ", calcular(new Moto(), 4), "\n";
echo "Drone: ", calcular(new Drone(), 4), "\n";
