from src import *
from pytz import timezone
from datetime import datetime

def app():
    alternativas = [
        "Deseja coletar livros",
        "Deseja ver coleções de livros",
        "Deseja limpar coleções de livros",
        "Deseja encerrar o programa",
    ]
    alternativasExcepcao = [
        "Deseja continuar o programa", 
        "Deseja encerrar o programa"
    ]

    try:
        exibirAlternativas(*alternativas)
        escolha = input("Digite o número da opção: ")
        pass
    except Exception as erro:
        pass
    except TypeError as erro:
        pass
    except ValueError as erro:
        pass
    finally:
        pass


if __name__ == "__main__":
    app()
    print("Deu certo")
