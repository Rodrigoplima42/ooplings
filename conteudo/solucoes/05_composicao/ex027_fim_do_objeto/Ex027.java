// Exercício 27: O fim do objeto
//
// O que foi aberto precisa ser fechado, mesmo quando algo dá errado no meio.
// Aqui, o erro pula a linha que fecharia o arquivo.
//
// 1. Faça Arquivo implementar AutoCloseable e troque o nome de fechar() para
//    close().
// 2. Em processar, crie o arquivo dentro dos parênteses de um try. O Java o
//    fecha na saída, e a linha que o fechava pode sair.
//
// Saída esperada:
//   abriu
//   lendo
//   fechou
//   erro: o arquivo está vazio

class Ex027 {
    void main() {
        try {
            processar();
        } catch (IllegalStateException erro) {
            System.out.println("erro: " + erro.getMessage());
        }
    }

    void processar() {
        try (Arquivo arquivo = new Arquivo()) {
            arquivo.ler();
        }
    }
}

class Arquivo implements AutoCloseable {
    Arquivo() {
        System.out.println("abriu");
    }

    void ler() {
        System.out.println("lendo");
        throw new IllegalStateException("o arquivo está vazio");
    }

    @Override
    public void close() {
        System.out.println("fechou");
    }
}
