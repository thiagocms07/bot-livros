from random import choice
from requests import Response

def gerarStringRandomica(caracteres: str, quantidade: int) -> str:
    stringRandomica = ""
    for _ in range(quantidade):
        stringRandomica += choice(caracteres)
    return stringRandomica

def downloadImagem(
    requisicao: Response, nomeDiretorio: str, nomeArquivo: str, extensaoArquivo: str
) -> str:
    caminhoArquivo = f"{nomeDiretorio}/{nomeArquivo}.{extensaoArquivo}"
    with open(caminhoArquivo, "wb") as arquivo:
        arquivo.write(requisicao.content)
    return caminhoArquivo