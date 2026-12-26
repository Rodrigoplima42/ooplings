"""O que cada erro do C# quer dizer, em português."""

# Vale a primeira que combinar com "código: mensagem", então as mais específicas vêm antes.
EXPLICACOES = [
    (
        r"^CS0070: ",
        """
Fora da classe, só dá para assinar um evento, com +=, ou deixar de assinar, com -=. Quem o
dispara é a própria classe.
""",
    ),
    (
        r"^CS031[0-5]: ",
        """
Esse tipo não cumpre o que a classe genérica pede depois de where. A mensagem diz o que falta.
""",
    ),
    (
        r"^CS0712: ",
        """
Uma classe static não tem objetos. Chame os métodos pelo nome dela.
""",
    ),
    (
        r"^CS9035: ",
        """
Uma propriedade required precisa receber um valor na criação do objeto, entre as chaves que vêm
depois do new.
""",
    ),
    (
        r"^InvalidOperationException: (Failed to compare|Falha ao comparar)",
        """
Para ordenar, o C# precisa saber comparar dois desses objetos. A classe deve implementar
IComparable e ter um CompareTo.
""",
    ),
    (
        r"^InvalidOperationException: Collection was modified",
        """
A coleção foi alterada enquanto um foreach a percorria.
""",
    ),
    (
        r"^InvalidOperationException: Sequence contains",
        """
Você pediu um item, mas não havia nenhum que servisse (ou, com Single, havia mais de
um).
""",
    ),
    (
        r"^CS0815: .*void",
        """
Esse método é void, ou seja, não devolve nada. Não há resultado para guardar.
""",
    ),
    (
        r"""^(CS0029|CS0266|CS1503): .*["'‘](void)["'’] \w+ ["'‘](.+?)["'’]""",
        """
Você está usando o resultado de um método que é void, ou seja, que não devolve nada.
""",
    ),
    (
        r"""^(CS0029|CS0266|CS1503): .*["'‘](string)["'’] \w+ ["'‘](int|long|double|decimal)["'’]""",
        """
Um texto não vira número sozinho, mesmo que só tenha dígitos. Para converter, use o
Parse do tipo, como em int.Parse(texto).
""",
    ),
    (
        r"""^(CS0029|CS0266|CS1503): .*["'‘](int)["'’] \w+ ["'‘](bool)["'’]""",
        """
Aqui cabia uma pergunta, que dá true ou false, mas veio um número. Em uma condição,
veja se você não usou =, que guarda, no lugar de ==, que compara.
""",
    ),
    (
        r"""^(CS0029|CS0266|CS1503): .*["'‘](double|decimal|long|float)["'’] \w+ ["'‘](int)["'’]""",
        """
Esse número pode não caber em um int, porque tem casas decimais ou é grande demais.
Mude o tipo da variável ou, se aceita perder uma parte, converta com (int).
""",
    ),
    (
        r"^(CS0029|CS0266|CS1503): .*",
        """
Os tipos não combinam: um valor de um tipo foi parar onde o C# esperava outro. A
mensagem diz primeiro o tipo que chegou e depois o tipo esperado.
""",
    ),
    (
        r"^NullReferenceException: ",
        """
Você usou algo que vale null, ou seja, que não aponta para objeto nenhum.
""",
    ),
    (
        r"^IndexOutOfRangeException: ",
        """
Você pediu uma posição que não existe. As posições começam em 0, então a última é o
tamanho menos 1.
""",
    ),
    (
        r"^ArgumentOutOfRangeException: ",
        """
Você passou um número fora do que é possível, como uma posição que não existe na
lista ou um pedaço maior do que o texto.
""",
    ),
    (
        r"^StackOverflowException: ",
        """
Um método ficou chamando a si mesmo sem parar até acabar a memória da pilha.
""",
    ),
    (
        r"^FormatException: ",
        """
O programa tentou converter para número um texto que não é um número.
""",
    ),
    (
        r"^OverflowException: ",
        """
O número não cabe no tipo de destino.
""",
    ),
    (
        r"^KeyNotFoundException: ",
        """
Você pediu ao dicionário uma chave que não está lá.
""",
    ),
    (
        r"^InvalidOperationException: ",
        """
O objeto não aceita essa operação no estado em que está.
""",
    ),
    (
        r"^NotSupportedException: ",
        """
Esse objeto não aceita a operação. O caso típico é mudar o tamanho de algo fixo.
""",
    ),
    (
        r"^NotImplementedException: ",
        """
O programa chegou a um pedaço que ainda não foi escrito.
""",
    ),
    (
        r"^InvalidCastException: ",
        """
O objeto não é do tipo para o qual você tentou convertê-lo.
""",
    ),
    (
        r"^DivideByZeroException: ",
        """
Conta impossível: uma divisão inteira por zero.
""",
    ),
    (
        r"^ArgumentNullException: ",
        """
Um método recebeu null onde precisava de um valor.
""",
    ),
    (
        r"^ArgumentException: ",
        """
Um método recebeu um valor que não aceita, e avisou lançando uma exceção.
""",
    ),
    (
        r"^OutOfMemoryException: ",
        """
A memória acabou. Costuma ser uma lista ou um texto que cresce em um laço sem fim.
""",
    ),
    (
        r"^CS1002: ",
        """
O C# esperava que a instrução acabasse nesse ponto. Quase sempre falta um ponto e
vírgula. Se não for isso, há algo na linha que não é código C#.
""",
    ),
    (
        r"^(CS1003|CS1001|CS1026|CS1514|CS1515|CS1031|CS1073): ",
        """
O compilador esperava outra coisa nesse ponto. Olhe um pouco antes de onde ele
aponta: costuma faltar ou sobrar um símbolo, uma aspa ou um nome.
""",
    ),
    (
        r"^(CS1525|CS1519|CS1056|CS8124): ",
        """
O compilador achou algo que não encaixa nesse lugar. Procure um símbolo trocado,
sobrando ou faltando ali perto.
""",
    ),
    (
        r"^CS1513: ",
        """
O arquivo acabou antes da hora. Quase sempre falta fechar uma chave }.
""",
    ),
    (
        r"^CS1022: ",
        """
Sobrou alguma coisa depois do fim. Quase sempre há uma chave } a mais.
""",
    ),
    (
        r"^CS1035: ",
        """
Um comentário foi aberto com /* e nunca foi fechado com */.
""",
    ),
    (
        r"^(CS1010|CS1039): ",
        """
Um texto entre aspas comuns precisa abrir e fechar na mesma linha.
""",
    ),
    (
        r"^(CS1011|CS1012): ",
        """
Aspas simples guardam exatamente um caractere. Para textos, use aspas duplas.
""",
    ),
    (
        r"^CS1009: ",
        """
Dentro de um texto, a barra invertida começa um código especial, como \\n. Essa
combinação não existe.
""",
    ),
    (
        r"^CS1524: ",
        """
Um try sozinho não serve para nada: ele precisa de um catch ou de um finally depois.
""",
    ),
    (
        r"^CS8641: ",
        """
Esse else ficou sem par. Veja se as chaves do if fecham no lugar certo.
""",
    ),
    (
        r"^CS1529: ",
        """
As linhas de using vêm antes de qualquer outro código do arquivo.
""",
    ),
    (
        r"^CS8803: ",
        """
As instruções soltas vêm antes das classes e dos outros tipos. Passe esta parte para
cima.
""",
    ),
    (
        r"^CS1520: ",
        """
Falta dizer o que o método devolve antes do nome dele. Se não devolve nada, é void.
Se era para ser um construtor, o nome precisa ser igual ao da classe.
""",
    ),
    (
        r"^(CS0106|CS0116): ",
        """
Isso não pode ficar nesse lugar. Um public ou private, por exemplo, só vale dentro de
uma classe. Veja também se as chaves fecham onde deviam.
""",
    ),
    (
        r"^CS5001: ",
        """
O C# não achou nenhuma instrução para executar. O arquivo está vazio, ou tudo nele
virou comentário ou definição de classe.
""",
    ),
    (
        r"^CS0201: ",
        """
Isso sozinho não faz nada, então não vale como instrução. Uma instrução precisa agir:
guardar um valor, chamar um método, declarar uma variável...
""",
    ),
    (
        r"^(CS0270|CS0650): ",
        """
O tamanho do array não entra no tipo da variável, e sim no new: int[] a = new int[3];
""",
    ),
    (
        r"^CS0103: ",
        """
O C# não conhece esse nome neste ponto. Causas comuns: foi digitado diferente
(maiúsculas e minúsculas contam), nunca foi declarado ou só existe dentro de outro
bloco { }.
""",
    ),
    (
        r"^(CS0246|CS0234): ",
        """
O C# não conhece esse tipo. Ou o nome foi digitado diferente, ou falta uma linha de
using no começo do arquivo, ou o tipo ainda não foi criado.
""",
    ),
    (
        r"^(CS1061|CS0117|CS1929): ",
        """
Esse tipo não tem nada com esse nome. Confira a grafia e de que tipo é o que vem antes
do ponto.
""",
    ),
    (
        r"^(CS0118|CS0119): ",
        """
Esse nome existe, mas é de outra espécie: um tipo no lugar de um valor, ou o contrário.
""",
    ),
    (
        r"^CS1955: ",
        """
Isso não é um método, então não leva parênteses.
""",
    ),
    (
        r"^(CS0428|CS8974): ",
        """
Para chamar um método, é preciso pôr parênteses depois do nome, mesmo sem parâmetros.
""",
    ),
    (
        r"^(CS0128|CS0136): ",
        """
Já existe uma variável com esse nome aqui. Para mudar o valor dela, não repita o tipo.
""",
    ),
    (
        r"^(CS0100|CS0101|CS0102): ",
        """
Já existe algo com esse nome neste mesmo lugar.
""",
    ),
    (
        r"^CS0111: ",
        """
Já existe um método com esse nome e esses mesmos parâmetros. Dois métodos só podem ter
o mesmo nome se a quantidade ou os tipos dos parâmetros forem diferentes.
""",
    ),
    (
        r"^CS0841: ",
        """
A variável só é criada mais abaixo. Ela precisa ser declarada antes de ser usada.
""",
    ),
    (
        r"^CS0030: ",
        """
Não há como converter um desses tipos no outro, nem pedindo com parênteses.
""",
    ),
    (
        r"^(CS0031|CS0220|CS1021|CS0652): ",
        """
O número não cabe nesse tipo. Um int vai até cerca de 2 bilhões.
""",
    ),
    (
        r"^CS0664: ",
        """
Um número com casas decimais, sem nada no final, é um double. Para ser decimal,
precisa da letra m no final, como em 19.90m.
""",
    ),
    (
        r"^(CS0019|CS0023): ",
        """
Esse operador não funciona com esses tipos. Confira se é o operador certo e de que
tipo é cada lado.
""",
    ),
    (
        r"^CS0020: ",
        """
Conta impossível: uma divisão por zero.
""",
    ),
    (
        r"^CS0165: ",
        """
A variável foi declarada, mas pode chegar a essa linha sem nenhum valor. O C# não
inventa um valor inicial para variáveis assim.
""",
    ),
    (
        r"^(CS0815|CS0818): ",
        """
Com var, o C# descobre o tipo olhando o valor. Sem um valor claro na mesma linha, ele
não tem de onde tirar o tipo.
""",
    ),
    (
        r"^CS0131: ",
        """
O que está à esquerda do = precisa ser algo que possa mudar, como uma variável. Uma
constante ou o resultado de uma conta não podem.
""",
    ),
    (
        r"^(CS0133|CS0145): ",
        """
Uma constante precisa nascer com um valor que já se saiba antes de o programa rodar.
""",
    ),
    (
        r"^(CS0191|CS0200|CS8852): ",
        """
Isso só recebe um valor na criação do objeto, e depois não muda mais.
""",
    ),
    (
        r"^CS1656: ",
        """
A variável do foreach é só para leitura: mostra o item da vez, e não dá para trocá-la.
""",
    ),
    (
        r"^CS0021: ",
        """
Colchetes com posição só funcionam em arrays, listas, textos e parecidos.
""",
    ),
    (
        r"^CS0022: ",
        """
A quantidade de posições entre os colchetes não bate com a do array.
""",
    ),
    (
        r"^CS1586: ",
        """
Para criar um array vazio, é preciso dizer quantas posições ele tem, entre os
colchetes.
""",
    ),
    (
        r"^(CS9174|CS9176): ",
        """
Uma lista de valores entre colchetes só pode virar um array, uma List ou outra coleção.
O tipo da variável precisa dizer qual.
""",
    ),
    (
        r"^CS1579: ",
        """
O foreach só percorre coleções, como arrays e listas, e isso não é uma. Uma classe sua também
pode ser percorrida, se tiver um GetEnumerator.
""",
    ),
    (
        r"^(CS0173|CS8506): ",
        """
As respostas possíveis são de tipos diferentes. Elas precisam ser todas do mesmo tipo.
""",
    ),
    (
        r"^(CS0163|CS8070): ",
        """
Em C#, um caso do switch não continua no caso de baixo. Cada um precisa terminar,
quase sempre com break ou return.
""",
    ),
    (
        r"^CS8509: ",
        """
Um switch que devolve valor precisa ter resposta para todos os casos possíveis. Algum
ficou de fora: adicione o que falta ou um _ para todo o resto.
""",
    ),
    (
        r"^(CS0152|CS8120|CS8510): ",
        """
Esse caso nunca seria escolhido: um caso acima dele já responde por esse valor.
""",
    ),
    (
        r"^CS0665: ",
        """
A condição usa =, que guarda um valor. Para comparar, use ==.
""",
    ),
    (
        r"^CS0642: ",
        """
Há um ponto e vírgula logo depois do if ou do laço, então ele não controla nada.
""",
    ),
    (
        r"^(CS1501|CS7036|CS1729|CS1739|CS1593): ",
        """
O método ou construtor existe, mas não com esses argumentos. Compare a quantidade, a
ordem e os tipos do que você passou com o que ele pede.
""",
    ),
    (
        r"^(CS0161|CS1643): ",
        """
O método prometeu devolver um valor, mas há um caminho que chega ao fim sem passar por
um return.
""",
    ),
    (
        r"^CS0127: ",
        """
O método é void, ou seja, prometeu não devolver nada, mas o return traz um valor.
""",
    ),
    (
        r"^CS0126: ",
        """
O método prometeu devolver um valor, mas esse return não traz nenhum.
""",
    ),
    (
        r"^CS0162: ",
        """
Essa linha nunca seria executada: algo antes dela, como um return, já encerra o
caminho.
""",
    ),
    (
        r"^CS0177: ",
        """
Um parâmetro out precisa receber um valor antes de o método terminar.
""",
    ),
    (
        r"^CS1620: ",
        """
O método pede esse argumento com ref ou out, e a palavra precisa aparecer também na
chamada.
""",
    ),
    (
        r"^CS1615: ",
        """
A chamada usa ref ou out, mas o parâmetro do método não tem essa palavra.
""",
    ),
    (
        r"^(CS1736|CS1737|CS1750): ",
        """
O valor padrão de um parâmetro precisa ser fixo e do mesmo tipo dele, e os parâmetros
com valor padrão vêm depois dos outros.
""",
    ),
    (
        r"^CS0122: ",
        """
Isso é private, mesmo que a palavra não esteja escrita: só o código da própria classe
pode usar. Ou falta um public, ou existe um método público que faz o que você quer.
""",
    ),
    (
        r"^(CS0272|CS0271): ",
        """
A propriedade pode ser lida daqui, mas só a própria classe pode mudá-la. Procure um
método da classe que faça isso.
""",
    ),
    (
        r"^(CS0120|CS0236): ",
        """
Isso pertence a cada objeto, mas está sendo usado sem objeto nenhum. Ou use por meio de
um objeto, ou declare como static.
""",
    ),
    (
        r"^CS0176: ",
        """
Isso é static, ou seja, pertence à classe. Use pelo nome da classe, e não pelo de um
objeto.
""",
    ),
    (
        r"^CS0708: ",
        """
Em uma classe static, tudo precisa ser static também.
""",
    ),
    (
        r"^CS1106: ",
        """
Um método de extensão precisa estar em uma classe static, fora de outras classes.
""",
    ),
    (
        r"^CS1717: ",
        """
A linha guarda um valor nele mesmo, então nada muda. Quando o campo e o parâmetro têm o
mesmo nome, o campo se escreve com this.
""",
    ),
    (
        r"^CS1612: ",
        """
Isso devolve uma cópia, e mudar a cópia não mudaria o original.
""",
    ),
    (
        r"^CS8618: ",
        """
Esse campo ou propriedade não deveria ser null, mas o objeto nasce sem nenhum valor
nele. Dê um valor inicial ou preencha-o no construtor.
""",
    ),
    (
        r"^CS0506: ",
        """
O método da mãe não permite ser trocado. Para permitir, ele precisa de virtual.
""",
    ),
    (
        r"^CS0115: ",
        """
O override diz que o método troca um herdado, mas não há nenhum com esse nome e esses
parâmetros. Costuma ser erro de digitação.
""",
    ),
    (
        r"^(CS0114|CS0108): ",
        """
Já existe um membro herdado com esse nome. Para trocá-lo pelo seu, falta override. Do
jeito que está, são dois membros diferentes com o mesmo nome.
""",
    ),
    (
        r"^(CS0534|CS0535): ",
        """
A classe prometeu ter um método, por causa da mãe ou da interface, mas ainda não o
escreveu.
""",
    ),
    (
        r"^CS0737: ",
        """
O método existe, mas quem cumpre uma interface precisa declará-lo public.
""",
    ),
    (
        r"^CS0738: ",
        """
O método existe, mas devolve um tipo diferente do que a interface pede.
""",
    ),
    (
        r"^(CS0507|CS0508): ",
        """
Um override precisa ter o mesmo acesso (como public) e devolver o mesmo tipo que o
método da mãe.
""",
    ),
    (
        r"^CS0144: ",
        """
Uma classe abstrata ou interface é um molde incompleto: não dá para usar new nela, só
em uma classe que a complete.
""",
    ),
    (
        r"^(CS0500|CS0501): ",
        """
Um método abstract não tem corpo e termina em ponto e vírgula. Todos os outros precisam
de um corpo entre chaves.
""",
    ),
    (
        r"^CS0513: ",
        """
Só uma classe abstract pode ter métodos abstract.
""",
    ),
    (
        r"^CS8858: ",
        """
O with só copia records e structs.
""",
    ),
    (
        r"^(CS0308|CS0305): ",
        """
A quantidade de tipos entre < > não bate com a que a classe ou o método declara. Se ela
não declara nenhum, falta um <T> depois do nome.
""",
    ),
    (
        r"^CS0411: ",
        """
O C# não conseguiu descobrir os tipos sozinho. Confira se os valores e as lambdas que
você passou são o que o método espera.
""",
    ),
    (
        r"^CS1662: ",
        """
A lambda não devolve o tipo que o método esperava. O Where, por exemplo, precisa de uma
pergunta, que dá true ou false.
""",
    ),
    (
        r"^CS1674: ",
        """
O using só funciona com objetos que assinam IDisposable.
""",
    ),
    (
        r"^(CS4032|CS4033|CS4034): ",
        """
Só dá para usar await em um método declarado com async, que devolve Task ou Task<tipo>.
""",
    ),
    (
        r"^CS1983: ",
        """
Um método async devolve Task, se não tem resultado, ou Task<tipo>, se tem.
""",
    ),
    (
        r"^CS4014: ",
        """
O método foi chamado, mas ninguém espera ele terminar. Falta um await.
""",
    ),
    (
        r"^(CS8600|CS8601|CS8602|CS8603|CS8604|CS8605|CS8625|CS8629): ",
        """
Esse valor pode ser null, e aqui ele não deveria ser. Confira antes com um if, use ??
para dar um valor reserva ou ?. para só continuar se houver algo.
""",
    ),
    (
        r"^CS0472: ",
        """
Essa comparação com null dá sempre o mesmo resultado, porque esse tipo nunca é null.
""",
    ),
    (
        r"^CS1718: ",
        """
A comparação é de uma variável com ela mesma, então o resultado é sempre o mesmo.
""",
    ),
    (
        r"^\w+(Exception|Error): ",
        """
Uma exceção parou o programa, e nenhum catch a segurou. A mensagem diz qual foi.
""",
    ),
]
