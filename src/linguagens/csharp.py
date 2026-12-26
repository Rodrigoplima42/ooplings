import os
import subprocess

from processo import Indisponivel, Servidor, executar
from resultado import Resultado, Situacao

from .base import APOIO, CACHE, RAIZ, Linguagem, assinatura, concluir, localizar, nao_entendeu

PROJETO = APOIO / "csharp" / "servidor"
VIGIA = APOIO / "csharp" / "Vigia.cs"
PRONTO = CACHE / "csharp" / "bin" / "Servidor" / "release"
LIMITE_MEMORIA = "0x10000000"  # 256 MB


class CSharp(Linguagem):
    id = "csharp"
    nome = "C#"
    extensao = "cs"
    minimo = (10,)
    precisa = "o SDK do .NET 10 ou mais novo"
    texto = r""" \$"(?:\{[^{}]*\}|\\.|[^"\\])*"|@"[^"]*"|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])+' """
    palavras = """abstract and as async await base bool break case catch char class const continue decimal
        default do double else enum false field finally float for foreach get if in init int interface
        internal is long namespace new not null object or out override private protected public readonly
        record ref return sealed set static string struct switch this throw true try using value var
        virtual void where while with"""

    def arquivo(self, numero):
        return f"Ex{numero:03}.cs"

    def instalada(self):
        return self._versao_serve(["dotnet", "--version"], r"^(\d+)\.")

    def _preparar(self):
        versao = subprocess.run(["dotnet", "--version"], capture_output=True, text=True).stdout
        feito = CACHE / "csharp" / "assinatura"
        atual = assinatura(versao, *sorted(PROJETO.iterdir()))
        if not feito.exists() or feito.read_text() != atual:
            comando = ["dotnet", "build", PROJETO / "Servidor.csproj", "-c", "Release", "-v", "quiet", "--nologo"]
            comando += ["-nodeReuse:false", "-p:UseSharedCompilation=false"]
            r = subprocess.run(comando, capture_output=True, text=True, stdin=subprocess.DEVNULL)
            if r.returncode != 0:
                raise Indisponivel(r.stdout + r.stderr)
            feito.write_text(atual)
        self._servidor = Servidor(["dotnet", PRONTO / "Servidor.dll", RAIZ])
        # O primeiro pedido é o mais lento, porque o compilador ainda está carregando.
        self._servidor.pedir(VIGIA, CACHE / "csharp" / "aquecimento.dll")

    def rodar(self, fonte, pasta):
        dll = pasta / "exercicio.dll"
        if erros := self._servidor.pedir(fonte, dll):
            return nao_entendeu(fonte, erros)
        registro = pasta / "queda.txt"
        ambiente = {nome: valor for nome, valor in os.environ.items() if nome != "DOTNET_SYSTEM_GLOBALIZATION_INVARIANT"}
        ambiente |= {"OOPLINGS_QUEDA": str(registro), "DOTNET_GCHeapHardLimit": LIMITE_MEMORIA}
        ambiente["LC_ALL"] = "pt_BR.UTF-8"  # decide, por exemplo, se 2.5 aparece como 2,5
        comando = ["dotnet", "exec", "--runtimeconfig", PRONTO / "Servidor.runtimeconfig.json", dll]
        r = executar(comando, ambiente=ambiente)
        if registro.exists():
            tipo, linha, *mensagem = registro.read_text(encoding="utf-8-sig").splitlines()
            return Resultado(Situacao.CAIU, r.saida, localizar(fonte, tipo, " ".join(mensagem), int(linha)))
        if r.erros.startswith("Stack overflow"):
            # Aqui o .NET aborta sem avisar o Vigia, e o que imprime são milhares de linhas de pilha.
            return Resultado(Situacao.CAIU, r.saida, localizar(fonte, "StackOverflowException", "Stack overflow."))
        return concluir(r)
