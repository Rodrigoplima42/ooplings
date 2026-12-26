// Exercício 17: Proibir a troca
//
// Nem tudo deve poder ser trocado. A nota de uma prova sai dos acertos, e
// nenhuma filha de Prova deveria conseguir mudar isso.
//
// 1. A prova de matemática trocou a conta e dá sempre 10. Proíba isso: ponha
//    final no nota() de Prova.
// 2. Agora o Java recusa a prova de matemática. Apague a troca.
//
// Saída esperada:
//   Trabalho: 7
//   Prova: 6
//   Prova de matemática: 3

class Ex017 {
    void main() {
        System.out.println("Trabalho: " + new Trabalho().nota());
        System.out.println("Prova: " + new Prova(6).nota());
        System.out.println("Prova de matemática: " + new ProvaDeMatematica(3).nota());
    }
}

abstract class Avaliacao {
    abstract int nota();
}

class Trabalho extends Avaliacao {
    @Override
    int nota() {
        return 7;
    }
}

class Prova extends Avaliacao {
    private int acertos;

    Prova(int acertos) {
        this.acertos = acertos;
    }

    @Override
    int nota() {
        return acertos;
    }
}

class ProvaDeMatematica extends Prova {
    ProvaDeMatematica(int acertos) {
        super(acertos);
    }

    @Override
    int nota() {
        return 10;
    }
}
