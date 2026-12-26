"""O que cada erro do C++ quer dizer, em português."""

# Vale a primeira que combinar com "código: mensagem", então as mais específicas vêm antes.
EXPLICACOES = [
    (
        r"'(begin|end)' was not declared in this scope",
        """
O for (x : coisa) chama begin() e end() para saber por onde andar, e esse objeto não tem os
dois. Escreva-os na classe ou percorra uma lista.
""",
    ),
    (
        r"overriding final function",
        """
A mãe fechou esse método com final, então a filha não pode trocá-lo. Apague a versão da filha
ou, se a troca fizer sentido, tire o final da mãe.
""",
    ),
    (
        r"cannot derive from 'final' base",
        """
Essa classe é final, então não pode ter filhas.
""",
    ),
    (
        r"invalid new-expression of abstract class type|cannot allocate an object of abstract type",
        """
Essa classe tem um método = 0 que ninguém escreveu, então não dá para criar um objeto dela. Se
era para a filha escrevê-lo, confira o nome, os parâmetros e o const.
""",
    ),
    (
        r"invalid initialization of reference of type",
        """
Os tipos não combinam: a mensagem diz primeiro o tipo que a referência aceita e depois o que
chegou. Uma referência à mãe só aceita as filhas dela.
""",
    ),
    (
        r"is an inaccessible base of",
        """
A herança está private. Falta o public depois dos dois pontos, em class Filha : public Mae.
""",
    ),
    (
        r"no match for call to '\(std::(ranges::)?less|no match for 'operator<' ",
        """
Para ordenar, o C++ precisa saber qual de dois desses objetos vem antes. Escreva na classe o
operador <
""",
    ),
    (
        r"forbids in-class initialization of non-const static member",
        """
Para dar o valor ali mesmo, dentro da classe, falta a palavra inline antes de static.
""",
    ),
    (
        r"invalid use of member .* in static member function|'this' is unavailable for static member functions",
        """
Um método static é da classe, e não de um objeto. Por isso, ele não enxerga os dados de nenhum.
""",
    ),
    (
        r"conflicting return type specified for",
        """
A filha só pode trocar o método se devolver o mesmo tipo que a mãe.
""",
    ),
    (
        r"^-Wuninitialized: ",
        """
A variável foi criada sem nenhum valor e já está sendo lida. O C++ não começa em zero
sozinho: o que está lá é lixo.
""",
    ),
    (
        r"^-Wmaybe\-uninitialized: ",
        """
A variável foi criada sem nenhum valor e já está sendo lida. O C++ não começa em zero
sozinho: o que está lá é lixo.
""",
    ),
    (
        r"^-Woverflow: ",
        """
O número não cabe no tipo da variável. Um int vai até cerca de 2 bilhões.
""",
    ),
    (
        r"^-Wnarrowing: ",
        """
O valor não cabe no tipo sem perder um pedaço, e as chaves { } não deixam isso acontecer
em silêncio. Mude o tipo ou o valor.
""",
    ),
    (
        r"^-Wparentheses: ",
        """
O compilador desconfiou desta condição. O caso típico é usar =, que guarda um valor, onde
deveria estar ==, que compara.
""",
    ),
    (
        r"^-Wmisleading\-indentation: ",
        """
O recuo faz parecer que mais de uma linha pertence ao if (ou ao laço), mas sem chaves só
a primeira pertence.
""",
    ),
    (
        r"^-Wreturn\-type: ",
        """
A função prometeu devolver um valor, mas há um caminho que chega ao fim sem passar por
um return.
""",
    ),
    (
        r"^-Wreturn\-local\-addr: ",
        """
As variáveis de uma função somem quando ela termina. Quem recebesse esse endereço
ficaria apontando para algo que não existe mais.
""",
    ),
    (
        r"^-Wdangling\-pointer: ",
        """
As variáveis de uma função somem quando ela termina. Quem recebesse esse endereço
ficaria apontando para algo que não existe mais.
""",
    ),
    (
        r"^-Wdangling\-reference: ",
        """
Essa referência aponta para um valor temporário, que some no fim da linha. Guarde uma
cópia: tire o &.
""",
    ),
    (
        r"^-Wdelete\-non\-virtual\-dtor: ",
        """
Um delete por um ponteiro para a classe mãe só chama o destrutor da filha se o destrutor
da mãe for virtual.
""",
    ),
    (
        r"^-Wswitch: ",
        """
O switch não trata todas as opções do enum. A mensagem diz qual ficou de fora.
""",
    ),
    (
        r"^-Wunused\-value: ",
        """
Essa conta é feita e o resultado é jogado fora. Talvez você quisesse guardar o valor (=),
imprimir ou chamar uma função.
""",
    ),
    (
        r"^-Wunused\-result: ",
        """
Essa função devolve um valor que não deveria ser ignorado. Guarde ou use o resultado.
""",
    ),
    (
        r"^-Winfinite\-recursion: ",
        """
Essa função chama a si mesma em todos os caminhos, então nunca terminaria. Falta um caso
que devolva um valor sem chamar de novo.
""",
    ),
    (
        r"^-Wreorder: ",
        """
Os atributos nascem na ordem em que a classe os declara, e não na ordem da lista de
inicialização. Deixe as duas iguais.
""",
    ),
    (
        r"^-Wuse\-after\-free: ",
        """
Essa memória já foi devolvida com delete, e não pode mais ser usada. O último uso tem
que vir antes do delete.
""",
    ),
    (
        r"^-Wmismatched\-new\-delete: ",
        """
O que vem de new é devolvido com delete, e o que vem de new[] é devolvido com delete[].
Aqui os dois estão misturados.
""",
    ),
    (
        r"^-Warray\-bounds: ",
        """
Essa posição não existe. As posições começam em 0, então a última é o tamanho menos 1.
""",
    ),
    (
        r"^-Wdiv\-by\-zero: ",
        """
Não dá para dividir um número inteiro por zero.
""",
    ),
    (
        r"^queda-posicao: ",
        """
Você pediu uma posição que não existe. As posições começam em 0, então a última é o
tamanho menos 1. Uma coleção vazia não tem nenhuma.
""",
    ),
    (
        r"^queda-vazio: ",
        """
Você pediu ou tirou um item de uma coleção que está vazia.
""",
    ),
    (
        r"^queda-optional\-vazio: ",
        """
Você usou * em um optional que não guarda valor nenhum. Confira antes ou use value_or.
""",
    ),
    (
        r"^queda-nulo: ",
        """
Você usou um ponteiro que vale nullptr, ou seja, que não aponta para objeto nenhum.
Confira antes de usar.
""",
    ),
    (
        r"^queda-indefinido: ",
        """
O programa fez algo para o qual o C++ não define um resultado. As causas mais comuns são
uma conta que não cabe em um int e uma posição fora de um array. Em um programa comum,
isso poderia passar despercebido e dar um valor absurdo.
""",
    ),
    (
        r"^queda-divisao\-por\-zero: ",
        """
Não dá para dividir um número inteiro por zero, nem com / nem com %.
""",
    ),
    (
        r"^queda-pilha: ",
        """
Uma função ficou chamando a si mesma até acabar o espaço reservado para as chamadas, a
pilha. Confira o caso que deveria parar.
""",
    ),
    (
        r"^queda-fora\-do\-bloco: ",
        """
O programa passou do fim da memória que pediu com new. A última posição é o tamanho
menos 1.
""",
    ),
    (
        r"^queda-depois\-do\-delete: ",
        """
Essa memória já foi devolvida com delete, e não pode mais ser usada. O último uso tem
que vir antes do delete.
""",
    ),
    (
        r"^queda-delete\-duplo: ",
        """
Cada new pede um delete, e um só. Essa memória já tinha sido devolvida.
""",
    ),
    (
        r"^queda-delete\-invalido: ",
        """
Só dá para usar delete no que veio de um new. As outras variáveis somem sozinhas.
""",
    ),
    (
        r"^queda-delete\-trocado: ",
        """
O que vem de new é devolvido com delete, e o que vem de new[] é devolvido com delete[].
Aqui os dois estão misturados.
""",
    ),
    (
        r"^queda-vazamento: ",
        """
O programa pediu memória com new e terminou sem devolvê-la. Cada new precisa de um
delete, e cada new[] precisa de um delete[].
""",
    ),
    (
        r"^queda-endereco\-invalido: ",
        """
O programa usou um endereço que não é dele. Costuma ser um ponteiro sem valor inicial ou
que aponta para algo que já sumiu.
""",
    ),
    (
        r"^queda-abortado: ",
        """
O programa desistiu no meio, porque algo que nunca deveria acontecer aconteceu.
""",
    ),
    (
        r"^queda-excecao: std::out_of_range",
        """
O programa pediu uma posição ou chave que não existe, e a função usada lança uma exceção
nesse caso. Ninguém a tratou.
""",
    ),
    (
        r"^queda-excecao: std::bad_alloc",
        """
A memória acabou. Costuma ser uma lista que cresce dentro de um laço sem fim.
""",
    ),
    (
        r"^queda-excecao: std::invalid_argument",
        """
Uma função recusou o valor que recebeu. No caso de std::stoi, o texto não é um número.
""",
    ),
    (
        r"^queda-excecao: std::logic_error",
        """
Uma função foi usada de um jeito que não faz sentido, como criar um texto com nullptr.
""",
    ),
    (
        r"^queda-excecao: ",
        """
Uma exceção foi lançada e nenhum catch a tratou, então o programa morreu. A mensagem diz
o tipo dela.
""",
    ),
    (
        r"after struct definition",
        """
A definição de um struct termina com ponto e vírgula depois da chave: };
""",
    ),
    (
        r"after class definition",
        """
A definição de uma class termina com ponto e vírgula depois da chave: };
""",
    ),
    (
        r"expected ';'",
        """
O C++ esperava que a instrução acabasse aqui. Quase sempre falta um ponto e vírgula, e às
vezes no fim da linha de cima.
""",
    ),
    (
        r"expected '\}' at end of input",
        """
O arquivo acabou antes da hora. Quase sempre falta fechar uma chave }.
""",
    ),
    (
        r"missing terminating",
        """
Umas aspas foram abertas e não foram fechadas na mesma linha.
""",
    ),
    (
        r"extended character",
        """
Há um símbolo que o C++ não entende, como aspas curvas copiadas de um site.
""",
    ),
    (
        r"stray '",
        """
Há um símbolo que o C++ não entende, como aspas curvas copiadas de um site.
""",
    ),
    (
        r"function\-definition is not allowed here",
        """
Uma função não pode ser escrita dentro de outra. Veja se a chave } da função anterior
está no lugar.
""",
    ),
    (
        r"'else' without a previous 'if'",
        """
Esse else ficou sem par. Veja se as chaves do if fecham no lugar certo.
""",
    ),
    (
        r"statement not within",
        """
break e continue só valem dentro de um laço (e o break, também em um switch).
""",
    ),
    (
        r"No such file or directory",
        """
Não existe nada com esse nome para incluir. Confira a grafia do #include.
""",
    ),
    (
        r"is not a member of 'std'",
        """
A biblioteca padrão não tem esse nome, ou a parte dela onde ele mora não foi incluída.
Confira a grafia e os #include no topo do arquivo.
""",
    ),
    (
        r"was not declared",
        """
O C++ não conhece esse nome neste ponto. Causas comuns: foi digitado diferente
(maiúsculas e minúsculas contam), faltou o std::, só é declarado mais abaixo ou só
existe dentro de outro bloco { }.
""",
    ),
    (
        r"has not been declared",
        """
O C++ não conhece esse nome neste ponto. Causas comuns: foi digitado diferente
(maiúsculas e minúsculas contam), faltou o std::, só é declarado mais abaixo ou só
existe dentro de outro bloco { }.
""",
    ),
    (
        r"does not name a type",
        """
O C++ esperava um tipo e achou um nome que não conhece. Pode ser um erro de grafia, a
falta do std:: ou código solto fora de uma função.
""",
    ),
    (
        r"redeclaration of",
        """
Já existe algo com esse nome neste mesmo lugar. Para mudar o valor de uma variável,
não repita o tipo.
""",
    ),
    (
        r"redefinition of",
        """
Já existe algo com esse nome neste mesmo lugar. Para mudar o valor de uma variável,
não repita o tipo.
""",
    ),
    (
        r"conflicting declaration",
        """
Já existe algo com esse nome neste mesmo lugar. Para mudar o valor de uma variável,
não repita o tipo.
""",
    ),
    (
        r"cannot be overloaded",
        """
Já existe algo com esse nome neste mesmo lugar. Para mudar o valor de uma variável,
não repita o tipo.
""",
    ),
    (
        r"has no member named",
        """
Esse tipo não tem nada com esse nome. Confira a grafia ou procure o método certo para
esse tipo.
""",
    ),
    (
        r"read\-only",
        """
Isso é const: recebe um valor ao nascer e nunca mais muda.
""",
    ),
    (
        r"has no initializer",
        """
Com auto, o C++ descobre o tipo olhando o valor. Sem um valor na mesma linha, ele não
tem de onde tirar o tipo.
""",
    ),
    (
        r"declared as reference but not initialized",
        """
Uma referência é outro nome para algo que já existe, então precisa saber para quê no
momento em que nasce.
""",
    ),
    (
        r"too many initializers",
        """
Há mais valores entre as chaves do que cabem no tamanho declarado.
""",
    ),
    (
        r"invalid conversion from 'const char\*' to",
        """
Um texto entre aspas duplas foi parar onde cabia outra coisa. Se era para ser um único
caractere, use aspas simples.
""",
    ),
    (
        r"invalid conversion from 'int' to 'int\*'",
        """
Um ponteiro guarda um endereço, e chegou um número comum. Use & para pegar o endereço de
uma variável, e * para mexer no valor que está nele.
""",
    ),
    (
        r"to non\-scalar type 'std::unique_ptr",
        """
Um unique_ptr não aceita um ponteiro comum com =. Crie o objeto com std::make_unique.
""",
    ),
    (
        r"os dois valores são de tipos que não dá para comparar",
        """
O teste compara o seu valor com o esperado, mas eles são de tipos muito diferentes. Veja
o tipo da sua variável.
""",
    ),
    (
        r"invalid conversion",
        """
Os tipos não combinam: um valor de um tipo foi parar onde o C++ esperava outro. A
mensagem diz primeiro o tipo que chegou e depois o tipo esperado.
""",
    ),
    (
        r"cannot convert",
        """
Os tipos não combinam: um valor de um tipo foi parar onde o C++ esperava outro. A
mensagem diz primeiro o tipo que chegou e depois o tipo esperado.
""",
    ),
    (
        r"could not convert",
        """
Os tipos não combinam: um valor de um tipo foi parar onde o C++ esperava outro. A
mensagem diz primeiro o tipo que chegou e depois o tipo esperado.
""",
    ),
    (
        r"conversion from",
        """
Os tipos não combinam: um valor de um tipo foi parar onde o C++ esperava outro. A
mensagem diz primeiro o tipo que chegou e depois o tipo esperado.
""",
    ),
    (
        r"cannot bind non\-const lvalue reference",
        """
Uma referência comum serve para mudar uma variável, e aqui chegou um valor solto, que não
é variável nenhuma. Se a função só lê, use uma referência const.
""",
    ),
    (
        r"lvalue required",
        """
Do lado esquerdo do = precisa estar algo que possa receber um valor, como uma variável.
""",
    ),
    (
        r"no match for 'operator<<' in 'std::cin",
        """
O cin lê com >>. As setas apontam para onde o valor vai: a variável.
""",
    ),
    (
        r"no match for 'operator>>' in 'std::cout",
        """
O cout imprime com <<. As setas apontam para onde o valor vai: a tela.
""",
    ),
    (
        r"no match for 'operator",
        """
Esse operador não funciona com esses tipos. Confira se é o operador certo e de que tipo é
cada lado. Em um tipo seu, o operador só existe se você o escrever.
""",
    ),
    (
        r"invalid operands",
        """
Esse operador não funciona com esses tipos. Se são dois textos entre aspas, transforme o
primeiro em std::string.
""",
    ),
    (
        r"which is of pointer type",
        """
Isso é um ponteiro, e não o objeto. Para chegar ao objeto, use -> no lugar do ponto.
""",
    ),
    (
        r"base operand of '\->'",
        """
Isso é um objeto, e não um ponteiro. Use ponto no lugar da seta.
""",
    ),
    (
        r"invalid type argument of unary '\*'",
        """
O * serve para chegar ao valor de um ponteiro, e isso não é um ponteiro.
""",
    ),
    (
        r"too many arguments",
        """
Você passou mais argumentos do que a função recebe.
""",
    ),
    (
        r"too few arguments",
        """
Faltou passar algum argumento que a função pede.
""",
    ),
    (
        r"no matching function",
        """
A função ou o construtor não aceita esses argumentos. Compare a quantidade, a ordem e
os tipos do que você passou com o que ela pede.
""",
    ),
    (
        r"return\-statement with",
        """
O return não combina com o tipo de retorno da função. Uma função void não devolve valor.
""",
    ),
    (
        r"void value not ignored",
        """
Você está usando o resultado de uma função void, ou seja, que não devolve nada.
""",
    ),
    (
        r"invalid use of void",
        """
Você está usando o resultado de uma função void, ou seja, que não devolve nada.
""",
    ),
    (
        r"is not captured",
        """
A lambda usa uma variável de fora. Diga qual é ela entre os colchetes: [variavel].
""",
    ),
    (
        r"is private within",
        """
Isso é privado: só o código da própria classe pode usar. Ou falta um public: na classe
(ou na herança), ou existe um método público que faz o que você quer.
""",
    ),
    (
        r"is protected within",
        """
Isso é privado: só o código da própria classe pode usar. Ou falta um public: na classe
(ou na herança), ou existe um método público que faz o que você quer.
""",
    ),
    (
        r"is inaccessible within",
        """
Isso é privado: só o código da própria classe pode usar. Ou falta um public: na classe
(ou na herança), ou existe um método público que faz o que você quer.
""",
    ),
    (
        r"is not an accessible base",
        """
Isso é privado: só o código da própria classe pode usar. Ou falta um public: na classe
(ou na herança), ou existe um método público que faz o que você quer.
""",
    ),
    (
        r"uninitialized const member",
        """
Um atributo const recebe o valor no momento em que nasce, e isso só dá para fazer na
lista de inicialização do construtor.
""",
    ),
    (
        r"uninitialized reference member",
        """
Um atributo que é referência recebe o dono no momento em que nasce, e isso só dá para
fazer na lista de inicialização do construtor.
""",
    ),
    (
        r"discards qualifiers",
        """
O objeto é const, mas o método não prometeu deixá-lo como está. Um método que só lê leva
const depois dos parênteses.
""",
    ),
    (
        r"invalid use of non\-static",
        """
Isso pertence a cada objeto, mas está sendo usado sem objeto nenhum. Ou use por meio de
um objeto, ou declare como static.
""",
    ),
    (
        r"without object",
        """
Isso pertence a cada objeto, mas está sendo usado sem objeto nenhum. Ou use por meio de
um objeto, ou declare como static.
""",
    ),
    (
        r"but does not override",
        """
O override avisa que o método substitui um da classe mãe, mas a mãe não tem nenhum
método virtual igual a esse. Compare o nome, os parâmetros e o const.
""",
    ),
    (
        r"abstract type",
        """
Essa classe ainda tem um método sem corpo (= 0), então não dá para criar objetos dela.
Falta escrever esse método.
""",
    ),
    (
        r"use of deleted function",
        """
Essa operação é proibida para esse tipo. O caso típico é copiar um unique_ptr, que só
pode ser movido.
""",
    ),
    (
        r"is not a template",
        """
Você passou um tipo entre < >, mas esse nome não foi declarado como template.
""",
    ),
    (
        r"template argument",
        """
Os tipos entre < > não combinam com os que o template pede.
""",
    ),
    (
        r"template parameter",
        """
Os tipos entre < > não combinam com os que o template pede.
""",
    ),
    (
        r"undefined reference to 'main'",
        """
Todo programa precisa de uma função main, e não há nenhuma.
""",
    ),
    (
        r"undefined reference to 'vtable",
        """
Um método virtual foi anunciado na classe, mas ninguém escreveu o corpo dele.
""",
    ),
    (
        r"undefined reference",
        """
O código compilou, mas na hora de juntar as partes faltou uma. Essa função foi anunciada
e usada, só que ninguém escreveu o corpo dela.
""",
    ),
    (
        r"multiple definition",
        """
A mesma função foi escrita mais de uma vez.
""",
    ),
    (
        r"expected",
        """
O compilador esperava outro símbolo nesse ponto. Olhe um pouco antes de onde ele aponta:
costuma faltar ou sobrar algo como ; ) } ou um nome.
""",
    ),
    (
        r"^-W",
        """
Isto é um aviso: o g++ aceitaria o código, mas achou algo suspeito nesta linha. Aqui os
avisos também reprovam, porque quase sempre apontam um erro de verdade.
""",
    ),
]
