import subprocess
from platform import system
from colorama import init, deinit
from colorama.ansi import Fore, Style

def mostrarOpcoes(*opcoes: str) -> None:
    if len(opcoes) < 2:
        raise ValueError("Essa função precisa de pelo menos dois (2) valores")

    verificacaoOpcao = lambda x: isinstance(x, str) and x != ""
    opcoesFiltradas = enumerate(filter(verificacaoOpcao, opcoes))
    modeloOpcao = "[{}] - {}"

    init()
    for indice, opcao in opcoesFiltradas:
        print(modeloOpcao.format(Fore.GREEN + str(indice) + Style.RESET_ALL, opcao.strip()))
    deinit()

def limparOpcoes() -> None:
    comando = "cls" if system().lower() == "windows" else "clear"
    subprocess.run(comando, shell=True)
