<p align="center">
  <img src="logo.svg" alt="ooplings" width="560">
</p>

Exercícios curtos de orientação a objetos, cada um em cinco linguagens: Java,
C#, Python, PHP e C++. O problema e o resultado esperado são os mesmos em todas,
e dá para trocar de uma para outra na hora. Assim aparece o que é da ideia e o
que é só da linguagem.

> [!IMPORTANT]
> - **Tudo aqui foi gerado por IA:** o código, os exercícios, as soluções, as
>   dicas, a teoria, a logo e este texto, com o Claude Code, da Anthropic. Pode
>   haver erros.
> - **Só funciona em Linux.**
> - **Inspirado no [rustlings](https://github.com/rust-lang/rustlings)**, os
>   exercícios de Rust que deram origem à ideia. Este projeto não é oficial nem
>   tem ligação com ele.

São 40 exercícios, para quem já sabe o básico de pelo menos uma das cinco:

| Parte | Exercícios | O que tem |
|-------|------------|-----------|
| Pilares | 1 a 3 | Classe e objeto, encapsulamento e polimorfismo |
| Objetos | 4 a 11 | Valores padrão, objeto sempre válido, cópia, igualdade, imutável |
| Herança | 12 a 17 | Construtor da mãe, `protected`, classe abstrata, proibir a troca |
| Interfaces | 18 a 22 | Uma e várias interfaces, código pronto, ordenar, percorrer |
| Composição | 23 a 28 | Ter em vez de ser, coleção protegida, enum, fim do objeto, genéricos |
| SOLID | 29 a 33 | Um exercício para cada letra |
| Padrões | 34 a 39 | Strategy, Factory, Observer, Decorator, State e Template Method |
| Desafio | 40 | Uma biblioteca, juntando tudo |

Três deles só existem nas linguagens em que a ideia faz sentido: proibir a troca
(sem Python), coleção protegida (sem PHP) e classe genérica (sem Python e PHP).

**Para ler ou imprimir:** a teoria deste curso também está em uma [apostila em PDF](https://github.com/Rodrigoplima42/buglings-curse/blob/main/pdf/apostila-poo.pdf), com desenhos. A numeração é a mesma dos exercícios.

## O que instalar

O programa roda em Python 3.12 ou mais novo. Das outras linguagens, só aparecem
as que você tiver:

| Linguagem | Precisa de |
|-----------|------------|
| Java | JDK 25 ou mais novo |
| C# | SDK do .NET 10 ou mais novo |
| PHP | PHP 8.3 ou mais novo, o de linha de comando |
| C++ | GCC 13 ou mais novo, com o `g++` |

## Como usar

```sh
git clone https://github.com/Rodrigoplima42/ooplings.git
cd ooplings
./ooplings
```

Deixe o programa aberto em um terminal e edite, no seu editor, o arquivo que ele
indicar dentro de `exercicios/`. A cada vez que você salva, ele roda de novo. Na
primeira vez, preparar o C# e o C++ leva alguns segundos.

| Tecla | O que faz |
|-------|-----------|
| `1` a `5` | Troca a linguagem do exercício. Cada uma tem o seu arquivo, então nada se perde |
| `d` | **Dica.** Explica em português o erro atual e mostra uma dica. Aperte de novo para a próxima, cada vez mais direta |
| `e` | **Teoria.** Explica a ideia e como ela é na linguagem escolhida. Aperte de novo para voltar |
| `c` | **Comparar.** Mostra a solução em outra linguagem e o que muda. Só abre depois que você passa em uma, porque entrega a resposta |
| `n` | Vai para o próximo. Basta passar em uma linguagem para o exercício contar como feito; as outras ficam para quando você quiser |
| `p` | Pula o exercício e deixa para depois. O que já passou continua marcado |
| `l` | Mostra em quais linguagens você já passou e permite ir para qualquer exercício |
| `r` | Recomeça o exercício na linguagem atual (pede confirmação) |
| `t` | Reseta tudo, em todas as linguagens (pede para digitar `sim`) |
| `s` | Sai. O progresso e a última linguagem ficam salvos |

Também há comandos avulsos, como `./ooplings rodar 2 java` e
`./ooplings teoria 3 c++`. Veja todos com `./ooplings ajuda`.

## O que ele confere

- **A saída**, que está escrita no começo de cada arquivo.
- **O código**, porque a saída certa não prova que a ideia foi usada. Abrir o
  saldo da conta para todo mundo, por exemplo, dá o resultado certo e não passa.
- **Os avisos:** alguns enganos que o compilador deixaria passar com um aviso
  aqui contam como erro.

## Para mexer nos exercícios

Cada exercício tem uma pasta com um arquivo por linguagem em
`conteudo/originais` e em `conteudo/solucoes`, e um arquivo em `dicas`,
`teoria`, `comparacao` e `regras`. Um exercício pode existir só em algumas
linguagens: basta não criar os outros arquivos. Nos textos, uma linha com
`[java]`, `[csharp]`, `[python]`, `[php]` ou `[cpp]` começa a parte que é só
daquela linguagem.

`./ooplings validar` confere se todo original falha, se toda solução passa, se
todo erro tem explicação e se os textos estão completos.

`logo.svg` e `icone.svg` são a logo, com e sem o nome.

## Licença

[MIT](LICENSE). Você pode usar, modificar e distribuir à vontade, mantendo o aviso
da licença. O projeto é entregue como está, sem nenhuma garantia, e o autor não
se responsabiliza por problemas causados pelo uso.
