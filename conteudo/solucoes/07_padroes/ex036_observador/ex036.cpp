// Exercício 36: Observador (Observer)
//
// Quando sai um vídeo, o canal avisa quem se inscreveu. Ele não sabe quem são
// nem quantos: só guarda uma lista de quem quer ser avisado.
//
// 1. Guarde em Canal um vector de ponteiros para Inscrito.
// 2. inscrever acrescenta o endereço de um ao vector, e publicar chama avisar
//    em cada um.
//
// Saída esperada:
//   Ana viu: Bolo
//   Ana viu: Pão
//   Davi viu: Pão

#include <iostream>
#include <string>
#include <vector>

class Inscrito {
public:
    virtual ~Inscrito() = default;
    virtual void avisar(std::string video) = 0;
};

class Pessoa : public Inscrito {
public:
    Pessoa(std::string nome) : nome(nome) {}

    void avisar(std::string video) override {
        std::cout << nome << " viu: " << video << "\n";
    }

private:
    std::string nome;
};

class Canal {
public:
    void inscrever(Inscrito& novo) {
        inscritos.push_back(&novo);
    }

    void publicar(std::string video) {
        for (Inscrito* inscrito : inscritos) {
            inscrito->avisar(video);
        }
    }

private:
    std::vector<Inscrito*> inscritos;
};

int main() {
    Pessoa ana("Ana");
    Pessoa davi("Davi");

    Canal canal;
    canal.inscrever(ana);
    canal.publicar("Bolo");

    canal.inscrever(davi);
    canal.publicar("Pão");
}
