<?php
// Exercício 13: Construtor da mãe
//
// Um livro é um produto com autor. O nome e o preço são private em Produto,
// então só o construtor dele consegue guardá-los.
//
// 1. O construtor de Livro só cuida do autor, e toma o lugar do da mãe. Chame
//    também o dela, com parent::, passando o nome e o preço.
//
// Saída esperada:
//   Caderno: 12 reais
//   Dom Casmurro: 30 reais, de Machado de Assis

class Produto
{
    private string $nome;
    private int $preco;

    public function __construct(string $nome, int $preco)
    {
        $this->nome = $nome;
        $this->preco = $preco;
    }

    public function etiqueta(): string
    {
        return "$this->nome: $this->preco reais";
    }
}

class Livro extends Produto
{
    public string $autor;

    public function __construct(string $nome, int $preco, string $autor)
    {
        parent::__construct($nome, $preco);
        $this->autor = $autor;
    }
}

$caderno = new Produto("Caderno", 12);
echo $caderno->etiqueta(), "\n";

$livro = new Livro("Dom Casmurro", 30, "Machado de Assis");
echo $livro->etiqueta(), ", de $livro->autor\n";
