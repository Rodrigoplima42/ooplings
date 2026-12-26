<?php
// Exercício 7: Dois nomes, um objeto
//
// A receita da festa parte da do almoço, mas mudar uma não pode mexer na
// outra.
//
// 1. Em $festa = $almoco nada é copiado: são dois nomes para o mesmo objeto. O
//    PHP tem uma palavra que copia: clone.
//
// Saída esperada:
//   almoço: 4 porções
//   festa: 40 porções

class Receita
{
    public function __construct(public string $nome, public int $porcoes)
    {
    }

    public function descrever(): string
    {
        return "$this->nome: $this->porcoes porções";
    }
}

function dobrar(Receita $receita): void
{
    $receita->porcoes *= 2;
}

$almoco = new Receita("almoço", 4);

$festa = clone $almoco;
$festa->nome = "festa";
$festa->porcoes = 20;
dobrar($festa);

echo $almoco->descrever(), "\n";
echo $festa->descrever(), "\n";
