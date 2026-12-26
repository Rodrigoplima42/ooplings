"""O que cada erro do PHP quer dizer, em português."""

# Vale a primeira que combinar com "código: mensagem", então as mais específicas vêm antes.
EXPLICACOES = [
    # Objetos
    (
        r"^Fatal error: Cannot override final",
        """
A mãe fechou esse método com final, então a filha não pode trocá-lo. Apague a versão da filha
ou, se a troca fizer sentido, tire o final da mãe.
""",
    ),
    (
        r"^Fatal error: (Abstract|Interface) function .* cannot contain body",
        """
Um método abstract ou de uma interface não tem corpo: troque as chaves e o que há nelas por um
ponto e vírgula.
""",
    ),
    (
        r"^Fatal error: Non-abstract method .* must contain body",
        """
Falta o corpo do método, entre chaves. Só um método abstract ou de uma interface termina em
ponto e vírgula.
""",
    ),
    (
        r"^Fatal error: Class .* declares abstract method .* must therefore be declared abstract",
        """
Só uma classe abstract pode ter um método abstract. Ponha a palavra também na classe.
""",
    ),
    (
        r"^Fatal error: Access level to .* must be",
        """
A filha não pode fechar o que a mãe ou a interface deixou aberto. Use a mesma palavra que está
lá: a mensagem diz qual é.
""",
    ),
    (
        r"^Error: Cannot call constructor",
        """
A mãe não tem um __construct, então não há o que chamar com parent.
""",
    ),
    (
        r"^Fatal error: Trait method .* because of collision",
        """
Os dois traits trazem um método com o mesmo nome, e o PHP não escolhe. Escreva o seu na classe
ou use insteadof.
""",
    ),
    (
        r"^Fatal error: Cannot redeclare \S+::",
        """
A classe já tem um método ou uma propriedade com esse nome. Cada nome só pode aparecer uma vez.
""",
    ),
    (
        r"^Fatal error: .* has #\[\\Override\] attribute, but no matching parent",
        """
O #[\\Override] promete que o método toma o lugar de um da mãe, mas a mãe não tem nenhum com
esse nome. Ou o nome está errado, ou o método é novo e não precisa do #[\\Override].
""",
    ),
    (
        r"^ParseError: syntax error, unexpected end of file",
        """
O arquivo acabou antes da hora. Falta fechar algo que foi aberto, como uma chave ou uma aspa,
ou falta o ponto e vírgula da última linha.
""",
    ),
    (
        r"^ParseError: Unclosed",
        """
O que foi aberto nessa linha nunca foi fechado. Cada {, ( e [ precisa do seu par.
""",
    ),
    (
        r"^ParseError: Unmatched",
        """
Há algo sendo fechado aqui que nunca foi aberto, ou que já tinha sido fechado.
""",
    ),
    (
        r"^ParseError: Unterminated comment",
        """
Um comentário aberto com /* vai até o próximo */, e aqui não há nenhum.
""",
    ),
    (
        r"^ParseError: Invalid (body )?indentation",
        """
Em um texto aberto com <<<, o recuo da palavra que fecha é tirado de todas as linhas. Nenhuma
linha do texto pode ter menos recuo do que ela.
""",
    ),
    (
        r'^ParseError: syntax error, unexpected token "=>?"$',
        """
O que está à esquerda desse sinal não pode receber um valor. Se for uma variável, falta o $
na frente do nome, ou ele tem um traço, que não é aceito. Uma constante não pode mudar.
""",
    ),
    (
        r'^ParseError: syntax error, unexpected token "(else|elseif)"',
        """
O else vem logo depois da chave que fecha o if. Pode haver uma chave ou um ponto e vírgula a
mais.
""",
    ),
    (
        r"^ParseError: syntax error, unexpected .*, expecting variable$",
        """
Aqui era esperada uma variável. Falta o $ na frente do nome?
""",
    ),
    (
        r'^ParseError: syntax error, unexpected .*expecting "function"',
        """
Dentro de uma classe, uma propriedade começa com public, protected ou private, e um método, com
function.
""",
    ),
    (
        r'^ParseError: syntax error, unexpected .*expecting "\("',
        """
Falta abrir um parêntese aqui. Se isto devia ser um nome, ele é uma palavra do próprio PHP, e é
preciso escolher outro.
""",
    ),
    (
        r'^ParseError: syntax error, unexpected .*expecting "\{"$',
        """
Falta abrir uma chave antes disso.
""",
    ),
    (
        r'^ParseError: syntax error, unexpected .*expecting "\}"',
        """
Falta uma vírgula, um ponto e vírgula ou uma chave que fecha antes disso.
""",
    ),
    (
        r'^ParseError: syntax error, unexpected .*expecting "\)"',
        """
Entre parênteses, os valores são separados por vírgulas. Falta uma vírgula ou o parêntese que
fecha antes disso.
""",
    ),
    (
        r'^ParseError: syntax error, unexpected .*expecting variable or "\{" or "\$"',
        """
Depois do $ vem o nome da variável, que começa com uma letra, e não com um número.
""",
    ),
    (
        r'^ParseError: syntax error, unexpected .*expecting "\]"',
        """
O PHP estava lendo um array e achou algo que não cabe nele. Os itens são separados por vírgulas,
e uma chave é ligada ao seu valor com =>, como em ["nome" => "Ana"].
""",
    ),
    (
        r'^ParseError: syntax error, unexpected .*expecting "," or ";"',
        """
O comando devia ter acabado antes disso. Costuma faltar um ponto e vírgula no fim da linha de
cima, ou uma vírgula ou um ponto entre dois valores, ou as aspas de um texto.
""",
    ),
    (
        r'^ParseError: syntax error, unexpected .*expecting ";"',
        """
Falta um ponto e vírgula antes disso.
""",
    ),
    (
        r"^ParseError: syntax error, unexpected (double-quote mark|string content)",
        """
Há aspas a mais, ou elas terminaram antes da hora. Dentro de um texto com aspas duplas, um item
de array fica entre chaves: "{$pessoa["nome"]}"
""",
    ),
    (
        r"^ParseError: syntax error, unexpected (variable|identifier|integer|floating|string|double|single)",
        """
Há dois pedaços seguidos sem nada entre eles. Costuma faltar um ponto e vírgula no fim da linha
de cima, um operador, uma vírgula ou as aspas de um texto.
""",
    ),
    (
        r'^ParseError: syntax error, unexpected token "[)\]}]"',
        """
Isto está sendo fechado antes da hora. Olhe logo antes: falta um valor ou um ponto e vírgula.
""",
    ),
    (
        r'^ParseError: syntax error, unexpected token "\{"',
        """
O PHP não esperava um bloco aqui. Antes da chave pode faltar um parêntese, ou a palavra que
começa o bloco, como function. Uma função com fn não tem chaves.
""",
    ),
    (
        r'^ParseError: syntax error, unexpected token ","',
        """
A vírgula separa valores em uma lista, e aqui não há uma. Falta outro sinal no lugar dela, ou
algo terminou antes da hora.
""",
    ),
    (
        r'^ParseError: syntax error, unexpected token ";"',
        """
O comando acabou no meio. Falta um valor ou fechar um parêntese antes do ponto e vírgula.
""",
    ),
    (
        r"^ParseError",
        """
O PHP não entendeu o que está escrito nesse ponto. Olhe ali e um pouco antes, até no fim da
linha de cima.
""",
    ),
    (
        r"^Fatal error: strict_types declaration must be the very first",
        """
O declare(strict_types=1) precisa ser o primeiro comando do arquivo. Antes dele, só podem vir
comentários.
""",
    ),
    (
        r"^Fatal error: Namespace declaration",
        """
O namespace precisa ser o primeiro comando do arquivo. Antes dele, só podem vir comentários e
o declare.
""",
    ),
    (
        r"^Fatal error: Unparenthesized",
        """
O PHP não aceita um ? : dentro de outro sem parênteses, porque não dá para saber qual vem antes.
""",
    ),
    (
        r"^Fatal error: Cannot redeclare",
        """
Já existe uma função ou uma classe com esse nome. Escolha outro para uma das duas.
""",
    ),
    (
        r"^Fatal error: Cannot use try without catch",
        """
Um try precisa ter um catch, um finally ou os dois logo depois.
""",
    ),
    (
        r"^Fatal error: '(break|continue)' not in",
        """
O break e o continue só podem ser usados dentro de um laço ou de um switch.
""",
    ),
    (
        r"^Fatal error: .* contains \d+ abstract method",
        """
A classe prometeu ter um método e não tem. A mensagem diz qual, entre parênteses, com o nome da
interface ou da classe que o exige.
""",
    ),
    (
        r"^Fatal error: Declaration of .* must be compatible",
        """
Esse método existe, mas não com os parâmetros e o tipo de volta que a interface ou a classe de
cima pede.
""",
    ),
    (
        r"^Fatal error: Class .* cannot extend final",
        """
Uma classe com final na frente não aceita que outras herdem dela.
""",
    ),
    (
        r'^Fatal error: Cannot use "parent"',
        """
O parent é a classe de cima, e esta não herda de nenhuma. Falta o extends?
""",
    ),
    (
        r"^Fatal error: .* (cannot extend|cannot implement) ",
        """
Uma classe herda de outra com extends, cumpre uma interface com implements e traz um trait com
use, dentro das chaves. Aqui, uma coisa foi usada no lugar da outra.
""",
    ),
    (
        r"^Fatal error: .*(readonly property|Readonly property)",
        """
Uma propriedade readonly recebe um valor uma vez só, dentro da classe, e precisa ter um tipo.
""",
    ),
    (
        r"^Fatal error: Case .* must have a value",
        """
Quando o enum tem um tipo, como em enum Cor: string, todo caso precisa de um valor.
""",
    ),
    (
        r"^Fatal error: Case .* must not have a value",
        """
Para os casos terem valores, diga o tipo deles ao lado do nome, como em enum Cor: string
""",
    ),
    (
        r"^Fatal error: Cannot use .* because the name is already in use",
        """
Esse nome curto já é de outra classe deste arquivo. Dê outro com as: use Loja\\Data as DataDaLoja;
""",
    ),
    (
        r"^Fatal error: A .*(void|never).* must not return",
        """
Uma função com void não devolve nada. Tire o valor do return ou troque o tipo.
""",
    ),
    (
        r"^Fatal error: Cannot re-assign (\$this|auto-global)",
        """
Esse nome é do próprio PHP. Escolha outro para a sua variável.
""",
    ),
    (
        r"^Fatal error: Allowed memory size",
        """
A memória acabou. Costuma ser um array ou um texto que cresce em um laço sem fim, ou uma função
que chama a si mesma sem parar.
""",
    ),
    (
        r"^Fatal error",
        """
O PHP não aceitou o que está escrito nessa linha. A mensagem diz o motivo.
""",
    ),
    (
        r"^Warning: Undefined variable",
        """
Essa variável não existe aqui, e o PHP seguiria usando null no lugar dela. Confira o nome,
inclusive as maiúsculas. Dentro de uma função, só existem os parâmetros dela e o que for
criado ali.
""",
    ),
    (
        r"^Warning: Undefined array key",
        """
O array não tem essa chave, e o PHP seguiria usando null. As posições começam em 0, e uma chave
de texto precisa estar escrita igual, com as mesmas maiúsculas.
""",
    ),
    (
        r"^Warning: Uninitialized string offset",
        """
O texto não tem essa posição. A primeira letra está na posição 0.
""",
    ),
    (
        r"^Warning: Undefined property",
        """
O objeto não tem essa propriedade. Confira o nome: em $gato->nome, só o gato leva $. Se ela é
private na mãe, a filha também não a enxerga.
""",
    ),
    (
        r"^Warning: Attempt to read property",
        """
O que vem antes da seta não é um objeto. Se for null, algo não foi encontrado ou não foi criado.
Se isso pode acontecer, use ?->
""",
    ),
    (
        r"^Warning: Trying to access array offset",
        """
O que vem antes dos colchetes não é um array. Se for null, algo não foi encontrado.
""",
    ),
    (
        r"^Warning: Array to string conversion",
        """
Um array foi usado como texto, e o PHP escreveria só a palavra Array. Mostre os itens um a um ou
junte-os com implode.
""",
    ),
    (
        r"^Warning: foreach\(\)",
        """
O foreach só percorre arrays e objetos, e isso não é nenhum dos dois. O array vem antes do as.
""",
    ),
    (
        r"^Warning: A non-numeric value",
        """
Só o começo desse texto é um número. O PHP usaria esse pedaço e ignoraria o resto.
""",
    ),
    (
        r"^Warning: Constant .* already defined",
        """
Essa constante já existe, e uma constante não muda depois de criada.
""",
    ),
    (
        r"(?i)^Warning: .*(Failed to open stream|No such file)",
        """
O programa tentou abrir um arquivo que não existe. Confira o nome e a pasta.
""",
    ),
    (
        r"^Deprecated: .*Passing null to parameter",
        """
Essa função espera um valor e recebeu null. Veja de onde ele veio.
""",
    ),
    (
        r"^Deprecated: Creation of dynamic property",
        """
A classe não declarou essa propriedade. Declare-a na classe ou confira o nome.
""",
    ),
    (
        r"^Deprecated: Implicit conversion from float",
        """
Um número quebrado foi usado onde só cabe um inteiro, e o PHP jogaria fora o que vem depois da
vírgula.
""",
    ),
    (
        r"^Deprecated: .*Optional parameter",
        """
Os parâmetros com valor padrão ficam no fim, depois dos obrigatórios.
""",
    ),
    (
        r"^Deprecated: .*Implicitly marking parameter",
        """
Se o parâmetro pode ser null, escreva uma interrogação antes do tipo, como em ?string
""",
    ),
    (
        r"^Deprecated",
        """
Ainda funciona, mas vai deixar de funcionar em uma versão futura do PHP. A mensagem diz o quê.
""",
    ),
    (
        r"^(Warning|Notice)",
        """
O PHP seguiria em frente, mas estranhou algo aqui. A mensagem diz o quê.
""",
    ),
    (
        r'^Error: Undefined constant "',
        """
Uma palavra solta, sem $ e sem aspas, é o nome de uma constante, e essa não existe. Se for uma
variável, falta o $. Se for um texto, faltam as aspas. Se for um dado do objeto, falta $this->
""",
    ),
    (
        r"^Error: Undefined constant",
        """
A classe ou o enum não tem essa constante ou esse caso. Confira o nome, inclusive as maiúsculas.
""",
    ),
    (
        r"^Error: Call to undefined function",
        """
Não existe uma função com esse nome. Confira como ele está escrito. Se for uma classe, falta o
new. Se for um método, falta $this-> na frente.
""",
    ),
    (
        r"^Error: Call to undefined method",
        """
A classe não tem um método com esse nome. Confira como ele está escrito.
""",
    ),
    (
        r'^Error: (Class|Interface|Enum|Trait) ".*\\.*" not found',
        """
Dentro de um namespace, um nome solto é procurado só nesse namespace. Para usar uma classe de
fora, escreva use no começo do arquivo ou uma barra invertida antes do nome, como em \\DateTime
""",
    ),
    (
        r"^Error: (Class|Interface|Enum|Trait) .* not found",
        """
Não existe uma classe, interface ou trait com esse nome. Confira como ele está escrito.
""",
    ),
    (
        r"^Error: Access to undeclared static property",
        """
A classe não tem essa propriedade estática. Confira o nome, e se ela foi declarada com static.
""",
    ),
    (
        r"^Error: Unknown named parameter",
        """
A função não tem um parâmetro com esse nome. Confira como ele se chama onde ela foi criada.
""",
    ),
    (
        r"^Error: Typed property .* must not be accessed before initialization",
        """
Essa propriedade foi declarada, mas nunca recebeu um valor. Isso costuma ser feito no
__construct. Se a propriedade é da mãe, a filha precisa chamar parent::__construct.
""",
    ),
    (
        r"^Error: Cannot (access|modify) (private|protected)|^Error: Call to (private|protected)",
        """
Isso só pode ser usado dentro da própria classe. De fora, use um método público dela.
""",
    ),
    (
        r"^Error: Cannot (modify|initialize) readonly",
        """
Uma propriedade readonly recebe um valor uma vez só, quando o objeto é criado. Para ter outro
valor, crie outro objeto.
""",
    ),
    (
        r"^Error: Using \$this when not in object",
        """
Um método estático é da classe, e não de um objeto, então não tem $this. O que é estático é
usado com self::
""",
    ),
    (
        r"^Error: Non-static method",
        """
Esse método é de cada objeto. Crie um com new e use a seta: $gato->miar()
""",
    ),
    (
        r"^Error: Call to a member function .* on null",
        """
O que vem antes da seta é null, e null não tem métodos. Algo não foi encontrado ou não foi
criado. Se isso pode acontecer, use ?->
""",
    ),
    (
        r"^Error: Call to a member function",
        """
O que vem antes da seta não é um objeto, então não tem métodos.
""",
    ),
    (
        r"^Error: Cannot instantiate enum",
        """
Um enum não é criado com new. Os valores dele já existem: escreva Naipe::Copas
""",
    ),
    (
        r"^Error: Cannot instantiate",
        """
Uma interface ou uma classe abstrata não pode ser criada com new. Crie uma classe que a cumpra.
""",
    ),
    (
        r"^Error: Object of class .* could not be converted to string",
        """
Um objeto foi usado como texto, e a classe dele não diz como. Escreva nela um __toString() ou
escolha o que mostrar, como $gato->nome. Em um enum com valor, é $cor->value
""",
    ),
    (
        r"^Error: Cannot use object of type .* as array",
        """
Isso é um objeto, e não um array. Os dados dele são lidos com a seta: $pessoa->nome
""",
    ),
    (
        r"^Error: Cannot throw objects that do not implement",
        """
Só pode ser lançado um objeto de uma classe de erro, ou seja, que herda de Exception.
""",
    ),
    (
        r"^Error: Can only throw objects",
        """
Só um objeto de erro pode ser lançado, como em throw new Exception("mensagem");
""",
    ),
    (
        r"^ArgumentCountError: Too few",
        """
A função foi chamada com menos valores do que precisa. A mensagem diz quantos vieram e quantos
ela espera.
""",
    ),
    (
        r"^ArgumentCountError",
        """
A função foi chamada com a quantidade errada de valores. A mensagem diz quantos ela espera.
""",
    ),
    (
        r"^TypeError: .*: Return value must be of type .*, none returned",
        """
A função prometeu devolver um valor e acabou sem um return.
""",
    ),
    (
        r"^TypeError: .*: Return value must be of type",
        """
A função prometeu, depois dos dois pontos, devolver um tipo, mas devolveu outro.
""",
    ),
    (
        r"^TypeError: .*must be a valid callback",
        """
Aqui era esperada uma função. Confira a ordem dos argumentos: no array_map, a função vem primeiro.
No array_filter e no usort, vem depois do array.
""",
    ),
    (
        r"^TypeError: .*Argument #\d+ .* must be of type",
        """
A função recebeu um valor de um tipo que ela não aceita. A mensagem diz qual argumento é, o tipo
que ela espera e o que veio.
""",
    ),
    (
        r"^TypeError: Cannot assign .* to property",
        """
A propriedade tem um tipo, e esse valor é de outro.
""",
    ),
    (
        r"^TypeError: Unsupported operand types",
        """
Não dá para fazer essa conta com esses tipos. Para juntar textos, o PHP usa o ponto, e não o +
""",
    ),
    (
        r"^Error: .*could not be passed by reference",
        """
Essa função muda o que recebe, então precisa de uma variável, e não de um valor solto.
""",
    ),
    (
        r"^Error: (\[\] operator not supported|Cannot use a scalar value as an array)",
        """
Só dá para acrescentar com [] em um array, e isso é um texto ou um número.
""",
    ),
    (
        r"^TypeError",
        """
Um valor foi usado de um jeito que o tipo dele não permite. A mensagem diz qual.
""",
    ),
    (
        r"^DivisionByZeroError",
        """
O programa dividiu por zero, ou pediu o resto de uma divisão por zero.
""",
    ),
    (
        r"^(UnhandledMatchError)",
        """
Nenhum dos casos do match serve para esse valor. Acrescente o que falta ou um default.
""",
    ),
    (
        r"^ValueError: .* is not a valid backing value",
        """
Nenhum caso do enum tem esse valor. O from exige que exista; o tryFrom devolve null.
""",
    ),
    (
        r"^ValueError",
        """
O tipo está certo, mas esse valor não é aceito. A mensagem diz qual argumento é.
""",
    ),
    (
        r"^JsonException",
        """
O texto que o programa tentou ler não é um JSON válido. Em um JSON, os nomes e os textos ficam
entre aspas duplas, e não pode haver vírgula sobrando.
""",
    ),
    (
        r"^Exception: Cannot (traverse an already closed|rewind a) generator",
        """
Um gerador só pode ser percorrido uma vez. Para percorrer de novo, chame a função outra vez.
""",
    ),
    (
        r"^(DateMalformedStringException|Exception: .*Failed to parse time string)",
        """
O PHP não conseguiu entender esse texto como uma data. Um jeito seguro de escrever é ano, mês e
dia, como em 2026-12-25.
""",
    ),
    (
        r"^Error: Maximum call stack",
        """
Uma função ficou chamando a si mesma sem parar.
""",
    ),
    (
        r"^exit: ",
        """
O programa foi encerrado no meio, com exit ou die, e não chegou à última linha.
""",
    ),
    (
        r"^Error: ",
        """
O PHP não conseguiu fazer o que foi pedido nessa linha. A mensagem diz o motivo.
""",
    ),
    (
        r"^[\w\\@]+: ",
        """
O próprio programa lançou esse erro, e nenhum catch o segurou.
""",
    ),
]
