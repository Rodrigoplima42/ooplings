// Exercício 3: Polimorfismo
//
// O laço não sabe qual animal está na lista: só pede o som. Cada classe
// responde do seu jeito, e a que não tem um som próprio usa o da mãe.
//
// 1. O gato deveria miar, mas responde com o silêncio da mãe. Conserte sem
//    mexer no laço.
// 2. Escreva também o som do cão, que é "au au".
// 3. Ponha @Override em cima dos dois métodos. Com ele, o Java confere se a
//    mãe tem mesmo um método igual.
//
// Saída esperada:
//   Mia: miau
//   Rex: au au
//   Nemo: (silêncio)

class Ex003 {
    void main() {
        Animal[] animais = {new Gato("Mia"), new Cao("Rex"), new Peixe("Nemo")};
        for (Animal animal : animais) {
            System.out.println(animal.nome + ": " + animal.som());
        }
    }
}

class Animal {
    String nome;

    Animal(String nome) {
        this.nome = nome;
    }

    String som() {
        return "(silêncio)";
    }
}

class Gato extends Animal {
    Gato(String nome) {
        super(nome);
    }

    @Override
    String som() {
        return "miau";
    }
}

class Cao extends Animal {
    Cao(String nome) {
        super(nome);
    }

    @Override
    String som() {
        return "au au";
    }
}

class Peixe extends Animal {
    Peixe(String nome) {
        super(nome);
    }
}
