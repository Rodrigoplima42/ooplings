// Exercício 35: Fábrica (Factory)
//
// O programa recebe o nome de um arquivo e precisa do objeto que sabe abri-lo.
// Uma fábrica é o lugar que decide qual classe criar. O resto do programa só
// vê o resultado.
//
// 1. Complete Leitores.para: nome que termina em .png dá uma Imagem, e em
//    .mp3, um Som.
// 2. Para qualquer outro, lance IllegalArgumentException com o texto "não sei
//    abrir".
//
// Saída esperada:
//   praia.png: mostra a imagem
//   chuva.mp3: toca o som
//   lista.xyz: não sei abrir

class Ex035 {
    void main() {
        for (String nome : new String[] {"praia.png", "chuva.mp3", "lista.xyz"}) {
            try {
                System.out.println(nome + ": " + Leitores.para(nome).abrir());
            } catch (IllegalArgumentException erro) {
                System.out.println(nome + ": " + erro.getMessage());
            }
        }
    }
}

interface Leitor {
    String abrir();
}

class Imagem implements Leitor {
    @Override
    public String abrir() {
        return "mostra a imagem";
    }
}

class Som implements Leitor {
    @Override
    public String abrir() {
        return "toca o som";
    }
}

class Leitores {
    static Leitor para(String nome) {
        if (nome.endsWith(".png")) {
            return new Imagem();
        }
        if (nome.endsWith(".mp3")) {
            return new Som();
        }
        throw new IllegalArgumentException("não sei abrir");
    }
}
