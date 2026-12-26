<?php
// Exercício 24: Guardar em vez de herdar
//
// Esta lista deveria contar tudo o que entra nela, mas conta demais. O
// adicionarTodos da mãe chama o adicionar, que a filha trocou, e cada item é
// contado duas vezes. Quem herda depende até do que a mãe faz por dentro.
//
// 1. Faça ListaContada deixar de herdar de Lista e guardar uma dentro de si.
// 2. Os métodos dela repassam o pedido para essa lista. Escreva também
//    tamanho(), que antes vinha da mãe.
//
// Saída esperada:
//   Na lista: 4
//   Contados: 4

class Lista
{
    private array $itens = [];

    public function adicionar(string $item): void
    {
        $this->itens[] = $item;
    }

    public function adicionarTodos(array $novos): void
    {
        foreach ($novos as $item) {
            $this->adicionar($item);
        }
    }

    public function tamanho(): int
    {
        return count($this->itens);
    }
}

class ListaContada
{
    private Lista $lista;
    private int $contados = 0;

    public function __construct()
    {
        $this->lista = new Lista();
    }

    public function adicionar(string $item): void
    {
        $this->contados++;
        $this->lista->adicionar($item);
    }

    public function adicionarTodos(array $novos): void
    {
        $this->contados += count($novos);
        $this->lista->adicionarTodos($novos);
    }

    public function tamanho(): int
    {
        return $this->lista->tamanho();
    }

    public function contados(): int
    {
        return $this->contados;
    }
}

$lista = new ListaContada();
$lista->adicionar("pão");
$lista->adicionarTodos(["leite", "café", "ovos"]);

echo "Na lista: ", $lista->tamanho(), "\n";
echo "Contados: ", $lista->contados(), "\n";
