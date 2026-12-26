<?php
// Exercício 36: Observador (Observer)
//
// Quando sai um vídeo, o canal avisa quem se inscreveu. Ele não sabe quem são
// nem quantos: só guarda uma lista de quem quer ser avisado.
//
// 1. Guarde em Canal um array de inscritos.
// 2. inscrever acrescenta um ao array, e publicar chama avisar em cada um.
//
// Saída esperada:
//   Ana viu: Bolo
//   Ana viu: Pão
//   Davi viu: Pão

interface Inscrito
{
    public function avisar(string $video): void;
}

class Pessoa implements Inscrito
{
    public function __construct(private string $nome)
    {
    }

    public function avisar(string $video): void
    {
        echo "$this->nome viu: $video\n";
    }
}

class Canal
{
    private array $inscritos = [];

    public function inscrever(Inscrito $novo): void
    {
        $this->inscritos[] = $novo;
    }

    public function publicar(string $video): void
    {
        foreach ($this->inscritos as $inscrito) {
            $inscrito->avisar($video);
        }
    }
}

$canal = new Canal();
$canal->inscrever(new Pessoa("Ana"));
$canal->publicar("Bolo");

$canal->inscrever(new Pessoa("Davi"));
$canal->publicar("Pão");
