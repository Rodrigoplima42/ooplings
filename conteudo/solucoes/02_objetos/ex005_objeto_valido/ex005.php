<?php
// Exercício 5: Objeto sempre válido
//
// Um horário às 30h não existe. Se a classe nunca deixar um objeto assim
// nascer nem aparecer depois, ninguém mais precisa conferir.
//
// 1. O construtor deve recusar o que não estiver entre 0 e 23, lançando um
//    erro com a mensagem "não existe a hora " e o número. Use
//    InvalidArgumentException.
// 2. Ao adiantar, depois das 23h vem a 0h de novo.
//
// Saída esperada:
//   14h
//   recusado: não existe a hora 30
//   3h

class Horario
{
    private int $hora;

    public function __construct(int $hora)
    {
        if ($hora < 0 || $hora > 23) {
            throw new InvalidArgumentException("não existe a hora $hora");
        }
        $this->hora = $hora;
    }

    public function adiantar(int $horas): void
    {
        $this->hora = ($this->hora + $horas) % 24;
    }

    public function descrever(): string
    {
        return "{$this->hora}h";
    }
}

echo (new Horario(14))->descrever(), "\n";

try {
    echo (new Horario(30))->descrever(), "\n";
} catch (InvalidArgumentException $erro) {
    echo "recusado: ", $erro->getMessage(), "\n";
}

$voo = new Horario(22);
$voo->adiantar(5);
echo $voo->descrever(), "\n";
