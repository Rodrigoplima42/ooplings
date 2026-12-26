// Exercício 19: Várias interfaces
//
// Uma classe pode cumprir mais de um combinado. O pato nada como o peixe, mas
// também voa.
//
// 1. O pato só prometeu nadar. Faça-o prometer também voar.
// 2. Escreva o voar dele, que devolve "o pato voa".
//
// Saída esperada:
//   o peixe nada e chega à margem
//   o pato nada e chega à margem
//   o pato voa e passa pelo muro

class Ex019 {
    void main() {
        Pato pato = new Pato();
        atravessarLago(new Peixe());
        atravessarLago(pato);
        pularMuro(pato);
    }

    void atravessarLago(Nadador nadador) {
        System.out.println(nadador.nadar() + " e chega à margem");
    }

    void pularMuro(Voador voador) {
        System.out.println(voador.voar() + " e passa pelo muro");
    }
}

interface Nadador {
    String nadar();
}

interface Voador {
    String voar();
}

class Peixe implements Nadador {
    @Override
    public String nadar() {
        return "o peixe nada";
    }
}

class Pato implements Nadador, Voador {
    @Override
    public String nadar() {
        return "o pato nada";
    }

    @Override
    public String voar() {
        return "o pato voa";
    }
}
