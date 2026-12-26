// Exercício 13: Construtor da mãe
//
// Um livro é um produto com autor. O nome e o preço são private em Produto,
// então só o construtor dele consegue guardá-los.
//
// 1. O construtor de Livro só cuida do autor. Passe o nome e o preço para o
//    construtor da mãe, com super(...), na primeira linha.
//
// Saída esperada:
//   Caderno: 12 reais
//   Dom Casmurro: 30 reais, de Machado de Assis

class Ex013 {
    void main() {
        Produto caderno = new Produto("Caderno", 12);
        System.out.println(caderno.etiqueta());

        Livro livro = new Livro("Dom Casmurro", 30, "Machado de Assis");
        System.out.println(livro.etiqueta() + ", de " + livro.autor);
    }
}

class Produto {
    private String nome;
    private int preco;

    Produto(String nome, int preco) {
        this.nome = nome;
        this.preco = preco;
    }

    String etiqueta() {
        return nome + ": " + preco + " reais";
    }
}

class Livro extends Produto {
    String autor;

    Livro(String nome, int preco, String autor) {
        super(nome, preco);
        this.autor = autor;
    }
}
