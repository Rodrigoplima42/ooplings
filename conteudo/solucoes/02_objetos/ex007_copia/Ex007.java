// Exercício 7: Dois nomes, um objeto
//
// A receita da festa parte da do almoço, mas mudar uma não pode mexer na
// outra.
//
// 1. Em festa = almoco nada é copiado: são dois nomes para o mesmo objeto.
//    Escreva copiar(), que devolve uma receita nova com os mesmos dados, e
//    use-o.
//
// Saída esperada:
//   almoço: 4 porções
//   festa: 40 porções

class Ex007 {
    void main() {
        Receita almoco = new Receita("almoço", 4);

        Receita festa = almoco.copiar();
        festa.nome = "festa";
        festa.porcoes = 20;
        dobrar(festa);

        System.out.println(almoco.descrever());
        System.out.println(festa.descrever());
    }

    void dobrar(Receita receita) {
        receita.porcoes *= 2;
    }
}

class Receita {
    String nome;
    int porcoes;

    Receita(String nome, int porcoes) {
        this.nome = nome;
        this.porcoes = porcoes;
    }

    Receita copiar() {
        return new Receita(nome, porcoes);
    }

    String descrever() {
        return nome + ": " + porcoes + " porções";
    }
}
