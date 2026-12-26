// Exercício 18: Interface
//
// Um e-mail e um SMS não têm nada em comum, a não ser saber enviar um aviso.
// Uma interface é esse combinado: diz o que a classe sabe fazer, e não como.
//
// 1. A função avisar aceita qualquer Avisador, mas Sms não prometeu ser um.
//    Faça-o implementar a interface.
// 2. O combinado pede um método enviar. Acerte o nome no Sms.
//
// Saída esperada:
//   e-mail para ana@exemplo.com: reunião às 9h
//   SMS para 5555-0101: reunião às 9h

class Ex018 {
    void main() {
        avisar(new Email("ana@exemplo.com"));
        avisar(new Sms("5555-0101"));
    }

    void avisar(Avisador avisador) {
        System.out.println(avisador.enviar("reunião às 9h"));
    }
}

interface Avisador {
    String enviar(String texto);
}

class Email implements Avisador {
    private String endereco;

    Email(String endereco) {
        this.endereco = endereco;
    }

    @Override
    public String enviar(String texto) {
        return "e-mail para " + endereco + ": " + texto;
    }
}

class Sms implements Avisador {
    private String numero;

    Sms(String numero) {
        this.numero = numero;
    }

    @Override
    public String enviar(String texto) {
        return "SMS para " + numero + ": " + texto;
    }
}
