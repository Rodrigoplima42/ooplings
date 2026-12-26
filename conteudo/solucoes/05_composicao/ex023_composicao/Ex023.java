// Exercício 23: Composição
//
// Um avião não é um motor: ele tem motores, e mais de um. Quando a frase certa
// é "tem", o caminho não é herdar, e sim guardar um objeto dentro do outro.
//
// 1. Faça Aviao deixar de herdar de Motor e guardar dois motores, o esquerdo e
//    o direito.
// 2. Ao ligar o avião, os dois motores ligam. A força dele é a soma das duas.
//
// Saída esperada:
//   Força parado: 0
//   Força ligado: 200

class Ex023 {
    void main() {
        Aviao aviao = new Aviao();
        System.out.println("Força parado: " + aviao.forca());

        aviao.ligar();
        System.out.println("Força ligado: " + aviao.forca());
    }
}

class Motor {
    private boolean ligado = false;

    void ligar() {
        ligado = true;
    }

    int forca() {
        return ligado ? 100 : 0;
    }
}

class Aviao {
    private Motor esquerdo = new Motor();
    private Motor direito = new Motor();

    void ligar() {
        esquerdo.ligar();
        direito.ligar();
    }

    int forca() {
        return esquerdo.forca() + direito.forca();
    }
}
