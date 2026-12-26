// Exercício 21: Ordenar objetos
//
// Para ordenar números, basta saber qual é o menor. Para ordenar corredores, a
// classe precisa dizer o que vem antes: aqui, o menor tempo.
//
// 1. Faça Corredor implementar Comparable<Corredor>.
// 2. Escreva compareTo(Corredor outro), que devolve Integer.compare do tempo
//    deste com o do outro.
//
// Saída esperada:
//   Bia: 52s
//   Davi: 58s
//   Ana: 61s

import java.util.Arrays;

class Ex021 {
    void main() {
        Corredor[] chegada = {new Corredor("Ana", 61), new Corredor("Bia", 52), new Corredor("Davi", 58)};
        Arrays.sort(chegada);
        for (Corredor corredor : chegada) {
            System.out.println(corredor.descrever());
        }
    }
}

class Corredor implements Comparable<Corredor> {
    private String nome;
    private int tempo;

    Corredor(String nome, int tempo) {
        this.nome = nome;
        this.tempo = tempo;
    }

    @Override
    public int compareTo(Corredor outro) {
        return Integer.compare(tempo, outro.tempo);
    }

    String descrever() {
        return nome + ": " + tempo + "s";
    }
}
