// Exercício 28: Classe genérica
//
// Uma caixa funciona igual para qualquer coisa que se guarde nela. Em vez de
// uma classe para textos e outra para números, o tipo vira um parâmetro da
// classe.
//
// 1. O programa quer uma caixa de texto e outra de número. Faça a classe ser
//    Caixa<T> e use T no lugar de String.
//
// Saída esperada:
//   Na carta: feliz aniversário
//   Na idade: 30
//   Um ano depois: 31

class Ex028 {
    void main() {
        Caixa<String> carta = new Caixa<>("feliz aniversário");
        System.out.println("Na carta: " + carta.abrir());

        Caixa<Integer> idade = new Caixa<>(30);
        System.out.println("Na idade: " + idade.abrir());

        idade.trocar(idade.abrir() + 1);
        System.out.println("Um ano depois: " + idade.abrir());
    }
}

class Caixa {
    private String conteudo;

    Caixa(String conteudo) {
        this.conteudo = conteudo;
    }

    String abrir() {
        return conteudo;
    }

    void trocar(String novo) {
        conteudo = novo;
    }
}
