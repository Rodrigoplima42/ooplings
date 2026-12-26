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

// TODO: Item, Livro, Filme e Biblioteca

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
