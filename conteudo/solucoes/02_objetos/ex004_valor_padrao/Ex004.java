// Exercício 4: Valores padrão
//
// Nem todo mundo quer escolher tudo. Um objeto pode nascer com valores padrão
// no lugar do que não foi informado.
//
// 1. Sem o açúcar, o café deve vir com 0.
// 2. Sem nada, deve ser um café médio com 0 de açúcar. Escreva mais dois
//    construtores. Cada um só chama o completo, com this(...).
//
// Saída esperada:
//   café grande com 2 de açúcar
//   café pequeno com 0 de açúcar
//   café médio com 0 de açúcar

class Ex004 {
    void main() {
        System.out.println(new Cafe("grande", 2).descrever());
        System.out.println(new Cafe("pequeno").descrever());
        System.out.println(new Cafe().descrever());
    }
}

class Cafe {
    String tamanho;
    int acucar;

    Cafe(String tamanho, int acucar) {
        this.tamanho = tamanho;
        this.acucar = acucar;
    }

    Cafe(String tamanho) {
        this(tamanho, 0);
    }

    Cafe() {
        this("médio", 0);
    }

    String descrever() {
        return "café " + tamanho + " com " + acucar + " de açúcar";
    }
}
