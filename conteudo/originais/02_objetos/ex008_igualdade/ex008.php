<?php
// Exercício 8: Igualdade
//
// Dois objetos com os mesmos dados são iguais? Quem decide é a classe.
// Enquanto ela não diz nada, cada objeto só é igual a ele mesmo.
//
// 1. O PHP já sabe comparar os dados, mas mesmoLugar usa o operador que
//    pergunta outra coisa: se os dois são o mesmo objeto. Conserte.
//
// Saída esperada:
//   a e b: mesmo lugar
//   a e c: lugares diferentes
//   Lugares na lista: 2

class Ponto
{
    public function __construct(private int $x, private int $y)
    {
    }

    public function mesmoLugar(Ponto $outro): bool
    {
        return $this === $outro;
    }
}

$a = new Ponto(2, 3);
$b = new Ponto(2, 3);
$c = new Ponto(5, 1);

echo "a e b: ", $a->mesmoLugar($b) ? "mesmo lugar" : "lugares diferentes", "\n";
echo "a e c: ", $a->mesmoLugar($c) ? "mesmo lugar" : "lugares diferentes", "\n";
echo "Lugares na lista: ", count(array_unique([$a, $b, $c], SORT_REGULAR)), "\n";
