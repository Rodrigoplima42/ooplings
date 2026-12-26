<?php
// Exercício 27: O fim do objeto
//
// O que foi aberto precisa ser fechado, mesmo quando algo dá errado no meio.
// Aqui, o erro pula a linha que fecharia o arquivo.
//
// 1. Quando ninguém mais usa um objeto, o PHP chama o __destruct dele. Troque
//    o nome de fechar() para __destruct(), sem o tipo de volta.
// 2. A linha que o fechava pode sair.
//
// Saída esperada:
//   abriu
//   lendo
//   fechou
//   erro: o arquivo está vazio

class Arquivo
{
    public function __construct()
    {
        echo "abriu\n";
    }

    public function ler(): void
    {
        echo "lendo\n";
        throw new RuntimeException("o arquivo está vazio");
    }

    public function fechar(): void
    {
        echo "fechou\n";
    }
}

function processar(): void
{
    $arquivo = new Arquivo();
    $arquivo->ler();
    $arquivo->fechar();
}

try {
    processar();
} catch (RuntimeException $erro) {
    echo "erro: ", $erro->getMessage(), "\n";
}
