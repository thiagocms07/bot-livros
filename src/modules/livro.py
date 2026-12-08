from dataclasses import dataclass

@dataclass
class Livro:
    titulo: str = ""
    autor: str = ""
    sinopse: str = ""
    descricao: str = ""
    caminhoImagem: str = ""

