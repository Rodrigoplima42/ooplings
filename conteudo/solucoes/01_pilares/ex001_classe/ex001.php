<?php
// Exercício 1: Classe e objeto
//
// A classe é o molde, e cada objeto que sai dela guarda os próprios dados.
// Quem os guarda é o construtor, que roda quando o objeto é criado.
//
// 1. O construtor recebe o título e as páginas, mas não os guarda no objeto.
//    Conserte.
// 2. Crie um segundo livro, Vidas Secas, com 176 páginas, e mostre a
//    descrição dele.
//
// Saída esperada:
//   Dom Casmurro tem 256 páginas
//   Vidas Secas tem 176 páginas

class Livro
{
    public string $titulo;
    public int $paginas;

    public function __construct(string $titulo, int $paginas)
    {
        $this->titulo = $titulo;
        $this->paginas = $paginas;
    }

    public function descrever(): string
    {
        return "$this->titulo tem $this->paginas páginas";
    }
}

$primeiro = new Livro("Dom Casmurro", 256);
echo $primeiro->descrever(), "\n";

$segundo = new Livro("Vidas Secas", 176);
echo $segundo->descrever(), "\n";
