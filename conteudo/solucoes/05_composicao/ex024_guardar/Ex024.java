// Exercício 24: Guardar em vez de herdar
//
// Esta lista deveria contar tudo o que entra nela, mas conta demais. O
// adicionarTodos da mãe chama o adicionar, que a filha trocou, e cada item é
// contado duas vezes. Quem herda depende até do que a mãe faz por dentro.
//
// 1. Faça ListaContada deixar de herdar de Lista e guardar uma dentro de si.
// 2. Os métodos dela repassam o pedido para essa lista. Escreva também
//    tamanho(), que antes vinha da mãe.
//
// Saída esperada:
//   Na lista: 4
//   Contados: 4

import java.util.ArrayList;
import java.util.List;

class Ex024 {
    void main() {
        ListaContada lista = new ListaContada();
        lista.adicionar("pão");
        lista.adicionarTodos(List.of("leite", "café", "ovos"));

        System.out.println("Na lista: " + lista.tamanho());
        System.out.println("Contados: " + lista.contados());
    }
}

class Lista {
    private List<String> itens = new ArrayList<>();

    void adicionar(String item) {
        itens.add(item);
    }

    void adicionarTodos(List<String> novos) {
        for (String item : novos) {
            adicionar(item);
        }
    }

    int tamanho() {
        return itens.size();
    }
}

class ListaContada {
    private Lista lista = new Lista();
    private int contados = 0;

    void adicionar(String item) {
        contados++;
        lista.adicionar(item);
    }

    void adicionarTodos(List<String> novos) {
        contados += novos.size();
        lista.adicionarTodos(novos);
    }

    int tamanho() {
        return lista.tamanho();
    }

    int contados() {
        return contados;
    }
}
