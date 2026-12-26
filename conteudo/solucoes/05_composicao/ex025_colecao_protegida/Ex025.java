// Exercício 25: Coleção protegida
//
// A lista de alunos é private, mas quem está de fora consegue mudá-la mesmo
// assim. O private protege a variável, e não a lista para onde ela aponta.
//
// 1. getAlunos() entrega a própria lista. Devolva uma cópia: new
//    ArrayList<>(alunos).
// 2. O construtor guarda a lista que recebeu, e quem a criou ainda pode mexer
//    nela. Guarde uma cópia também ali.
//
// Saída esperada:
//   No começo: 2
//   Depois que mexeram de fora: 2

import java.util.ArrayList;
import java.util.List;

class Ex025 {
    void main() {
        List<String> inscritos = new ArrayList<>(List.of("Ana", "Bia"));
        Turma turma = new Turma(inscritos);
        System.out.println("No começo: " + turma.getAlunos().size());

        inscritos.add("um nome a mais");
        turma.getAlunos().add("outro nome a mais");
        System.out.println("Depois que mexeram de fora: " + turma.getAlunos().size());
    }
}

class Turma {
    private List<String> alunos;

    Turma(List<String> alunos) {
        this.alunos = new ArrayList<>(alunos);
    }

    List<String> getAlunos() {
        return new ArrayList<>(alunos);
    }
}
