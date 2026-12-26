<?php
// Exercício 34: Estratégia (Strategy)
//
// O carrinho precisa trocar de desconto com o programa rodando. Em vez de um
// if para cada promoção, ele guarda um objeto que sabe fazer a conta, e troca
// de objeto quando muda a promoção.
//
// 1. Guarde em Carrinho o desconto em uso, do tipo Desconto. Ele começa como
//    Nenhum.
// 2. usar troca o desconto, e total devolve o preço depois de aplicá-lo.
//
// Saída esperada:
//   sem desconto: 100
//   metade: 50
//   menos quinze: 85

interface Desconto
{
    public function aplicar(int $preco): int;
}

class Nenhum implements Desconto
{
    public function aplicar(int $preco): int
    {
        return $preco;
    }
}

class Metade implements Desconto
{
    public function aplicar(int $preco): int
    {
        return intdiv($preco, 2);
    }
}

class MenosQuinze implements Desconto
{
    public function aplicar(int $preco): int
    {
        return $preco - 15;
    }
}

class Carrinho
{
    private Desconto $desconto;

    public function __construct(private int $preco)
    {
        $this->desconto = new Nenhum();
    }

    public function usar(Desconto $novo): void
    {
        $this->desconto = $novo;
    }

    public function total(): int
    {
        return $this->desconto->aplicar($this->preco);
    }
}

$carrinho = new Carrinho(100);
echo "sem desconto: ", $carrinho->total(), "\n";

$carrinho->usar(new Metade());
echo "metade: ", $carrinho->total(), "\n";

$carrinho->usar(new MenosQuinze());
echo "menos quinze: ", $carrinho->total(), "\n";
