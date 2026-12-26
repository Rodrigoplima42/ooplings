<?php
// Exercício 35: Fábrica (Factory)
//
// O programa recebe o nome de um arquivo e precisa do objeto que sabe abri-lo.
// Uma fábrica é o lugar que decide qual classe criar. O resto do programa só
// vê o resultado.
//
// 1. Complete Leitores::para: nome que termina em .png dá uma Imagem, e em
//    .mp3, um Som.
// 2. Para qualquer outro, lance InvalidArgumentException com o texto "não sei
//    abrir".
//
// Saída esperada:
//   praia.png: mostra a imagem
//   chuva.mp3: toca o som
//   lista.xyz: não sei abrir

interface Leitor
{
    public function abrir(): string;
}

class Imagem implements Leitor
{
    public function abrir(): string
    {
        return "mostra a imagem";
    }
}

class Som implements Leitor
{
    public function abrir(): string
    {
        return "toca o som";
    }
}

class Leitores
{
    public static function para(string $nome): Leitor
    {
        if (str_ends_with($nome, ".png")) {
            return new Imagem();
        }
        if (str_ends_with($nome, ".mp3")) {
            return new Som();
        }
        throw new InvalidArgumentException("não sei abrir");
    }
}

foreach (["praia.png", "chuva.mp3", "lista.xyz"] as $nome) {
    try {
        $leitor = Leitores::para($nome);
        echo "$nome: ", $leitor->abrir(), "\n";
    } catch (InvalidArgumentException $erro) {
        echo "$nome: ", $erro->getMessage(), "\n";
    }
}
