import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from processo import Indisponivel, executar
from resultado import Resultado, Situacao

from .base import APOIO, CACHE, Linguagem, assinatura, concluir, localizar, nao_entendeu

VIGIA = APOIO / "cpp" / "vigia.cpp"
COMUNS = APOIO / "cpp" / "comuns.hpp"
MARCA_DO_VIGIA = "\x01"
EM_INGLES = {**os.environ, "LC_ALL": "C.UTF-8"}  # senão, o ligador responde no idioma da máquina
OPCOES = [
    "-std=c++20", "-g",
    # Um aviso do g++ quase sempre é um erro de verdade, então aqui ele reprova. Ficam de fora os
    # que só atrapalhariam quem ainda está no meio do exercício.
    "-Wall", "-Werror", "-Wno-unused", "-Wunused-value", "-Wno-sign-compare",
    # Comportamento indefinido derruba o programa, sem precisar da biblioteca libubsan. Ponteiro
    # nulo e divisão por zero já caem sozinhos, e com um sinal que diz qual dos dois foi.
    "-fsanitize=undefined", "-fno-sanitize=null,integer-divide-by-zero", "-fsanitize-trap=undefined",
    "-D_GLIBCXX_ASSERTIONS",
    # Variável sem valor inicial sempre com o mesmo lixo, e nunca com um zero que esconde o erro.
    "-ftrivial-auto-var-init=pattern",
    "-fdiagnostics-plain-output",
]

DIAGNOSTICO = re.compile(r"^(.+?):(\d+):(\d+): (fatal error|error|note): (.*)$")
ORIGEM = re.compile(r"^(.+?):(\d+):(\d+): +(?:recursively )?required .*$")
LIGADOR = re.compile(r"^(?:.*?: )?([^:]+):(\d+):\(.*?\): ((?:undefined|multiple) .*)$")
LIGADOR_SEM_LINHA = re.compile(r"^.*: ((?:undefined|multiple) (?:reference|definition) .*)$")
AVISO = re.compile(r" \[-(?:Werror=|W|f)([a-z0-9+-]+)=?\]$")
VERIFICACAO = re.compile(r"(?:^|\n)[^\n]*: Assertion '([^\n]*)' failed\.\n?")


class Cpp(Linguagem):
    id = "cpp"
    nome = "C++"
    extensao = "cpp"
    minimo = (13,)
    precisa = "o GCC 13 ou mais novo, com o g++"
    texto = r""" "(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|(?<=\#include[ ])<\w+> """
    palavras = r"""\#include auto bool break case catch char class const constexpr continue default delete do
        double else enum explicit false final float for friend if inline int long namespace new noexcept
        nullptr operator override private protected public return short sizeof static static_cast struct
        switch template this throw true try typename using virtual void while"""

    def instalada(self):
        return self._versao_serve(["g++", "-dumpfullversion"], r"^(\d+)")

    def _preparar(self):
        """O vigia e os #include mais comuns, já compilados, encurtam bastante cada compilação."""
        versao = subprocess.run(["g++", "--version"], capture_output=True, text=True).stdout
        self._pronto = CACHE / f"cpp-{assinatura(versao, OPCOES, VIGIA, COMUNS)}"
        if self._pronto.exists():
            return
        CACHE.mkdir(exist_ok=True)
        novo = Path(tempfile.mkdtemp(prefix="cpp-novo-", dir=CACHE))
        shutil.copy(COMUNS, novo)
        vigia = ["-std=c++20", "-O1", "-Wall", "-Wextra", "-fno-pie", "-c", VIGIA, "-o", novo / "vigia.o"]
        for argumentos in (vigia, [*OPCOES, novo / COMUNS.name]):
            r = subprocess.run(["g++", *argumentos], capture_output=True, text=True)
            if r.returncode != 0:
                raise Indisponivel(r.stderr)
        novo.rename(self._pronto)

    def rodar(self, fonte, pasta, com_atalho=True):
        """Sem o atalho, a compilação demora mais, mas acusa se faltar um dos #include mais comuns."""
        programa = pasta / "exercicio"
        atalho = ["-include", self._pronto / COMUNS.name] if com_atalho else []
        comando = ["g++", *OPCOES, "-no-pie", *atalho, fonte, self._pronto / "vigia.o", "-o", programa]
        r = executar(comando, ambiente=EM_INGLES, segundos=60, limite=5_000_000)
        if r.codigo != 0:
            return nao_entendeu(fonte, _ler_erros(r.erros, fonte))
        r = executar([programa])
        saida, _, queda = r.saida.rpartition(MARCA_DO_VIGIA) if MARCA_DO_VIGIA in r.saida else (r.saida, "", "")
        if r.codigo is None or not queda:
            return concluir(r)
        return _ler_queda(saida, r.erros, queda, fonte, programa)


