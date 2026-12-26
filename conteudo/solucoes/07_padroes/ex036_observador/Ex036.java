// Exercício 36: Observador (Observer)
//
// Quando sai um vídeo, o canal avisa quem se inscreveu. Ele não sabe quem são
// nem quantos: só guarda uma lista de quem quer ser avisado.
//
// 1. Guarde em Canal uma lista de Inscrito.
// 2. inscrever acrescenta um à lista, e publicar chama avisar em cada um.
//
// Saída esperada:
//   Ana viu: Bolo
//   Ana viu: Pão
//   Davi viu: Pão

import java.util.ArrayList;
import java.util.List;

class Ex036 {
    void main() {
        Canal canal = new Canal();
        canal.inscrever(new Pessoa("Ana"));
        canal.publicar("Bolo");

        canal.inscrever(new Pessoa("Davi"));
        canal.publicar("Pão");
    }
}

interface Inscrito {
    void avisar(String video);
}

class Pessoa implements Inscrito {
    private String nome;

    Pessoa(String nome) {
        this.nome = nome;
    }

    @Override
    public void avisar(String video) {
        System.out.println(nome + " viu: " + video);
    }
}

class Canal {
    private List<Inscrito> inscritos = new ArrayList<>();

    void inscrever(Inscrito novo) {
        inscritos.add(novo);
    }

    void publicar(String video) {
        for (Inscrito inscrito : inscritos) {
            inscrito.avisar(video);
        }
    }
}
