import csv
from pathlib import Path
from datetime import datetime
from datetime import date

PASTA = Path(__file__).parent
CAMINHO_APPS = PASTA / "apps-google-play.csv"
CAMINHO_FAVORITOS = PASTA / "apps-favoritos.csv"
CAMPOS_FAVORITO = ["titulo", "categoria", "nota", "avaliacoes", "tamanho", "instalacoes", "tipo", "preco", "faixa_p", "classificacao", "generos", "atualizado_em", "status", "comentario"]


def ler_apps():
    """Lê o CSV de apps e devolve uma lista de dicionários.

    Os valores vêm do jeito que estão no arquivo, ou seja, como texto:
    {"titulo": "Sharp Objects", "preco": "£47.82", "nota": "Four", ...}
    """
    apps = []
    try:
        with open(CAMINHO_APPS, "r", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)
            for linha in leitor:
                apps.append(linha)
    except FileNotFoundError:
        print("O arquivo apps-google-play.csv não foi encontrado")
    except Exception as error:
        print("Algum erro aconteceu na leitura do arquivo", error)

    return apps

def calcular_preco_medio(apps):
    """Soma os preços de todos os apps e divide pelo total."""
    soma: float = 0
    for app in apps:
        soma += app["preco"]
    preco_medio: float = soma / len(apps)
    return preco_medio

def contar_nota_maior_igual_quatro_ponto_cinco(apps):
    """Conta quantos apps têm a nota 4.5 <="""
    contador: int = 0
    for app in apps:
        if app["nota"] >= 4.5:
            contador += 1

    return contador

def encontrar_mais_instalacao(apps):
    """Encontra e devolve o app de maior instalação."""
    mais_instalacao = apps[0]
    for app in apps:
        if app["instalacoes"] > mais_instalacao["instalacoes"]:
            mais_instalacao = app
    return mais_instalacao

def encontrar_menor_tamanho(apps, lista_tamanho):
    """Encontra e devolve o app de menor tamanho."""
    if lista_tamanho[apps[0]["apps"]] == "M":
        menos_tamanho = apps[0]["tamanho"]*1024
        app_menor_tamanho = apps[0]
    else:
        menos_tamanho = apps[0]["tamanho"]
        app_menor_tamanho = apps[0]
    for app in apps:
        if app["tamanho"] == "Varies with device":
            continue
        if lista_tamanho[app["apps"]] == "M":
            app["tamanho"] *= 1024
        if app["tamanho"] < menos_tamanho:
            menos_tamanho = app["tamanho"]
            app_menor_tamanho = app
        if lista_tamanho[app["apps"]] == "M":
            app["tamanho"] /= 1024
    return app_menor_tamanho

def criar_lista_tamanho(apps):
    """Cria uma lista de tamanho dos apps.

    Se o tamanho tem megabytes adiciona na lista o nome do app e caracter de 'M',
    senão adiciona caracter de 'k' (kilobytes).
    """
    lista_tamanho = {}
    for app in apps:
        if app["tamanho"] != "Varies with device":
            if "M" in app["tamanho"]:
                lista_tamanho[app["app"]] = "M"
            elif "k" in app["tamanho"]:
                lista_tamanho[app["app"]] = "k"
        else:
            lista_tamanho[app["app"]] = "Varies with device"
    return lista_tamanho   

def converter_data(data):
    """Converte a data de atualização em uma date
    como exemplo, 'August 1, 2018' -> 2018-08-01"""
    data_t = datetime.strptime(data, "%B %d, %Y").date()
    return data_t

def converter_data_type_str_para_date(data_t):
    """Converte a data que está no tipo str como exemplo, '2018-07-05' para 2018-07-05"""
    return date.fromisoformat(data_t)

def converter_data_formato_inicial(data_t):
    """COnverte o date para o formato inicial, 2018-08-01 -> 'August 1, 2018'"""
    data_inicial = data_t.strftime("%B, %d, %Y")
    return data_inicial

def converter_instalacao(instalacao):
    """Converte as instalacao para número inteiro"""
    tabela = str.maketrans({
        ',': '',
        '+': ''
    })
    num_instalacao = instalacao.translate(tabela)
    return int(num_instalacao)

def converter_nota(nota):
    """Converte a nota para o tipo float"""
    return float(nota)

def converter_avaliacao(avaliacao):
    """Converte as avaliacoes para o tipo inteiro"""
    return int(avaliacao)

def converter_tamanho(tamanho):
    """Converte o tamanho para o tipo float se não é 'Varies with device'"""
    if tamanho != "Varies with device":
        return float(tamanho.replace("M", "").replace("k", ""))
    return tamanho

def converter_preco(preco):
    """Converte o preco para o tipo float"""
    return float(preco.replace("$", ""))

def add_separador_milhar(valor):
    """Converter o valor int para string e list de char, 
    adiciona separador milhar em cada índice"""
    chars = list(str(valor))
    chars.reverse()
    aux=0
    for i in range(3, len(chars), 3):
        chars.insert(i+aux, ".")
        aux+=1
    chars.reverse()
    chars = "".join(chars)
    return chars

