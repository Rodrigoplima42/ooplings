"""Os exercícios, na ordem do curso, e o progresso do aluno em cada linguagem."""

import json
import re
import tomllib
from dataclasses import dataclass
from functools import cached_property
from itertools import groupby
from pathlib import Path

from linguagens import LINGUAGENS, por_id

SECAO = re.compile(r"^\[([a-z]+)\]$")


@dataclass(frozen=True)
class Regra:
    """Algo que o código precisa ter, ou não pode ter, e que a saída sozinha não mostraria."""

    padrao: str
    proibe: bool
    mensagem: str
    linguagens: tuple  # vazio se vale para todas

    def quebrada(self, codigo, linguagem):
        if self.linguagens and linguagem.id not in self.linguagens:
            return False
        return bool(re.search(self.padrao, codigo)) == self.proibe


@dataclass(frozen=True)
class Exercicio:
    """Uma pasta com um arquivo por linguagem. O que está em conteudo/ nunca muda; o aluno edita a
    cópia que está em exercicios/."""

    raiz: Path
    topico: str  # 01_pilares
    nome: str  # ex001_classe

    @property
    def numero(self):
        return int(self.nome[2:5])

    @cached_property
    def linguagens(self):
        """Quase sempre todas, mas um exercício pode existir só nas linguagens em que faz sentido."""
        return [linguagem for linguagem in LINGUAGENS if self.original(linguagem).exists()]

    def arquivo(self, linguagem):
        return self.raiz / "exercicios" / self.topico / self.nome / linguagem.arquivo(self.numero)

    def original(self, linguagem):
        return self._conteudo("originais") / linguagem.arquivo(self.numero)

    def solucao(self, linguagem):
        return self._conteudo("solucoes") / linguagem.arquivo(self.numero)

    def _conteudo(self, parte):
        return self.raiz / "conteudo" / parte / self.topico / self.nome

    def _texto(self, parte):
        arquivo = self._conteudo(parte).with_suffix(".txt")
        return arquivo.read_text(encoding="utf-8").strip() if arquivo.exists() else ""

    @cached_property
    def titulo(self):
        """No começo de cada arquivo há um comentário como "Exercício 1: Título"."""
        return self.titulo_em(self.linguagens[0])

    def titulo_em(self, linguagem):
        linhas = self.original(linguagem).read_text(encoding="utf-8").splitlines()
        return next(linha.partition(":")[2].strip() for linha in linhas if "Exercício" in linha)

    def saida_esperada(self, linguagem):
        """Fica nos comentários do cabeçalho, para o aluno também poder ver."""
        marca = linguagem.comentario
        linhas = iter(self.original(linguagem).read_text(encoding="utf-8").splitlines())
        texto = ""
        if any(linha == f"{marca} Saída esperada:" for linha in linhas):
            for linha in linhas:
                if not linha.startswith(f"{marca}   "):
                    break
                texto += linha[len(marca) + 3 :] + "\n"
        return texto

    def dicas(self, linguagem):
        """Da mais leve para a mais direta. No arquivo, são separadas por uma linha com "~"."""
        dicas = (para(dica, linguagem) for dica in self._texto("dicas").split("\n~\n"))
        return [dica for dica in dicas if dica]

    def teoria(self, linguagem):
        """O título, o que vale para todas as linguagens e como é nesta."""
        titulo, _, texto = self._texto("teoria").partition("\n")
        partes = secoes(texto)
        return titulo, partes.get("", ""), partes.get(linguagem.id, "")

    @cached_property
    def comparacao(self):
        """O trecho da solução em cada linguagem e o que é só dela, pelo id da linguagem."""
        return secoes(self._texto("comparacao"))

    @cached_property
    def regras(self):
        arquivo = self._conteudo("regras").with_suffix(".toml")
        if not arquivo.exists():
            return []
        dados = tomllib.loads(arquivo.read_text(encoding="utf-8"))
        return [
            Regra(r.get("exige") or r["proibe"], "proibe" in r, r["mensagem"], tuple(r.get("linguagens", ())))
            for r in dados["regra"]
        ]

    def voltar_ao_original(self, linguagem):
        arquivo = self.arquivo(linguagem)
        arquivo.parent.mkdir(parents=True, exist_ok=True)
        arquivo.write_bytes(self.original(linguagem).read_bytes())


def secoes(texto):
    """Separa um texto pelas linhas com [java], [cpp]... O que vem antes da primeira fica em ""."""
    partes, atual = {"": []}, ""
    for linha in texto.splitlines():
        if achado := SECAO.match(linha):
            atual = achado[1]
            partes[atual] = []
        else:
            partes[atual].append(linha)
    return {nome: "\n".join(linhas).strip("\n") for nome, linhas in partes.items()}


