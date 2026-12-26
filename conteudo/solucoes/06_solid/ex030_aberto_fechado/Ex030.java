// Exercício 30: O: aberto e fechado
//
// O O de SOLID diz que o programa deve aceitar coisas novas sem que se mexa no
// que já funciona. Chegou a entrega por drone, e a conta do frete, cheia de
// if, não sabe o que fazer com ela.
//
// 1. Ponha frete(int peso) na interface Entrega e passe a conta de cada uma
//    para a própria classe.
// 2. O frete do drone é 3 vezes o peso.
// 3. A função calcular agora só pergunta à entrega.
//
// Saída esperada:
//   Correio: 18
//   Moto: 15
//   Drone: 12

class Ex030 {
    void main() {
        System.out.println("Correio: " + calcular(new Correio(), 4));
        System.out.println("Moto: " + calcular(new Moto(), 4));
        System.out.println("Drone: " + calcular(new Drone(), 4));
    }

    int calcular(Entrega entrega, int peso) {
        return entrega.frete(peso);
    }
}

interface Entrega {
    int frete(int peso);
}

class Correio implements Entrega {
    @Override
    public int frete(int peso) {
        return 10 + 2 * peso;
    }
}

class Moto implements Entrega {
    @Override
    public int frete(int peso) {
        return 15;
    }
}

class Drone implements Entrega {
    @Override
    public int frete(int peso) {
        return 3 * peso;
    }
}
