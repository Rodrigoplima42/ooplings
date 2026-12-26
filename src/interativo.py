"""Observa o arquivo do exercício atual, reavalia a cada vez que é salvo e responde às teclas."""

import threading
import time

import tela
from executor import aquecer, avaliar
from linguagens import LINGUAGENS
from terminal import APAGAR, ENTER, ESC, FIM, amarelo, apagado, limpar, negrito

INTERVALO = 0.2
ESTABILIZAR = 0.04
NUMEROS = [str(numero) for numero in range(1, len(LINGUAGENS) + 1)]


class Interativo:
    def __init__(self, curso, terminal):
        self.curso = curso
        self.terminal = terminal
        self.aviso = ""
        self.confirmando = ""  # a tecla que só vale se for apertada de novo
        self.mostrando = "resultado"  # ou "teoria", ou "comparacao"
        self.comparadas = set()  # os exercícios cuja comparação já foi aberta

    def rodar(self, inicial):
        self.ir_para(inicial)
        # Só agora, para não atrasar o primeiro resultado.
        threading.Thread(target=aquecer, args=(self.curso.instaladas,), daemon=True).start()
        continuar = True
        while continuar:
            tecla = self.terminal.tecla(INTERVALO)
            if tecla is not None:
                continuar = self.tratar(tecla.lower())
            elif self.arquivo_mudou():
                self.avaliar()

    def tratar(self, tecla):
        """Devolve False quando é hora de sair."""
        if tecla not in (*NUMEROS, "d", "e", "c", "n", "p", "l", "r", "t", "s", "q", ""):
            return True  # a tela continua como está
        confirmou = self.confirmando == tecla
        mostrava, self.mostrando = self.mostrando, "resultado"
        self.confirmando = self.aviso = ""
        match tecla:
            case "d":
                if self.dicas_visiveis == len(self.atual.dicas(self.linguagem)):
                    self.aviso = "Essas são todas as dicas deste exercício."
                else:
                    self.dicas_visiveis += 1
                self.desenhar()
            case "e":
                self.mostrando = "resultado" if mostrava == "teoria" else "teoria"
                self.desenhar()
            case "c":
                self.comparar(mostrava, confirmou)
            case "n" if not self.curso.feito(self.atual):
                faltam = tela.nomes(self.curso.faltam(self.atual))
                self.aviso = f"Ainda falta passar em {faltam}.\nPara deixar para depois, aperte p."
                self.desenhar()
            case "n" | "p":
                return self.avancar()
            case "l":
                self.escolher_no_mapa()
            case "r" if confirmou:
                self.curso.recomecar(self.atual, self.linguagem)
                self.ir_para(self.atual)
            case "r":
                self.confirmando = "r"
                self.aviso = (
                    f"Isso apaga o que você escreveu neste exercício em {self.linguagem.nome}. "
                    "Aperte r de novo\npara confirmar."
                )
                self.desenhar()
            case "t":
                self.confirmar_recomeco_de_tudo()
            case "s" | "q" | "":  # o vazio é o FIM da entrada
                return False
            case numero:
                self.escolher_linguagem(LINGUAGENS[int(numero) - 1], mostrava)
        return True

    def escolher_linguagem(self, linguagem, mostrava):
        """Na comparação, escolhe com qual comparar. Fora dela, troca a do exercício."""
        if linguagem not in self.atual.linguagens:
            self.mostrando = mostrava
            self.aviso = f"Este exercício não existe em {linguagem.nome}, porque lá a ideia não se aplica."
        elif mostrava == "comparacao":
            self.mostrando = mostrava
            if linguagem != self.linguagem:
                self.outra = linguagem
        elif linguagem not in self.curso.instaladas:
            self.aviso = f"Para usar {linguagem.nome}, instale {linguagem.precisa}."
        elif linguagem != self.linguagem:
            self.curso.linguagem = linguagem
            self.ir_para(self.atual)
            return
        self.desenhar()

    def comparar(self, mostrava, confirmou):
        outras = [l for l in self.atual.linguagens if l != self.linguagem]
        if mostrava == "comparacao":
            pass  # volta ao resultado
        elif not outras:
            self.aviso = f"Este exercício só existe em {self.linguagem.nome}."
        elif not self.curso.passou_em_alguma(self.atual):
            self.aviso = "A comparação abre depois que você passar em uma das linguagens."
        elif confirmou or self.atual.nome in self.comparadas:
            self.comparadas.add(self.atual.nome)
            self.outra = outras[0]
            self.mostrando = "comparacao"
        else:
            self.confirmando = "c"
            self.aviso = "Isso mostra a solução nas outras linguagens. Aperte c de novo para ver."
        self.desenhar()

    def avancar(self):
        proximo = self.curso.proximo_pendente(self.atual)
        if proximo is None:
            print()
            tela.fim()
            return False
        self.ir_para(proximo)
        return True

    def ir_para(self, exercicio):
        self.atual = exercicio
        self.linguagem = self.curso.linguagem_para(exercicio)
        self.outra = None
        self.dicas_visiveis = 0
        self.avaliar()

    def avaliar(self):
        self.aviso = self.confirmando = ""
        self.mostrando = "resultado"
        limpar()
        tela.cabecalho(self.curso, self.atual, self.linguagem)
        espera = "Rodando..." if self.linguagem.pronta else f"Preparando o {self.linguagem.nome}..."
        print(apagado(espera), flush=True)
        if not self.arquivo.exists():
            self.atual.voltar_ao_original(self.linguagem)
        self.conteudo = self.arquivo.read_bytes()
        self.resultado = avaliar(self.atual, self.linguagem)
        if self.resultado.passou:
            self.curso.marcar_feito(self.atual, self.linguagem)
        self.desenhar()

    @property
    def arquivo(self):
        return self.atual.arquivo(self.linguagem)

    def desenhar(self):
        limpar()
        tela.cabecalho(self.curso, self.atual, self.linguagem)
        match self.mostrando:
            case "teoria":
                tela.teoria(self.atual, self.linguagem)
            case "comparacao":
                tela.comparacao(self.atual, self.linguagem, self.outra)
            case _:
                self.desenhar_resultado()
        if self.aviso:
            print("\n" + amarelo(self.aviso))
        print("\n" + self.botoes(), flush=True)

    def desenhar_resultado(self):
        tela.resultado(self.resultado, self.linguagem)
        if self.resultado.passou:
            tela.solucao(self.atual, self.linguagem)
            tela.conclusao(self.curso, self.atual)
        if self.dicas_visiveis:
            tela.dicas(self.atual, self.linguagem, self.resultado, self.dicas_visiveis)

    def botoes(self):
        """Em duas linhas, para caber em 80 colunas: as do exercício e as do curso."""
        varias = len(self.atual.linguagens) > 1
        compara = varias and self.curso.passou_em_alguma(self.atual)
        comparando = self.mostrando == "comparacao"
        do_exercicio = {
            **({"1-5": "comparar com" if comparando else "linguagem"} if varias else {}),
            "d": "mais dica" if self.dicas_visiveis else "dica",
            "e": "voltar" if self.mostrando == "teoria" else "teoria",
            **({"c": "voltar" if comparando else "comparar"} if compara else {}),
            **({"n": "próximo"} if self.curso.feito(self.atual) else {"p": "pular"}),
        }
        do_curso = {"l": "lista", "r": "recomeçar", "t": "resetar tudo", "s": "sair"}
        linhas = "\n".join(
            "  ".join(f"{negrito(f'[{tecla}]')} {nome}" for tecla, nome in opcoes.items())
            for opcoes in (do_exercicio, do_curso)
        )
        return linhas if self.terminal.tecla_direta else linhas + apagado("  (tecla + Enter)")

    def escolher_no_mapa(self):
        limpar()
        tela.mapa(self.curso, self.atual)
        print("Número do exercício + Enter para ir, ou só Enter para voltar: ", end="", flush=True)

        numero = self.digitar(3, str.isdecimal)
        destino = self.curso.por_numero(int(numero)) if numero else None
        if destino:
            self.ir_para(destino)
            return
        if numero:
            self.aviso = f"Não existe o exercício {numero}."
        self.desenhar()

    def confirmar_recomeco_de_tudo(self):
        """Pede a palavra inteira, e não só uma tecla, porque apaga o trabalho do curso todo."""
        limpar()
        tela.mapa(self.curso, self.atual)
        print(amarelo("Isso apaga o que você escreveu em TODOS os exercícios, em todas as linguagens,"))
        print(amarelo("e volta ao primeiro. Não dá para desfazer."))
        print("\nDigite sim + Enter para confirmar, ou só Enter para voltar: ", end="", flush=True)

        if self.digitar(3, str.isalpha).lower() == "sim":
            self.curso.recomecar_tudo()
            self.ir_para(self.curso.exercicios[0])
        else:
            self.desenhar()

    def digitar(self, limite, aceita):
        """O que foi digitado até o Enter, só com as teclas aceitas, ou "" se a pessoa desistiu com Esc."""
        if not self.terminal.tecla_direta:
            self.terminal.tecla()  # o Enter que veio junto com a tecla do menu
        digitado = ""
        while True:
            tecla = self.terminal.tecla()
            if tecla == ENTER:
                return digitado
            if tecla in (ESC, FIM):
                return ""
            if tecla in APAGAR:
                if digitado:
                    digitado = digitado[:-1]
                    self.ecoar("\b \b")
            elif len(digitado) < limite and aceita(tecla):
                digitado += tecla
                self.ecoar(tecla)

    def ecoar(self, texto):
        if self.terminal.tecla_direta:
            print(texto, end="", flush=True)

    def arquivo_mudou(self):
        """Compara o conteúdo, e não a data, para não reavaliar quando nada mudou de fato."""
        lido = self.ler_ou_none()
        if lido is None or lido == self.conteudo:
            return False
        # O editor pode estar no meio da gravação: espera o conteúdo parar de mudar.
        while True:
            time.sleep(ESTABILIZAR)
            de_novo = self.ler_ou_none()
            if lido is not None and lido == de_novo:
                return True
            lido = de_novo

    def ler_ou_none(self):
        """None se o arquivo sumiu por um instante, como quando o editor salva trocando o arquivo."""
        try:
            return self.arquivo.read_bytes()
        except OSError:
            return None
