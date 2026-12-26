"""O que cada erro do Java quer dizer, em português."""

# Vale a primeira que combinar com "código: mensagem", então as mais específicas vêm antes.
EXPLICACOES = [
    (
        r"^type\.doesnt\.take\.params: ",
        """
Você passou um tipo entre < e >, mas essa classe não é genérica. Para ser, falta um <T> depois do
nome dela.
""",
    ),
    (
        r"^(override\.meth|override\.meth\.doesnt\.throw): ",
        """
A mãe fechou esse método com final, então a filha não pode trocá-lo. Apague a versão da filha
ou, se a troca fizer sentido, tire o final da mãe.
""",
    ),
    (
        r"^cant\.inherit\.from\.final: ",
        """
Essa classe é final (ou um record, ou um enum), então não pode ter filhas.
""",
    ),
    (
        r"^cant\.inherit\.from\.sealed: ",
        """
Uma interface ou classe sealed diz, em permits, quem pode herdar dela. Essa não está na lista.
""",
    ),
    (
        r"^abstract\.meth\.cant\.have\.body: ",
        """
Um método abstract não tem corpo: troque as chaves e o que há nelas por um ponto e vírgula.
""",
    ),
    (
        r"^missing\.meth\.body\.or\.decl\.abstract: ",
        """
Falta o corpo do método, entre chaves. Só um método abstract ou de uma interface termina em
ponto e vírgula.
""",
    ),
    (
        r"^no\.intf\.expected\.here: ",
        """
Depois de extends, uma classe só aceita outra classe. Uma interface vem depois de implements.
""",
    ),
    (
        r"^intf\.expected\.here: ",
        """
Aqui só cabe uma interface. Uma classe só pode ser mãe de outra classe, com extends.
""",
    ),
    (
        r"^(cant\.ref\.before\.ctor\.called|call\.must\.only\.appear\.in\.ctor|ctor\.calls\.not\.allowed\.here): ",
        """
A parte da mãe ainda não foi construída nesse ponto. O super(...) precisa vir antes de tudo o
que usa este objeto.
""",
    ),
    (
        r"^abstract\.cant\.be\.accessed\.directly: ",
        """
Na mãe esse método é abstract: não tem corpo, então não há o que chamar com super.
""",
    ),
    (
        r"^override\.incompatible\.ret: ",
        """
A filha só pode trocar o método se devolver o mesmo tipo que a mãe, ou uma filha dele.
""",
    ),
    (
        r"^override\.static: ",
        """
Um método é da classe (static) e o outro é do objeto, então um não pode tomar o lugar do outro.
""",
    ),
    (
        r"^cyclic\.inheritance: ",
        """
Uma classe não pode ser filha dela mesma, nem de uma filha sua. Confira os extends.
""",
    ),
    (
        r"^mod\.not\.allowed\.here: ",
        """
Essa palavra não pode ser usada nesse lugar. Em uma interface, por exemplo, os dados e os
métodos do combinado são sempre public.
""",
    ),
    (
        r"^types\.incompatible: ",
        """
As duas interfaces trazem pronto um método com o mesmo nome, e o Java não escolhe. Escreva o
seu na classe.
""",
    ),
    (
        r"^record\.cannot\.declare\.instance\.fields: ",
        """
Em um record, todos os dados ficam na primeira linha, entre os parênteses.
""",
    ),
    (
        r"^enum\.cant\.be\.instantiated: ",
        """
Os valores de um enum são só os que estão na lista dele. Não se cria outro com new.
""",
    ),
    (
        r"^\w*ClassCastException: .*java\.lang\.Comparable",
        """
Para ordenar, o Java precisa saber comparar dois desses objetos. A classe deve implementar
Comparable e ter um compareTo.
""",
    ),
    (
        r"^expected\d?: ';' expected$",
        """
O Java esperava que a instrução acabasse nesse ponto. Quase sempre falta um
ponto e vírgula. Se não for isso, há algo na linha que não é código Java.
""",
    ),
    (
        r"^(expected|expected2|expected3|expected4): ",
        """
O compilador esperava outro símbolo nesse ponto. Olhe um pouco antes de onde ele
aponta: costuma faltar ou sobrar algo como ; ) } ou um nome.
""",
    ),
    (
        r"^(illegal\.start\.of\.expr|illegal\.start\.of\.type|illegal\.start\.of\.stmt): ",
        """
O compilador esperava um valor ou o começo de uma instrução e achou algo que não
encaixa. Procure um símbolo trocado ou sobrando ali perto.
""",
    ),
    (
        r"^not\.stmt: ",
        """
Isso sozinho não faz nada, então não vale como instrução. Uma instrução precisa
agir: atribuir um valor, chamar um método, declarar uma variável...
""",
    ),
    (
        r"^premature\.eof: ",
        """
O arquivo acabou antes da hora. Quase sempre falta fechar uma chave }.
""",
    ),
    (
        r"^(cant\.resolve|cant\.resolve\.location|cant\.resolve\.args|cant\.resolve\.location\.args): ",
        """
O Java não conhece esse nome. Causas comuns: foi digitado diferente (maiúsculas e
minúsculas contam), nunca foi declarado, só existe dentro de outro bloco { } ou não
faz parte desse tipo de objeto.
""",
    ),
    (
        r"^doesnt\.exist: ",
        """
O Java leu o que vem antes do ponto como nome de pacote e não achou esse pacote.
Confira a grafia: nomes de classe começam com letra maiúscula.
""",
    ),
    (
        r"^prob\.found\.req: ",
        """
Os tipos não combinam: um valor de um tipo foi parar onde o Java esperava outro.
A mensagem diz primeiro o tipo que chegou e depois o tipo esperado.
""",
    ),
    (
        r"^type\.found\.req: ",
        """
Aqui não cabe esse tipo. Entre < > só entram tipos de objeto, e não primitivos
como int ou double.
""",
    ),
    (
        r"^var\.might\.not\.have\.been\.initialized: ",
        """
A variável foi declarada, mas pode chegar a essa linha sem nenhum valor. O Java
não inventa um valor inicial para variáveis locais.
""",
    ),
    (
        r"^already\.defined: ",
        """
Já existe algo com esse nome neste mesmo lugar. Para mudar o valor de uma
variável, não repita o tipo.
""",
    ),
    (
        r"^cant\.assign\.val\.to\.var: ",
        """
Essa variável é final: recebe um valor uma vez e nunca mais muda.
""",
    ),
    (
        r"^int\.number\.too\.large: ",
        """
O número não cabe em um int, que vai até cerca de 2 bilhões. Um número escrito
sem sufixo é sempre lido como int.
""",
    ),
    (
        r"^cant\.infer\.local\.var\.type: ",
        """
Com var, o Java descobre o tipo olhando o valor. Sem um valor na mesma linha,
ele não tem de onde tirar o tipo.
""",
    ),
    (
        r"^unclosed\.str\.lit: ",
        """
Um texto entre aspas comuns precisa abrir e fechar na mesma linha.
""",
    ),
    (
        r"^unclosed\.char\.lit: ",
        """
Aspas simples guardam exatamente um caractere. Para textos, use aspas duplas.
""",
    ),
    (
        r"^illegal\.esc\.char: ",
        """
Dentro de um texto, a barra invertida começa um código especial, como \\n. Essa
combinação não existe.
""",
    ),
    (
        r"^missing\.ret\.stmt: ",
        """
O método prometeu devolver um valor, mas há um caminho que chega ao fim sem
passar por um return.
""",
    ),
    (
        r"^unreachable\.stmt: ",
        """
Essa linha nunca seria executada: algo antes dela, como um return, já encerra
o caminho.
""",
    ),
    (
        r"^void\.not\.allowed\.here: ",
        """
Você está usando o resultado de um método que é void, ou seja, que não devolve
nada.
""",
    ),
    (
        r"^invalid\.meth\.decl\.ret\.type\.req: ",
        """
Falta dizer o que o método devolve antes do nome dele. Se não devolve nada,
é void.
""",
    ),
    (
        r"^(cant\.apply\.symbol|cant\.apply\.symbols): ",
        """
O método ou construtor existe, mas não com esses argumentos. Compare a quantidade,
a ordem e os tipos do que você passou com o que ele pede.
""",
    ),
    (
        r"^cant\.apply\.diamond\.1: ",
        """
O Java não conseguiu montar esse tipo genérico. Veja se a classe declara
mesmo um parâmetro de tipo, como em Classe<T>.
""",
    ),
    (
        r"^wrong\.number\.type\.args: ",
        """
A quantidade de tipos entre < > não bate com a que a classe declara.
""",
    ),
    (
        r"^cant\.apply\.type\.args: ",
        """
Você passou um tipo entre < >, mas essa classe não declara nenhum parâmetro
de tipo.
""",
    ),
    (
        r"^(operator\.cant\.be\.applied|operator\.cant\.be\.applied\.1|incomparable\.types): ",
        """
Esse operador não funciona com esses tipos. Confira se é o operador certo e de que
tipo é cada lado.
""",
    ),
    (
        r"^report\.access: ",
        """
Esse membro é private: só o código da própria classe pode usá-lo. Procure um
método da classe que faça o que você quer.
""",
    ),
    (
        r"^non-static\.cant\.be\.ref: ",
        """
Isso pertence a cada objeto, mas está sendo usado sem objeto nenhum. Ou chame
por um objeto, ou declare como static.
""",
    ),
    (
        r"^does\.not\.override\.abstract: ",
        """
A classe prometeu ter um método (por causa do extends ou do implements), mas
ainda não o escreveu.
""",
    ),
    (
        r"^abstract\.cant\.be\.instantiated: ",
        """
Uma classe abstrata ou interface é um molde incompleto: não dá para usar new
nela, só em uma classe que a complete.
""",
    ),
    (
        r"^method\.does\.not\.override\.superclass: ",
        """
O @Override avisa que o método substitui um herdado, mas não há nenhum com esse
nome e esses parâmetros. Costuma ser erro de digitação.
""",
    ),
    (
        r"^override\.weaker\.access: ",
        """
Todo método de interface é público, e a sua versão não pode ser mais restrita
do que isso.
""",
    ),
    (
        r"^(not\.exhaustive|not\.exhaustive\.statement): ",
        """
Um switch que devolve valor precisa ter resposta para todos os casos possíveis.
Algum ficou de fora: adicione o que falta ou um default.
""",
    ),
    (
        r"^unreported\.exception\.need\.to\.catch\.or\.throw: ",
        """
Isso pode lançar uma exceção que o Java obriga você a tratar: capture com
try/catch ou avise na assinatura do método com throws.
""",
    ),
    (
        r"^try\.without\.catch\.finally\.or\.resource\.decls: ",
        """
Um try sozinho não serve para nada: ele precisa de um catch, de um finally ou
de um recurso entre parênteses.
""",
    ),
    (
        r"^cant\.ref\.non\.effectively\.final\.var: ",
        """
Uma lambda só pode usar variáveis de fora que nunca mudam de valor. Essa muda.
""",
    ),
    (
        r"^foreach\.not\.applicable\.to\.type: ",
        """
O for (x : coisa) só percorre arrays, coleções e classes que implementam Iterable, e isso não é
nenhum dos três.
""",
    ),
    (
        r"^else\.without\.if: ",
        """
Esse else ficou sem par. Veja se as chaves do if fecham no lugar certo.
""",
    ),
    (
        r"^class\.public\.should\.be\.in\.file: ",
        """
Uma classe pública precisa ter o mesmo nome do arquivo.
""",
    ),
    (
        r"^\w*NullPointerException: ",
        """
Você usou uma variável que vale null, ou seja, que não aponta para objeto nenhum.
A mensagem diz qual foi.
""",
    ),
    (
        r"^\w*IndexOutOfBoundsException: ",
        """
Você pediu uma posição que não existe. As posições começam em 0, então a última
é o tamanho menos 1.
""",
    ),
    (
        r"^\w*StackOverflowError: ",
        """
Um método ficou chamando a si mesmo sem parar até acabar a memória da pilha.
""",
    ),
    (
        r"^\w*NumberFormatException: ",
        """
O programa tentou converter para número um texto que não é um número.
""",
    ),
    (
        r"^\w*IllegalFormatConversionException: ",
        """
Um código da formatação não combina com o valor: %d é para inteiros, %s para textos.
""",
    ),
    (
        r"^\w*UnsupportedOperationException: ",
        """
Esse objeto não aceita a operação. O caso típico é tentar mudar uma lista imutável.
""",
    ),
    (
        r"^\w*ConcurrentModificationException: ",
        """
A lista foi alterada enquanto um for a percorria.
""",
    ),
    (
        r"^\w*NoSuchElementException: ",
        """
Você pediu um elemento de onde não havia nenhum.
""",
    ),
    (
        r"^\w*ClassCastException: ",
        """
O objeto não é do tipo para o qual você tentou convertê-lo.
""",
    ),
    (
        r"^\w*ArithmeticException: ",
        """
Conta impossível. Quase sempre é uma divisão inteira por zero.
""",
    ),
    (
        r"^\w*OutOfMemoryError: ",
        """
A memória acabou. Costuma ser uma lista que cresce dentro de um laço sem fim.
""",
    ),
    (
        r"^(IllegalArgument|IllegalState)Exception: ",
        """
Um método recebeu um valor que não aceita, ou foi chamado na hora errada, e avisou
lançando uma exceção. A mensagem diz o motivo.
""",
    ),
    (
        r"^\w+(Exception|Error): ",
        """
Uma exceção parou o programa, e nenhum catch a segurou. A mensagem diz qual foi.
""",
    ),
]
