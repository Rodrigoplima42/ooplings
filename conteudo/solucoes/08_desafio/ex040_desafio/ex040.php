<?php
// Exercício 40: Desafio: a biblioteca
//
// O programa já usa uma biblioteca que ainda não existe. Escreva as classes
// que faltam, com o que você viu até aqui.
//
// 1. Item é abstrata. Guarda, em private, o título e se está emprestado, e tem
//    prazo(), que cada filha responde: Livro, 14 dias, e Filme, 3.
// 2. emprestar() de Item marca o item e devolve o prazo. Se já estiver
//    emprestado, lança RuntimeException: "já está emprestado".
// 3. Biblioteca guarda os itens. Seu emprestar($titulo) acha o item e o
//    empresta. Se não há, lança RuntimeException: "não existe aqui".
// 4. livres() diz quantos não estão emprestados.
//
// Saída esperada:
//   O Cortiço: 14 dias
//   Central do Brasil: 3 dias
//   O Cortiço: já está emprestado
//   Dom Casmurro: não existe aqui
//   Livres: 1

abstract class Item
{
    private bool $emprestado = false;

    public function __construct(private string $titulo)
    {
    }

    abstract protected function prazo(): int;

    public function temTitulo(string $procurado): bool
    {
        return $this->titulo === $procurado;
    }

    public function livre(): bool
    {
        return !$this->emprestado;
    }

    public function emprestar(): int
    {
        if ($this->emprestado) {
            throw new RuntimeException("já está emprestado");
        }
        $this->emprestado = true;
        return $this->prazo();
    }
}

class Livro extends Item
{
    protected function prazo(): int
    {
        return 14;
    }
}

class Filme extends Item
{
    protected function prazo(): int
    {
        return 3;
    }
}

class Biblioteca
{
    private array $itens = [];

    public function guardar(Item $item): void
    {
        $this->itens[] = $item;
    }

    public function emprestar(string $titulo): int
    {
        foreach ($this->itens as $item) {
            if ($item->temTitulo($titulo)) {
                return $item->emprestar();
            }
        }
        throw new RuntimeException("não existe aqui");
    }

    public function livres(): int
    {
        $total = 0;
        foreach ($this->itens as $item) {
            if ($item->livre()) {
                $total++;
            }
        }
        return $total;
    }
}

function pedir(Biblioteca $biblioteca, string $titulo): void
{
    try {
        $dias = $biblioteca->emprestar($titulo);
        echo "$titulo: $dias dias\n";
    } catch (RuntimeException $erro) {
        echo "$titulo: ", $erro->getMessage(), "\n";
    }
}

$biblioteca = new Biblioteca();
$biblioteca->guardar(new Livro("O Cortiço"));
$biblioteca->guardar(new Livro("Iracema"));
$biblioteca->guardar(new Filme("Central do Brasil"));

pedir($biblioteca, "O Cortiço");
pedir($biblioteca, "Central do Brasil");
pedir($biblioteca, "O Cortiço");
pedir($biblioteca, "Dom Casmurro");
echo "Livres: ", $biblioteca->livres(), "\n";
