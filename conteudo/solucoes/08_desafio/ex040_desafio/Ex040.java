// Exercício 40: Desafio: a biblioteca
//
// O programa já usa uma biblioteca que ainda não existe. Escreva as classes
// que faltam, com o que você viu até aqui.
//
// 1. Item é abstrata. Guarda, em private, o título e se está emprestado, e tem
//    prazo(), que cada filha responde: Livro, 14 dias, e Filme, 3.
// 2. emprestar() de Item marca o item e devolve o prazo. Se já estiver
//    emprestado, lança IllegalStateException: "já está emprestado".
// 3. Biblioteca guarda os itens. Seu emprestar(titulo) acha o item e o
//    empresta. Se não há, lança IllegalStateException: "não existe aqui".
// 4. livres() diz quantos não estão emprestados.
//
// Saída esperada:
//   O Cortiço: 14 dias
//   Central do Brasil: 3 dias
//   O Cortiço: já está emprestado
//   Dom Casmurro: não existe aqui
//   Livres: 1

import java.util.ArrayList;
import java.util.List;

class Ex040 {
    void main() {
        Biblioteca biblioteca = new Biblioteca();
        biblioteca.guardar(new Livro("O Cortiço"));
        biblioteca.guardar(new Livro("Iracema"));
        biblioteca.guardar(new Filme("Central do Brasil"));

        pedir(biblioteca, "O Cortiço");
        pedir(biblioteca, "Central do Brasil");
        pedir(biblioteca, "O Cortiço");
        pedir(biblioteca, "Dom Casmurro");
        System.out.println("Livres: " + biblioteca.livres());
    }

    void pedir(Biblioteca biblioteca, String titulo) {
        try {
            System.out.println(titulo + ": " + biblioteca.emprestar(titulo) + " dias");
        } catch (IllegalStateException erro) {
            System.out.println(titulo + ": " + erro.getMessage());
        }
    }
}

abstract class Item {
    private String titulo;
    private boolean emprestado = false;

    Item(String titulo) {
        this.titulo = titulo;
    }

    protected abstract int prazo();

    boolean temTitulo(String procurado) {
        return titulo.equals(procurado);
    }

    boolean livre() {
        return !emprestado;
    }

    int emprestar() {
        if (emprestado) {
            throw new IllegalStateException("já está emprestado");
        }
        emprestado = true;
        return prazo();
    }
}

class Livro extends Item {
    Livro(String titulo) {
        super(titulo);
    }

    @Override
    protected int prazo() {
        return 14;
    }
}

class Filme extends Item {
    Filme(String titulo) {
        super(titulo);
    }

    @Override
    protected int prazo() {
        return 3;
    }
}

class Biblioteca {
    private List<Item> itens = new ArrayList<>();

    void guardar(Item item) {
        itens.add(item);
    }

    int emprestar(String titulo) {
        for (Item item : itens) {
            if (item.temTitulo(titulo)) {
                return item.emprestar();
            }
        }
        throw new IllegalStateException("não existe aqui");
    }

    int livres() {
        int total = 0;
        for (Item item : itens) {
            if (item.livre()) {
                total++;
            }
        }
        return total;
    }
}