def faixa_preco(preco):
    """Converte o preco em uma categoria de acordo com o valor"""
    preco = converter_preco(preco)

    if(preco == 0.0):
        faixa = "gratis"
    elif(preco > 0.0 and preco < 2.0):
        faixa = "barato"
    elif(preco > 2.0 and preco < 5.0):
        faixa = "medio"
    elif(preco > 5.0):
        faixa = "caro"

    return faixa

def converter_tamanho_em_kilobyte_ordena(apps, lista_tamanho, reverse):
    """Converte o tamanho megabyte (M) para kilobyte (k) e realiza ordenação"""
    apps_apenas_valores = []
    apps_varies_with_device = []
    for app in apps:
        if app["tamanho"] != "Varies with device":
            if lista_tamanho[app["apps"]] == "M":
                app["tamanho"] *= 1024.0
            apps_apenas_valores.append(app)
        else:
            apps_varies_with_device.append(app)
    if reverse:
        apps_valores_ordenados = sorted(apps_apenas_valores, key=lambda app: app["tamanho"], reverse=True)
    else:
        apps_valores_ordenados = sorted(apps_apenas_valores, key=lambda app: app["tamanho"])
    for app in apps_valores_ordenados:
        if lista_tamanho[app["apps"]] == "M":
            app["tamanho"] /= 1024.0

    apps_ordenados = apps_valores_ordenados + apps_varies_with_device
    return apps_ordenados

def preparar_apps(linhas):
    """Recebe as linhas lidas do CSV e devolve os apps com preço e nota em número."""
    apps = []
    for linha in linhas:
        app = {
            "apps": linha["app"],
            "categoria": linha["categoria"],
            "nota": converter_nota(linha["nota"]),
            "avaliacoes": converter_avaliacao(linha["avaliacoes"]),
            "tamanho": converter_tamanho(linha["tamanho"]),
            "instalacoes": converter_instalacao(linha["instalacoes"]),
            "tipo": linha["tipo"],
            "preco": converter_preco(linha["preco"]),
            "faixa_p": faixa_preco(linha["preco"]),
            "classificacao": linha["classificacao"],
            "generos": linha["generos"],
            "atualizado_em": converter_data(linha["atualizado_em"])
        }
        apps.append(app)
    return apps

def carregar_apps():
        """Lê o CSV e já devolve os apps prontos para usar."""
        return preparar_apps(ler_apps())

def salvar_favorito(app):
    """Acrescenta um app no fim do arquivo de favoritos (modo "a")."""
    arquivo_ja_existia = CAMINHO_FAVORITOS.exists()
    with open(CAMINHO_FAVORITOS, "a", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS_FAVORITO)
        if not arquivo_ja_existia:
            escritor.writeheader()
        escritor.writerow({
            "titulo": app["apps"],
            "categoria": app["categoria"],
            "nota": app["nota"],
            "avaliacoes": app["avaliacoes"],
            "tamanho": app["tamanho"],
            "instalacoes": app["instalacoes"],
            "tipo": app["tipo"],
            "preco": app["preco"],
            "faixa_p": app["faixa_p"],
            "classificacao": app["classificacao"],
            "generos": app["generos"],
            "atualizado_em": app["atualizado_em"],
            "status": "Não instalado",
            "comentario": "",
        })


def carregar_favoritos():
    """Lê os favoritos e devolve um dicionário: {titulo: dados do favorito}."""
    favoritos = {}
    try:
        with open(CAMINHO_FAVORITOS, encoding="utf-8", newline="") as arquivo:
            leitor = csv.DictReader(arquivo)
            for linha in leitor:
                favoritos[linha["titulo"]] = {
                    "categoria": linha["categoria"],
                    "nota": converter_nota(linha["nota"]),
                    "avaliacoes": converter_avaliacao(linha["avaliacoes"]),
                    "tamanho": converter_tamanho(linha["tamanho"]),
                    "instalacoes": converter_instalacao(linha["instalacoes"]),
                    "tipo": linha["tipo"],
                    "preco": converter_preco(linha["preco"]),
                    "faixa_p": faixa_preco(linha["preco"]),
                    "classificacao": linha["classificacao"],
                    "generos": linha["generos"],
                    "atualizado_em": converter_data_type_str_para_date(linha["atualizado_em"]),
                    "status": linha["status"],
                    "comentario": linha["comentario"],
                }
    except FileNotFoundError:
        pass
    return favoritos

def gravar_favoritos(favoritos):
    """Reescreve o arquivo inteiro com os favoritos do dicionário (modo "w")."""
    with open(CAMINHO_FAVORITOS, "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS_FAVORITO)
        escritor.writeheader()
        for titulo, favorito in favoritos.items():
            escritor.writerow({
                "titulo": titulo,
                "categoria": favorito["categoria"],
                "nota": favorito["nota"],
                "avaliacoes": favorito["avaliacoes"],
                "tamanho": favorito["tamanho"],
                "instalacoes": favorito["instalacoes"],
                "tipo": favorito["tipo"],
                "preco": favorito["preco"],
                "faixa_p": favorito["faixa_p"],
                "classificacao": favorito["classificacao"],
                "generos": favorito["generos"],
                "atualizado_em": favorito["atualizado_em"],
                "status": favorito["status"],
                "comentario": favorito["comentario"],
            })


if __name__ == "__main__":
    apps = ler_apps()
    print("Qtde", len(apps))
    print(type(apps[0]["nota"]))