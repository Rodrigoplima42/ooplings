// Exercício 12: Herança
//
// Um mago é um personagem, com algo a mais. Ao herdar, a filha recebe tudo o
// que a mãe tem e só escreve a diferença.
//
// 1. O mago não sabe perder vida nem dizer como está, embora Personagem saiba.
//    Faça Mago herdar de Personagem.
// 2. Escreva no mago o que é só dele: curar, que soma 3 à vida.
//
// Saída esperada:
//   Vida: 6
//   Vida: 9

class Ex012 {
    void main() {
        Mago mago = new Mago();
        mago.receber(4);
        System.out.println(mago.estado());

        mago.curar();
        System.out.println(mago.estado());
    }
}

class Personagem {
    int vida = 10;

    void receber(int dano) {
        vida -= dano;
    }

    String estado() {
        return "Vida: " + vida;
    }
}

class Mago extends Personagem {
    void curar() {
        vida += 3;
    }
}
