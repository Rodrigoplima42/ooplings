// Exercício 25: Coleção protegida
//
// A lista de alunos é private, mas quem está de fora consegue mudá-la mesmo
// assim. O private protege a variável, e não a lista para onde ela aponta.
//
// 1. ver_alunos() entrega a própria lista, por causa do &. Devolva uma cópia.
// 2. O construtor também recebe a lista com & e guarda só um atalho para ela.
//    Guarde a lista em si, sem o & no dado.
//
// Saída esperada:
//   No começo: 2
//   Depois que mexeram de fora: 2

#include <iostream>
#include <string>
#include <vector>

class Turma {
public:
    Turma(std::vector<std::string>& alunos) : alunos(alunos) {}

    std::vector<std::string>& ver_alunos() {
        return alunos;
    }

private:
    std::vector<std::string>& alunos;
};

int main() {
    std::vector<std::string> inscritos = {"Ana", "Bia"};
    Turma turma(inscritos);
    std::cout << "No começo: " << turma.ver_alunos().size() << "\n";

    inscritos.push_back("um nome a mais");
    turma.ver_alunos().push_back("outro nome a mais");
    std::cout << "Depois que mexeram de fora: " << turma.ver_alunos().size() << "\n";
}
