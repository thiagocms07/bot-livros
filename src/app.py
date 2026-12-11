from modules import *
from pytz import timezone
from datetime import datetime
import re


def app() -> None:
    def validarEscolha(entrada: str, *opcoes: str):
        if entrada == "":
            raise ValueError("Precisamos de alguma uma opção válida.")
        if not isinstance(opcoes, tuple) and len(opcoes) < 1:
            raise ValueError("O valor não deve ser negativo ou menor que um (1).")

        return any(
            [
                not len(entrada) == 1,
                not entrada in map(lambda x: str(x), range(len(opcoes))),
            ]
        )

    automacao = None
    controle = True
    tentativas = 2
    escolha = ""
    opcoes = [
        "Deseja criar uma coleção de livros",
        "Deseja visualizar coleção de livros",
        "Deseja atualizar coleção de livros",
        "Deseja encerrar o programa",
    ]
    opcoesExcecao = [
        "Deseja continuar à utilizar o programa",
        "Deseja encerrar o programa",
    ]

    limparOpcoes()
    while controle:
        try:
            limparOpcoes()
            mostrarOpcoes(*opcoes)
            escolha = input("Digite o número da opção desejada: ").strip()
            escolhaFiltrada = re.sub(r"\D", "", escolha)
            if validarEscolha(escolhaFiltrada, *opcoes):
                for _ in map(lambda x: str(x), range(tentativas)):
                    escolha = input("Digite o número da opção desejada: ").strip()
                    escolhaFiltrada = re.sub(r"\D", "", escolha)
                    if not validarEscolha(escolhaFiltrada, *opcoes):
                        break
                else:
                    raise Exception("Você tentou três (3) vezes e nada!")
            limparOpcoes()
            escolhaFiltrada = int(escolhaFiltrada)
            match escolhaFiltrada:
                case 0:
                    quantidade = int(input("Digite a quantidade de livros: ").strip())
                    categoria = input("Digite a categoria do livro: ").strip().lower()
                    automacao = Automacao(categoria)
                    livros = {}

                    automacao.navegarPorCategoria()
                    automacao.acessarTodosResultados()
                    quantidadeLivros = automacao.contarQuantosLivros()
                    for indice in range(quantidade):
                        if indice == quantidadeLivros:
                            automacao.acessarProximaSecao()
                        automacao.acessarLivro(indice)
                        livro = automacao.coletarInformacoes()
                        livros[livro["titulo"]] = livro.copy()
                        livros[livro["titulo"]]["indice"] = indice
                        livros[livro["titulo"]]["horário"] = str(
                            datetime.now(timezone("America/Sao_Paulo"))
                            .time()
                            .strftime("%H:%M")
                        )
                        del livro
                        automacao.retornarPaginaAnterior()
                    colecao = {}
                    colecao["codigo"] = gerarStringRandomica("1234567890", 8)
                    colecao["livros"] = livros.copy()
                    colecao["data"] = str(
                        datetime.now(timezone("America/Sao_Paulo"))
                        .today()
                        .strftime("%d-%m-%Y")
                    )
                    del livros
                    automacao.pararAutomacao()
                case 1:
                    pass
                case 2:
                    pass
                case 3:
                    pass
        except Exception as erro:
            print(erro)
            exit()


if __name__ == "__main__":
    app()
