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

#include <iostream>
#include <string>
#include <vector>

class Lista {
public:
    virtual void adicionar(std::string item) {
        itens.push_back(item);
    }

    virtual void adicionar_todos(std::vector<std::string> novos) {
        for (std::string item : novos) {
            adicionar(item);
        }
    }

    int tamanho() const {
        return itens.size();
    }

private:
    std::vector<std::string> itens;
};

class ListaContada {
public:
    void adicionar(std::string item) {
        contados_++;
        lista.adicionar(item);
    }

    void adicionar_todos(std::vector<std::string> novos) {
        contados_ += novos.size();
        lista.adicionar_todos(novos);
    }

    int tamanho() const {
        return lista.tamanho();
    }

    int contados() const {
        return contados_;
    }

private:
    Lista lista;
    int contados_ = 0;
};

int main() {
    ListaContada lista;
    lista.adicionar("pão");
    lista.adicionar_todos({"leite", "café", "ovos"});

    std::cout << "Na lista: " << lista.tamanho() << "\n";
    std::cout << "Contados: " << lista.contados() << "\n";
}
