from src import exibirAlternativas, limparTerminal, Automacao
from selenium.common.exceptions import TimeoutException
from datetime import datetime
from pytz import timezone
import re


def app() -> None:
    loop = True
    alternativas = [
        "Deseja coletar livros",
        "Deseja ver coleções",
        "Deseja deletar coleções",
        "Deseja encerrar o programa",
    ]
    alternativasFinalizacao = [
        "Deseja continuar o programa",
        "Deseja encerrar o programa",
    ]

    limparTerminal()
    while loop:
        try:
            exibirAlternativas(*alternativas)
            entrada = input("Digite o número da alternativa: ").strip()
            entradaFiltrada = re.sub(r"\D", "", entrada)
            verificacoes = [
                len(entradaFiltrada) == 0,
                len(entradaFiltrada) >= 2,
                entradaFiltrada
                not in list(map(lambda x: str(x), range(1, len(alternativas) + 1)))
            ]

            if any(verificacoes):
                pass

            entradaFiltrada = int(entradaFiltrada)
            match entradaFiltrada:
                case 1:
                    pass
                case 2:
                    pass
                case 3:
                    pass
                case 4:
                    pass
            
        except Exception as excecao:
            limparTerminal()
            print(excecao)
            loop = False
        except ValueError as erro:
            limparTerminal()
            print(erro)
            loop = False


if __name__ == "__main__":
    app()
