// Exercício 5: Objeto sempre válido
//
// Um horário às 30h não existe. Se a classe nunca deixar um objeto assim
// nascer nem aparecer depois, ninguém mais precisa conferir.
//
// 1. O construtor deve recusar o que não estiver entre 0 e 23, lançando um
//    erro com a mensagem "não existe a hora " e o número. Use
//    IllegalArgumentException.
// 2. Ao adiantar, depois das 23h vem a 0h de novo.
//
// Saída esperada:
//   14h
//   recusado: não existe a hora 30
//   3h

class Ex005 {
    void main() {
        System.out.println(new Horario(14).descrever());

        try {
            System.out.println(new Horario(30).descrever());
        } catch (IllegalArgumentException erro) {
            System.out.println("recusado: " + erro.getMessage());
        }

        Horario voo = new Horario(22);
        voo.adiantar(5);
        System.out.println(voo.descrever());
    }
}

class Horario {
    private int hora;

    Horario(int hora) {
        if (hora < 0 || hora > 23) {
            throw new IllegalArgumentException("não existe a hora " + hora);
        }
        this.hora = hora;
    }

    void adiantar(int horas) {
        hora = (hora + horas) % 24;
    }

    String descrever() {
        return hora + "h";
    }
}
