"""O que toda linguagem tem em comum."""

import fcntl
import re
import shutil
import subprocess
import threading
from hashlib import sha256
from pathlib import Path

from resultado import Erro, Resultado, Situacao

RAIZ = Path(__file__).resolve().parent.parent.parent
APOIO = RAIZ / "apoio"
CACHE = RAIZ / ".cache"


class Linguagem:
    id = ""
    nome = ""
    extensao = ""
    minimo = (0,)  # a versão mais antiga que serve
    precisa = ""  # o que instalar, para dizer a quem não tem

    # Para o realce.py. O texto e o comentário são expressões regulares, no modo que ignora espaços.
    comentario = "//"
    marca_comentario = r"//.*|/\*[\s\S]*?\*/"
    texto = r""" "(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*' """
    palavras = ""

    def __init__(self):
        self.pronta = False
        self._trava = threading.Lock()

    def arquivo(self, numero):
        return f"ex{numero:03}.{self.extensao}"

    def instalada(self):
        raise NotImplementedError

    def preparar(self):
        """Deixa pronto o que demora e serve para todos os exercícios. Só faz algo na primeira vez."""
        with self._trava:
            if not self.pronta:
                CACHE.mkdir(exist_ok=True)
                # Com dois ooplings abertos, os dois preparariam os mesmos arquivos ao mesmo tempo.
                with open(CACHE / f"{self.id}.trava", "w") as vez:
                    fcntl.flock(vez, fcntl.LOCK_EX)
                    self._preparar()
                self.pronta = True

    def _preparar(self):
        pass

    def rodar(self, fonte, pasta):
        """Compila, se for o caso, e roda. A pasta é temporária e só deste exercício."""
        raise NotImplementedError

    def _versao_serve(self, comando, padrao):
        """Se o programa existe e se o número que ele diz, achado pelo padrão, não é menor que o mínimo."""
        caminho = shutil.which(comando[0])
        if not caminho:
            return False
        # Perguntar a versão leva quase um segundo, então a resposta fica guardada até o programa mudar.
        programa = Path(caminho).resolve()
        guardada = CACHE / "versoes" / assinatura(str(programa), programa.stat().st_mtime_ns, *comando)
        if not guardada.exists():
            try:
                r = subprocess.run(comando, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=20)
            except (OSError, subprocess.TimeoutExpired):
                return False
            guardada.parent.mkdir(parents=True, exist_ok=True)
            guardada.write_text(r.stdout + r.stderr)
        achado = re.search(padrao, guardada.read_text())
        return bool(achado) and tuple(map(int, achado[1].split("."))) >= self.minimo


def concluir(execucao):
    """O que dizer de um programa que rodou sem que nada o derrubasse."""
    if execucao.codigo is None:
        return Resultado(Situacao.NAO_TERMINA, execucao.saida)
    situacao = Situacao.PASSOU if execucao.codigo == 0 else Situacao.FALHOU
    return Resultado(situacao, execucao.saida + execucao.erros)


def localizar(fonte, codigo, mensagem, linha=0, coluna=0):
    linhas = fonte.read_text(encoding="utf-8", errors="replace").splitlines()
    if not 1 <= linha <= len(linhas):
        return Erro(codigo, mensagem)
    return Erro(codigo, mensagem, linha, coluna, linhas[linha - 1])


def nao_entendeu(fonte, erros):
    """Os erros são dicionários com codigo, mensagem, linha e coluna. Só o primeiro aparece."""
    return Resultado(Situacao.NAO_ENTENDEU, erro=localizar(fonte, **erros[0]), outros_erros=len(erros) - 1)


def assinatura(*partes):
    """Muda quando alguma das partes muda, para saber se algo guardado no cache ainda serve."""
    resumo = sha256()
    for parte in partes:
        resumo.update(parte.read_bytes() if isinstance(parte, Path) else str(parte).encode())
        resumo.update(b"\0")
    return resumo.hexdigest()[:12]
