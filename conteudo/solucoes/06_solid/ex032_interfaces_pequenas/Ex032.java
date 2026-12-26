// Exercício 32: I: interfaces pequenas
//
// O I de SOLID diz que ninguém deve ser obrigado a prometer o que não faz. A
// impressora simples só imprime, mas a interface Maquina exige que ela também
// digitalize.
//
// 1. Divida Maquina em duas interfaces: Impressora, com imprimir(), e
//    Digitalizadora, com digitalizar().
// 2. Simples cumpre só a primeira. Completa cumpre as duas.
//
// Saída esperada:
//   simples: imprimiu
//   completa: imprimiu
//   completa: digitalizou

class Ex032 {
    void main() {
        Simples simples = new Simples();
        Completa completa = new Completa();

        System.out.println("simples: " + simples.imprimir());
        System.out.println("completa: " + completa.imprimir());
        System.out.println("completa: " + completa.digitalizar());
    }
}

interface Impressora {
    String imprimir();
}

interface Digitalizadora {
    String digitalizar();
}

class Simples implements Impressora {
    @Override
    public String imprimir() {
        return "imprimiu";
    }
}

class Completa implements Impressora, Digitalizadora {
    @Override
    public String imprimir() {
        return "imprimiu";
    }

    @Override
    public String digitalizar() {
        return "digitalizou";
    }
}
