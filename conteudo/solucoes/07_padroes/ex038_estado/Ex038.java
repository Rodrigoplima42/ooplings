// Exercício 38: Estado (State)
//
// A mesma catraca responde diferente se está travada ou livre. Cada situação
// vira uma classe, e a catraca repassa o pedido para a situação em que está.
//
// 1. Faça moeda() e empurrar() da Catraca repassarem o pedido ao estado,
//    entregando a própria catraca: this.
// 2. Quem empurra uma catraca livre passa, e ela trava de novo. Falta isso em
//    Livre.
//
// Saída esperada:
//   empurrar: travada
//   moeda: liberou
//   moeda: já estava livre
//   empurrar: passou
//   empurrar: travada

class Ex038 {
    void main() {
        Catraca catraca = new Catraca();
        System.out.println("empurrar: " + catraca.empurrar());
        System.out.println("moeda: " + catraca.moeda());
        System.out.println("moeda: " + catraca.moeda());
        System.out.println("empurrar: " + catraca.empurrar());
        System.out.println("empurrar: " + catraca.empurrar());
    }
}

interface Estado {
    String moeda(Catraca catraca);
    String empurrar(Catraca catraca);
}

class Travada implements Estado {
    @Override
    public String moeda(Catraca catraca) {
        catraca.mudar(new Livre());
        return "liberou";
    }

    @Override
    public String empurrar(Catraca catraca) {
        return "travada";
    }
}

class Livre implements Estado {
    @Override
    public String moeda(Catraca catraca) {
        return "já estava livre";
    }

    @Override
    public String empurrar(Catraca catraca) {
        catraca.mudar(new Travada());
        return "passou";
    }
}

class Catraca {
    private Estado estado = new Travada();

    void mudar(Estado novo) {
        estado = novo;
    }

    String moeda() {
        return estado.moeda(this);
    }

    String empurrar() {
        return estado.empurrar(this);
    }
}
