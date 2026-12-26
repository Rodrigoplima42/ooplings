// Exercício 33: D: receber em vez de criar
//
// O D de SOLID diz que uma classe deve depender de uma promessa, e não de uma
// classe pronta. O Cadastro cria um Email por conta própria, e não há como
// fazê-lo avisar por SMS.
//
// 1. Escreva a interface Canal, com void enviar(String nome), e faça Email e
//    Sms a cumprirem.
// 2. O Cadastro recebe um Canal no construtor, em vez de criar um Email.
//
// Saída esperada:
//   e-mail para Ana
//   SMS para Davi

class Ex033 {
    void main() {
        new Cadastro(new Email()).inscrever("Ana");
        new Cadastro(new Sms()).inscrever("Davi");
    }
}

interface Canal {
    void enviar(String nome);
}

class Cadastro {
    private Canal canal;

    Cadastro(Canal canal) {
        this.canal = canal;
    }

    void inscrever(String nome) {
        canal.enviar(nome);
    }
}

class Email implements Canal {
    @Override
    public void enviar(String nome) {
        System.out.println("e-mail para " + nome);
    }
}

class Sms implements Canal {
    @Override
    public void enviar(String nome) {
        System.out.println("SMS para " + nome);
    }
}
