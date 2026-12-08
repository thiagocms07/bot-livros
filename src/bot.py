from selenium.webdriver import Chrome, ChromeService, ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from os import getcwd, mkdir, path
from time import sleep
from requests import get
from string import digits, ascii_letters
from .utils import gerarStringRandomica, downloadImagem

class Automacao:
    __instante = None
    __tempoEspera = 7
    __url = "https://www.amazon.com.br/amz-books/store"
    __diretorioImagens = "imagens"

    def __new__(cls, *args, **kargs):
        if cls.__instante is None:
            cls.__instante = super().__new__(cls)
        return cls.__instante

    def __init__(self, categoria: str) -> None:
        if hasattr(self, "categoria"):
            return

        self.categoria = categoria
        self.iniciarAutomacao()

    def iniciarAutomacao(self) -> None:
        if hasattr(self, "__driver"):
            return
        
        opcoes = ["--start-maximized", "--lang=pt-BR", "--incognito"]
        self.__driver: Chrome = self.__configurarDriver(*opcoes)
        self.__driver.get(self.__url)

    def __configurarDriver(self, *opcoes: str) -> Chrome:
        verificarOpcoes = lambda x: (
            str(x).startswith("--") and isinstance(x, str) and x != ""
        )
        opcoesFiltradas = list(filter(verificarOpcoes, opcoes))
        chromeOptions = ChromeOptions()
        chromeService = ChromeService()

        if len(opcoesFiltradas) == 1:
            chromeOptions.add_argument(opcoesFiltradas[0])
        elif len(opcoesFiltradas) > 1:
            for opcao in opcoesFiltradas:
                chromeOptions.add_argument(opcao)
        chromeOptions.add_experimental_option(
            "prefs",
            {
                "download.default_directory": getcwd() + r"\imgs",
                "download.prompt_for_download": False,
                "download.directory_upgrade": True,
                "safebrowsing.enabled": True,
            },
        )

        return Chrome(options=chromeOptions, service=chromeService)

    def retornarInicio(self) -> None:
        self.__driver.get("https://www.amazon.com.br/amz-books/store?")
        sleep(self.__tempoEspera)

    def retornarPaginaAnterior(self) -> None:
        self.__driver.back()
        sleep(self.__tempoEspera)

    def navegarPorCategoria(self) -> None:
        subNavegacaoElemento = self.__driver.find_element(By.ID, "nav-subnav")
        categoriaElemento = subNavegacaoElemento.find_elements(By.TAG_NAME, "a")[1]
        ActionChains(self.__driver).move_to_element(categoriaElemento).perform()
        caixaElemento = WebDriverWait(self.__driver, self.__tempoEspera * 2).until(
            EC.presence_of_element_located(
                (By.ID, "nav-flyout-lt:subnav-flyout-index-1")
            )
        )

        for opcaoElemento in caixaElemento.find_elements(By.CLASS_NAME, "nav_a"):
            if opcaoElemento.text.lower() == self.categoria:
                opcaoElemento.click()
                break
            continue
        else:
            raise ValueError("Não existe essa categoria! Tente Novamente.")
        sleep(self.__tempoEspera)

    def acessarTodosResultados(self) -> None:
        if self.__driver.title.lower() != f"livros de {self.categoria} | amazon.com.br":
            raise Exception(
                "Esse método não funciona nessa página! Verifique o que houve."
            )

        self.__driver.find_element(By.ID, "apb-desktop-browse-search-see-all").click()
        secaoElemento = WebDriverWait(self.__driver, self.__tempoEspera * 2).until(
            EC.visibility_of_element_located((By.ID, "p_n_feature_browse-bin"))
        )
        secaoElemento.find_elements(By.TAG_NAME, "a")[1].click()
        sleep(self.__tempoEspera)

    def acessarLivro(self, indice: int) -> None:
        livroElemento = WebDriverWait(self.__driver, self.__tempoEspera * 2).until(
            EC.visibility_of_all_elements_located(
                (
                    By.CLASS_NAME,
                    "sg-col-4-of-4.sg-col-20-of-24.s-result-item.s-asin.sg-col-16-of-20.sg-col.sg-col-12-of-12.s-widget-spacing-small.sg-col-8-of-8.sg-col-12-of-16",
                )
            )
        )[indice]
        livroElemento.find_elements(By.TAG_NAME, "a")[0].click()
        sleep(self.__tempoEspera)

    def contarQuantosLivros(self) -> int:
        return len(
            livroElemento=WebDriverWait(self.__driver, self.__tempoEspera * 2).until(
                EC.visibility_of_all_elements_located(
                    (
                        By.CLASS_NAME,
                        "sg-col-4-of-4.sg-col-20-of-24.s-result-item.s-asin.sg-col-16-of-20.sg-col.sg-col-12-of-12.s-widget-spacing-small.sg-col-8-of-8.sg-col-12-of-16",
                    )
                )
            )
        )

    def acessarProximaSecao(self) -> None:
        paginacaoElemento = WebDriverWait(self.__driver, self.__tempoEspera * 2).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "s-pagination-strip"))
        )
        botaoElemento = paginacaoElemento.find_elements(
            By.CLASS_NAME, "s-list-item-margin-right-adjustment"
        )[-1]
        botaoElemento.click()
        sleep(self.__tempoEspera)

    def coletarInformacoes(self) -> dict:
        livro = {
            "titulo": "",
            "autor": "",
            "descricao": "",
            "detalhes": {},
            "caminhoImagem": "",
        }
        textoDescricao = ""

        livro["titulo"] = self.__driver.find_element(By.ID, "productTitle").text.strip()
        autorElemento = self.__driver.find_element(By.CLASS_NAME, "author.notFaded")
        livro["autor"] = autorElemento.find_element(By.TAG_NAME, "a").text.strip()
        descricaoElemento = self.__driver.find_element(
            By.ID, "bookDescription_feature_div"
        )
        descricaoSubelementos = descricaoElemento.find_elements(By.TAG_NAME, "span")
        if (len(descricaoSubelementos)) > 1:
            for paragrafoElemento in descricaoSubelementos:
                texto = paragrafoElemento.text.strip()
                if "a-text-bold" in paragrafoElemento.get_attribute("class"):
                    livro["sinopse"] = texto
                    continue
                if "Leia mais" in texto:
                    continue
                texto += texto + "\r\n\r\n"
                textoDescricao += texto
        else:
            textoDescricao = (
                descricaoElemento.find_element(
                    By.ID, "bookDescription_feature_div"
                ).text.strip()
                or ""
            )

        livro["descricao"] = textoDescricao
        livro["caminhoImagem"] = self.__driver.find_element(
            By.ID, "landingImage"
        ).get_attribute("src")

        return livro

    def coletarImagem(self, caminhoImagem: str) -> str:
        if not isinstance(caminhoImagem, str):
            raise TypeError(
                "O argumento passado no parâmetro precisa ser uma string! Tente Novamente"
            )

        requisicao = get(caminhoImagem)
        if requisicao.status_code == 200:
            quantidade = 32
            caracteres = ascii_letters + digits
            nomeArquivo = gerarStringRandomica(caracteres, quantidade)
            extensaoArquivo = caminhoImagem.split(".")[-1].strip()
            if not path.exists(self.__diretorioImagens):
                mkdir(f"./{self.__diretorioImagens}")
            return downloadImagem(
                requisicao, self.__diretorioImagens, nomeArquivo, extensaoArquivo
            )
        else:
            raise ValueError("Aconteceu alguma coisa de errado. Tente Novamente!")

    def pararAutomacao(self) -> None:
        self.__driver.close()


if __name__ == "__main__":
    automacao = Automacao("romance")
    automacao.navegarPorCategoria()
    automacao.acessarTodosResultados()
    automacao.acessarLivro(1)
    livro = automacao.coletarInformacoes()
    livro["caminhoImagem"] = automacao.coletarImagem(livro)
    print("Deu tudo certo")