def _ler_erros(texto, fonte):
    """Lê o que o g++ e o ligador escreveram e põe cada erro na linha do exercício que o causou."""
    erros, origem = [], (0, 0)
    for linha in re.sub("[‘’`]", "'", texto).splitlines():
        if m := ORIGEM.match(linha):
            if m[1] == str(fonte):  # a linha do exercício que usou o template com erro
                origem = int(m[2]), int(m[3])
        elif m := DIAGNOSTICO.match(linha):
            local = (int(m[2]), int(m[3])) if m[1] == str(fonte) else (0, 0)
            if m[4] == "note":
                # Erro dentro da biblioteca: a nota às vezes é a única a citar o exercício.
                if local[0] and erros and not erros[-1]["linha"]:
                    erros[-1]["linha"], erros[-1]["coluna"] = local
                continue
            # Só repete, com detalhes da biblioteca, o "no match" que veio logo antes.
            if erros and m[5].startswith("template constraint failure"):
                continue
            aviso = AVISO.search(m[5])
            codigo = f"-W{aviso[1]}" if aviso else "erro"
            mensagem = _encurtar(m[5][: aviso.start()] if aviso else m[5])
            local = local if local[0] else origem
            erros.append({"codigo": codigo, "mensagem": mensagem, "linha": local[0], "coluna": local[1]})
            origem = 0, 0
        elif m := LIGADOR.match(linha):
            numero = int(m[2]) if m[1] == str(fonte) else 0
            erros.append({"codigo": "erro", "mensagem": m[3], "linha": numero, "coluna": 0})
        elif m := LIGADOR_SEM_LINHA.match(linha):
            erros.append({"codigo": "erro", "mensagem": m[1], "linha": 0, "coluna": 0})
    if not erros:
        return [{"codigo": "erro", "mensagem": texto.strip(), "linha": 0, "coluna": 0}]
    # Se há um símbolo errado na linha do primeiro erro, os outros são consequência dele.
    for i, erro in enumerate(erros):
        if erro["linha"] == erros[0]["linha"] and erro["mensagem"].startswith("expected"):
            return [erros.pop(i), *erros]
    return erros


def _encurtar(mensagem):
    """Tira das mensagens o que só interessa a quem escreve a biblioteca padrão."""
    mensagem = re.sub(r"'[^']*__[^']*' \{aka ('[^']*')\}", r"\1", mensagem)  # entre dois nomes, o legível
    mensagem = re.sub(r" \{aka '[^']*'\}| \[with [^\]]*\]", "", mensagem)
    return mensagem.replace("std::__cxx11::basic_string<char>", "std::string").replace("std::__cxx11::", "std::")


def _ler_queda(saida, erros, queda, fonte, programa):
    """O que o vigia escreve quando o programa cai: o código, o detalhe e os endereços das chamadas."""
    codigo, _, resto = queda.partition("\n")
    detalhe, _, enderecos = resto.rpartition("\n")
    detalhe = _encurtar(detalhe)
    if codigo == "abortado" and (m := VERIFICACAO.search(erros)):
        codigo, detalhe = _reconhecer_verificacao(m[1])
    erro = localizar(fonte, f"queda-{codigo}", detalhe, _achar_linha(enderecos.split(), fonte, programa))
    return Resultado(Situacao.CAIU, saida, erro)


def _reconhecer_verificacao(condicao):
    """As verificações da libstdc++ (_GLIBCXX_ASSERTIONS) escrevem a condição que falhou e abortam."""
    if "size()" in condicao:
        return "posicao", "posição que não existe"
    if "empty()" in condicao:
        return "vazio", "item de uma coleção vazia"
    if "_M_is_engaged()" in condicao:
        return "optional-vazio", "valor de um optional vazio"
    if "get()" in condicao:
        return "nulo", "acesso por um ponteiro nulo"
    return "abortado", "a biblioteca recusou a operação: " + condicao


def _achar_linha(enderecos, fonte, programa):
    """A primeira linha do exercício entre as chamadas que levaram à queda."""
    # São endereços de retorno: a chamada está um passo antes.
    chamadas = [hex(int(endereco, 16) - 1) for endereco in enderecos]
    r = executar(["addr2line", "-e", programa, *chamadas], segundos=20)
    linhas = re.findall(rf"^{re.escape(str(fonte))}:(\d+)", r.saida, re.M)
    return int(linhas[0]) if linhas else 0
