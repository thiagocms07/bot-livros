import subprocess
from platform import system
from colorama import init, deinit
from colorama.ansi import Fore, Style
from random import choice

def exibirAlternativas(*alternativas: str) -> None:
    if len(alternativas) == 0 or len(alternativas) == 1:
        raise ValueError("Essa função precisa de pelo menos dois (2) valores")

    verificacaoAlternativa = lambda x: isinstance(x, str) and x != ""
    alternativasFiltradas = enumerate(
        filter(verificacaoAlternativa, alternativas), start=1
    )
    modeloAlternativa = "[{}] - {}"

    init()
    for indice, alternativa in alternativasFiltradas:
        print(
            modeloAlternativa.format(
                Fore.GREEN + str(indice) + Style.RESET_ALL, alternativa
            )
        )
    deinit()


def limparTerminal() -> None:
    comando = "cls" if system().lower() == "windows" else "clear"
    subprocess.run(comando, shell=True)

def gerarStringRandomica(caracteres: str, quantidade: int) -> str:
    stringRandomica = ""
    for _ in range(quantidade):
        stringRandomica += choice(caracteres)
    return stringRandomica