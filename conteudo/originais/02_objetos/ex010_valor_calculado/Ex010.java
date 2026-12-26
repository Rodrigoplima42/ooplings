// Exercício 10: Valor calculado
//
// A área depende da largura e da altura. Se ela for guardada, vai ficar velha
// assim que uma das duas mudar.
//
// 1. A sala foi alargada, mas a área continua a de antes. Faça area() calcular
//    na hora, em vez de devolver um valor guardado, e apague o dado que
//    sobrou.
//
// Saída esperada:
//   Área: 12
//   Depois de alargar: 18

class Ex010 {
    void main() {
        Sala sala = new Sala(4, 3);
        System.out.println("Área: " + sala.area());

        sala.alargar(2);
        System.out.println("Depois de alargar: " + sala.area());
    }
}

class Sala {
    private int largura;
    private int altura;
    private int area;

    Sala(int largura, int altura) {
        this.largura = largura;
        this.altura = altura;
        area = largura * altura;
    }

    void alargar(int metros) {
        largura += metros;
    }

    int area() {
        return area;
    }
}