def para(texto, linguagem):
    """O que vale para todas, seguido do que é só desta."""
    partes = secoes(texto)
    return "\n".join(filter(None, (partes[""], partes.get(linguagem.id))))


class Curso:
    """Só conta os exercícios que existem em alguma das linguagens instaladas."""

    def __init__(self, raiz, instaladas):
        self.instaladas = instaladas
        pastas = sorted((raiz / "conteudo" / "originais").glob("*/ex*"))
        exercicios = [Exercicio(raiz, pasta.parent.name, pasta.name) for pasta in pastas]
        self.exercicios = [e for e in exercicios if self.disponiveis(e)]
        self._progresso = raiz / ".progresso"
        self._feitos, self._ultima = self._ler()

    def _ler(self):
        try:
            dados = json.loads(self._progresso.read_text(encoding="utf-8"))
            return {nome: set(ids) for nome, ids in dados["feitos"].items()}, dados["linguagem"]
        except (OSError, ValueError, KeyError, AttributeError):
            return {}, None

    def _salvar(self):
        feitos = {nome: sorted(ids) for nome, ids in sorted(self._feitos.items()) if ids}
        texto = json.dumps({"linguagem": self._ultima, "feitos": feitos}, indent=1) + "\n"
        novo = self._progresso.with_name(".progresso.novo")
        novo.write_text(texto, encoding="utf-8")
        novo.replace(self._progresso)

    @property
    def linguagem(self):
        """A última usada, para reabrir nela."""
        usada = por_id(self._ultima)
        return usada if usada in self.instaladas else self.instaladas[0]

    @linguagem.setter
    def linguagem(self, linguagem):
        if linguagem.id != self._ultima:
            self._ultima = linguagem.id
            self._salvar()

    def disponiveis(self, exercicio):
        return [linguagem for linguagem in exercicio.linguagens if linguagem in self.instaladas]

    def linguagem_para(self, exercicio):
        """A última usada ou, se o exercício não existe nela, a primeira em que existe."""
        disponiveis = self.disponiveis(exercicio)
        return self.linguagem if self.linguagem in disponiveis else disponiveis[0]

    @property
    def total_feitos(self):
        return sum(map(self.feito, self.exercicios))

    @property
    def por_topico(self):
        return [(topico, list(grupo)) for topico, grupo in groupby(self.exercicios, lambda e: e.topico)]

    def feito(self, exercicio, linguagem=None):
        """Sem a linguagem, só está feito depois de passar em todas."""
        if linguagem:
            return linguagem.id in self._feitos.get(exercicio.nome, set())
        return not self.faltam(exercicio)

    def faltam(self, exercicio):
        """As linguagens em que ainda não passou, só entre as que existem nele e estão instaladas."""
        return [l for l in self.disponiveis(exercicio) if not self.feito(exercicio, l)]

    def passou_em_alguma(self, exercicio):
        return any(self.feito(exercicio, l) for l in exercicio.linguagens)

    def por_numero(self, numero):
        return next((e for e in self.exercicios if e.numero == numero), None)

    def primeiro_pendente(self):
        return next((e for e in self.exercicios if not self.feito(e)), None)

    def proximo_pendente(self, atual):
        """O próximo depois do atual; se não houver, volta aos que foram pulados."""
        depois = (e for e in self.exercicios if e.numero > atual.numero and not self.feito(e))
        return next(depois, None) or self.primeiro_pendente()

    def preparar_exercicios(self):
        """Cria em exercicios/ as cópias que ainda não existem, sem tocar nas que o aluno já editou."""
        for exercicio in self.exercicios:
            for linguagem in exercicio.linguagens:
                if not exercicio.arquivo(linguagem).exists():
                    exercicio.voltar_ao_original(linguagem)

    def marcar_feito(self, exercicio, linguagem):
        if not self.feito(exercicio, linguagem):
            self._feitos.setdefault(exercicio.nome, set()).add(linguagem.id)
            self._salvar()

    def recomecar(self, exercicio, linguagem):
        exercicio.voltar_ao_original(linguagem)
        self._feitos.get(exercicio.nome, set()).discard(linguagem.id)
        self._salvar()

    def recomecar_tudo(self):
        for exercicio in self.exercicios:
            for linguagem in exercicio.linguagens:
                exercicio.voltar_ao_original(linguagem)
        self._feitos.clear()
        self._salvar()
