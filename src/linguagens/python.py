import json
import os
import sys

from processo import executar
from resultado import Resultado, Situacao

from .base import APOIO, Linguagem, concluir, localizar


class Python(Linguagem):
    id = "python"
    nome = "Python"
    extensao = "py"
    minimo = (3, 12)
    precisa = "o Python 3.12 ou mais novo"
    comentario = "#"
    marca_comentario = r"\#.*"
    texto = r""" [fr]?(?:"{3}[\s\S]*?"{3}|'{3}[\s\S]*?'{3}|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*') """
    palavras = """False None True and as assert async await break class continue def del elif else except
        finally for from global if import in is lambda nonlocal not or pass raise return self try while
        with yield"""

    def instalada(self):
        return True  # o próprio ooplings roda nele

    def rodar(self, fonte, pasta):
        anotacao = pasta / "erro.json"
        comando = [sys.executable, "-X", "utf8", "-W", "error::SyntaxWarning"]
        comando += [APOIO / "python" / "vigia.py", anotacao, fonte]
        # Sem o sorteio do hash, um conjunto aparece sempre na mesma ordem.
        ambiente = {**os.environ, "PYTHONHASHSEED": "0", "PYTHON_COLORS": "0"}
        r = executar(comando, pasta=pasta, ambiente=ambiente, memoria=1_500_000)
        if r.codigo is None or not anotacao.exists():
            return concluir(r)
        erro = json.loads(anotacao.read_text(encoding="utf-8"))
        situacao = Situacao.CAIU if erro.pop("rodou") else Situacao.NAO_ENTENDEU
        return Resultado(situacao, r.saida, localizar(fonte, **erro))
