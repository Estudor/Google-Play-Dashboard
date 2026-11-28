import streamlit as st
import dados, copy
from datetime import timedelta

STATUS = ["Não instalado", "Instalado", "Desinstalado"]
ORDENS = ["Nome app", "Menor preço", "Maior preço", "Melhor nota", "Maior instalação", "Menor instalação", "Maior tamanho", "Menor tamanho", "Data atualizado"]

def busca_com_titulo(apps, busca):
    """Retorna os apps que incluem esse texto no titulo"""
    encontrados = []
    for app in apps:
        if busca.lower().strip() in app["apps"].lower().strip():
            encontrados.append(app)
    return encontrados

def pegar_categorias(apps):
    """Retorna as categorias dos apps, sem repetidos (ordem alfabética)"""
    categorias = set()
    for app in apps:
        categorias.add(app["categoria"])
    return sorted(categorias)

def pegar_generos(apps):
    """Retorna as gêneros dos apps, sem repetidos (ordem alfabética)"""
    generos = set()
    for app in apps:
        generos.add(app["generos"])
    return sorted(generos)

def encontrar_com_categoria(apps, categoria):
    """Retorna apenas os apps da categoria escolhida"""
    if categoria == "Todas":
        return apps
    encontrados = []
    for app in apps:
        if app["categoria"] == categoria:
            encontrados.append(app)
    return encontrados

def listar_titulos(apps):
    titulos = []
    for app in apps:
        titulos.append(app["apps"])
    return titulos

def filtrar_recentes(apps):
    """Retorna apenas os apps atualizados dentro de um período de 1 mês (30 dias) da data_mais_recente"""
    data_mais_recente = apps[0]["atualizado_em"]
    for app in apps:
        if app["atualizado_em"] > data_mais_recente:
            data_mais_recente = app["atualizado_em"]

    encontrados = []
    for app in apps:
        if data_mais_recente - timedelta(days=30) <= (app["atualizado_em"]) <= data_mais_recente:
           encontrados.append(app)
    return(encontrados)

def somar_preco_favoritos(favoritos):
    "Somar o preço de todos os favoritos"
    total = 0
    for favorito in favoritos.values():
        total += favorito["preco"]
    return total

def calcular_tamanho_favoritos_instalado_desinstalado(favoritos, lista_tamanho):
    "Suomar o tamanho de todos os apps favoritos apenas instalado e subtrai desinstalado"
    total = 0
    favoritos_copia = copy.deepcopy(favoritos)
    for app, favorito in favoritos_copia.items():
        tamanho = favorito["tamanho"]
        if tamanho == "Varies with device":
            continue
        if lista_tamanho[app] == "M":
            tamanho *= 1024
        if favorito["status"] == "Instalado":
            total += tamanho
    return total

def identificar_tamanho(total_tamanho):
    "Identificar o valor se é capaz de representar como megabyte ou gigabyte"
    tam = "k"
    if total_tamanho >= 1048576:
        #Convertendo em gigabyte
        total_tamanho /= 1048576
        tam = "G"
    elif total_tamanho >= 1024:
        #Convertendo em megabyte
        total_tamanho /= 1024
        tam = "M"
    return total_tamanho, tam

def calcular_faixa_precos(apps):
    """Devolve o menor e o maior preço, em uma tupla: (10.0, 59.99)."""
    menor = apps[0]["preco"]
    maior = apps[0]["preco"]
    for app in apps:
        if app["preco"] < menor:
            menor = app["preco"]
        if app["preco"] > maior:
            maior = app["preco"]
    return menor, maior

def filtrar_por_preco(apps, minimo, maximo):
    """Devolve só os livros com preço entre o mínimo e o máximo."""
    resultado = []
    for app in apps:
        if app["preco"] >= minimo and app["preco"] <= maximo:
            resultado.append(app)
    return resultado

def categorias_dos_favoritos(favoritos):
    """Devolve o conjunto das categorias que aparecem nos favoritos."""
    categorias = set()
    for favorito in favoritos.values():
        categorias.add(favorito["categoria"])
    return categorias

def generos_dos_favoritos(favoritos):
    """Devolve o conjunto das categorias que aparecem nos favoritos."""
    generos = set()
    for favorito in favoritos.values():
        generos.add(favorito["generos"])
    return generos

def montar_tabela(apps, lista_tamanho):
    """Prepara as linhas que aparecem na tabela, com nomes de coluna amigáveis."""
    tabela = []
    for app in apps:
        if app["tamanho"] != "Varies with device":
            if lista_tamanho[app["apps"]] == "M":
                linha = {
                    "Apps": app["apps"],
                    "Categoria": app["categoria"],
                    "Nota": app["nota"],
                    "Avaliações": app["avaliacoes"],
                    "Tamanho": f"{app["tamanho"]}M",
                    "Instalações": f"{dados.add_separador_milhar(app["instalacoes"])}+",
                    "Tipo": app["tipo"],
                    "Preço": f"$ {app["preco"]}",
                    "Faixa preço": (app["faixa_p"]),
                    "Classificação": app["classificacao"],
                    "Gêneros": app["generos"],
                    "Atualizado em": dados.converter_data_formato_inicial(app["atualizado_em"])
                }
            elif lista_tamanho[app["apps"]] == "k":
                linha = {
                    "Apps": app["apps"],
                    "Categoria": app["categoria"],
                    "Nota": app["nota"],
                    "Avaliações": app["avaliacoes"],
                    "Tamanho": f"{app["tamanho"]}k",
                    "Instalações": f"{dados.add_separador_milhar(app["instalacoes"])}+",
                    "Tipo": app["tipo"],
                    "Preço": f"$ {app["preco"]}",
                    "Faixa preço": (app["faixa_p"]),
                    "Classificação": app["classificacao"],
                    "Gêneros": app["generos"],
                    "Atualizado em": dados.converter_data_formato_inicial(app["atualizado_em"])
                }
        else:
            linha = {
                "Apps": app["apps"],
                "Categoria": app["categoria"],
                "Nota": app["nota"],
                "Avaliações": app["avaliacoes"],
                "Tamanho": app["tamanho"],
                "Instalações": f"{dados.add_separador_milhar(app["instalacoes"])}+",
                "Tipo": app["tipo"],
                "Preço": f"$ {app["preco"]}",
                "Faixa preço": (app["faixa_p"]),
                "Classificação": app["classificacao"],
                "Gêneros": app["generos"],
                "Atualizado em": dados.converter_data_formato_inicial(app["atualizado_em"])
            }
        tabela.append(linha)
    return tabela

def montar_tabela_favoritos(favoritos, lista_tamanho):
    """Monta a tabela dos favoritos com os seguintes itens por app:"""
    tabela = []
    for titulo, favorito in favoritos.items():
        if favorito["tamanho"] != "Varies with device":
            if lista_tamanho[titulo] == "M":
                linha = {
                    "Título": titulo,
                    "Categoria": favorito["categoria"],
                    "Nota": favorito["nota"],
                    "Avaliações": favorito["avaliacoes"],
                    "Tamanho": f"{favorito["tamanho"]}M",
                    "Instalações": f"{dados.add_separador_milhar(favorito["instalacoes"])}+",
                    "Tipo": favorito["tipo"],
                    "Preço": f"$ {favorito['preco']}",
                    "Faixa preço": favorito["faixa_p"],
                    "Classificação": favorito["classificacao"],
                    "Gêneros": favorito["generos"],
                    "Atualizado em": dados.converter_data_formato_inicial(favorito["atualizado_em"]),
                    "Status": favorito["status"],
                    "Comentário": favorito["comentario"],
                }
            elif lista_tamanho[titulo] == "k":
                linha = {
                    "Título": titulo,
                    "Categoria": favorito["categoria"],
                    "Nota": favorito["nota"],
                    "Avaliações": favorito["avaliacoes"],
                    "Tamanho": f"{favorito["tamanho"]}k",
                    "Instalações": f"{dados.add_separador_milhar(favorito["instalacoes"])}+",
                    "Tipo": favorito["tipo"],
                    "Preço": f"$ {favorito['preco']}",
                    "Faixa preço": favorito["faixa_p"],
                    "Classificação": favorito["classificacao"],
                    "Gêneros": favorito["generos"],
                    "Atualizado em": dados.converter_data_formato_inicial(favorito["atualizado_em"]),
                    "Status": favorito["status"],
                    "Comentário": favorito["comentario"],
                }
        else:
            linha = {
                "Título": titulo,
                "Categoria": favorito["categoria"],
                "Nota": favorito["nota"],
                "Avaliações": favorito["avaliacoes"],
                "Tamanho": favorito["tamanho"],
                "Instalações": f"{dados.add_separador_milhar(favorito["instalacoes"])}+",
                "Tipo": favorito["tipo"],
                "Preço": f"$ {favorito["preco"]}",
                "Faixa preço": favorito["faixa_p"],
                "Classificação": favorito["classificacao"],
                "Gêneros": favorito["generos"],
                "Atualizado em": dados.converter_data_formato_inicial(favorito["atualizado_em"]),
                "Status": favorito["status"],
                "Comentario": favorito["comentario"],
            }
        tabela.append(linha)
    return tabela

def ordenar_apps(apps, ordem, lista_tamanho):
    """Devolve uma nova lista com os apps na ordem escolhida."""
    if ordem == "Menor preço":
        return sorted(apps, key=lambda app: app["preco"])
    elif ordem == "Maior preço":
        return sorted(apps, key=lambda app: app["preco"], reverse=True)
    elif ordem == "Melhor nota":
        return sorted(apps, key=lambda app: app["nota"], reverse=True)
    elif ordem == "Maior instalação":
        return sorted(apps, key=lambda app: app["instalacoes"], reverse=True)
    elif ordem == "Menor instalação":
        return sorted(apps, key=lambda app: app["instalacoes"])
    elif ordem == "Maior tamanho":
        return dados.converter_tamanho_em_kilobyte_ordena(apps, lista_tamanho, True)
    elif ordem == "Menor tamanho":
        return dados.converter_tamanho_em_kilobyte_ordena(apps, lista_tamanho, False)
    elif ordem == "Data atualizado":
        return sorted(apps, key=lambda app: app["atualizado_em"], reverse=True)
    return sorted(apps, key=lambda app: app["apps"])



def main():
    st.set_page_config(page_title="Dashboard - Google Play", page_icon="🗂️", layout="wide")
    st.title("🗂️ Dashboard - Google Play")

    aba_catalogo, aba_favoritos = st.tabs(["Catálogo", "Favoritos"])

    apps = dados.carregar_apps()
    def mostrar_catalogo(apps):
        """Mostra o catalogo de apps"""

        col1, col2, col3, col4, col5 = st.columns(5)
        qtd_apps = len(apps)
        col1.metric("Total de Apps", qtd_apps)
        
        preco_medio = dados.calcular_preco_medio(apps)
        col2.metric("Preço médio", f"${preco_medio:.2f}")

        nota_maior_igual_quatro_ponto_cinco = dados.contar_nota_maior_igual_quatro_ponto_cinco(apps)
        col3.metric("Qtd. apps nota >= 4.5", nota_maior_igual_quatro_ponto_cinco)

        mais_instalado = dados.encontrar_mais_instalacao(apps)
        col4.metric("App mais instalado", f"{dados.add_separador_milhar(mais_instalado["instalacoes"])}+")
        col4.caption(mais_instalado["apps"])

        lista_tamanho = dados.criar_lista_tamanho(dados.ler_apps())

        menor_tamanho = dados.encontrar_menor_tamanho(apps, lista_tamanho)
        col5.metric("App de menor tamanho", f"{menor_tamanho["tamanho"]}k")
        col5.caption(menor_tamanho["apps"])

        col_busca, col_categoria, col_ordem, col_recente = st.columns(4)
        busca = col_busca.text_input("Buscar apps")

        categoria = col_categoria.selectbox("Filtro de categorias", ["Todas"] + pegar_categorias(apps))
        apps_categoria = encontrar_com_categoria(apps, categoria)
        encontrados = busca_com_titulo(apps_categoria, busca)

        ordem = col_ordem.selectbox("Ordenar por", ORDENS)
        encontrados = ordenar_apps(encontrados, ordem, lista_tamanho)

        menor, maior = calcular_faixa_precos(apps)
        minimo, maximo = st.slider("Faixa de preço ($)", menor, maior, (menor, maior))
        encontrados = filtrar_por_preco(encontrados, minimo, maximo)

        recentes = col_recente.checkbox("Filtro recente atualizados")
        if recentes:
            encontrados = filtrar_recentes(encontrados)
        
        if (len(encontrados) == 0):
            st.warning("App não encontrado.")
        else:
            st.write("Apps encontrados", len(encontrados))    
            st.dataframe(montar_tabela(encontrados, lista_tamanho))

            titulo = st.selectbox("Escolha um app", listar_titulos(encontrados))
            if st.button("Adicionar aos favoritos"):
                favoritos = dados.carregar_favoritos()
                if titulo in favoritos:
                    st.warning("Esse app já está nos favoritos.")
                else:
                    app_sel = busca_com_titulo(encontrados, titulo)
                    dados.salvar_favorito(app_sel[0])
                    st.success("App adicionado aos favoritos!")

    def mostrar_favoritos():
        """Mostra os favoritos salvos."""
        favoritos = dados.carregar_favoritos()
        lista_tamanho = dados.criar_lista_tamanho(dados.ler_apps())
        if len(favoritos) == 0:
            st.info("Nenhum app marcado como favorito.")
            return
        col1, col2, col3 = st.columns(3)
        col1.metric("Favoritos", len(favoritos))
        col2.metric("Preço total", f"$ {somar_preco_favoritos(favoritos):.2f}")

        tamanho_total, tam = identificar_tamanho(calcular_tamanho_favoritos_instalado_desinstalado(favoritos, lista_tamanho))
        col3.metric("Tamanho total instalado", f"{tamanho_total:.2f}{tam}")

        st.dataframe(montar_tabela_favoritos(favoritos, lista_tamanho), hide_index=True, width="stretch")

        todas = set(pegar_categorias(apps))
        favoritadas = categorias_dos_favoritos(favoritos)
        faltam = todas - favoritadas
        st.caption(f"Seus favoritos cobrem {len(favoritadas)} das {len(todas)} categorias.")
        with st.expander(f" {len(faltam)} categorias ainda sem favoritos"):
            st.write(sorted(faltam))

        todas_gen = set(pegar_generos(apps))
        favoritadas_gen = generos_dos_favoritos(favoritos)
        faltam_gen = todas_gen - favoritadas_gen
        st.caption(f"Seus favoritos cobrem {len(favoritadas_gen)} dos {len(todas_gen)} gêneros.")
        with st.expander(f" {len(faltam_gen)} generos ainda sem favoritos"):
            st.write(sorted(faltam_gen))
        
        titulo = st.selectbox("Escolha um favorito", list(favoritos.keys()))
        favorito = favoritos[titulo]

        status = st.selectbox("Status", STATUS, index=STATUS.index(favorito["status"]))
        comentario = st.text_input("Comentário", favorito["comentario"])
        if st.button("Salvar alterações"):
            favorito.update({"status": status, "comentario": comentario})
            dados.gravar_favoritos(favoritos)
            st.rerun()
        if st.button("Remover"):
            del favoritos[titulo]
            dados.gravar_favoritos(favoritos)
            st.rerun()
    
    with aba_catalogo:
        mostrar_catalogo(apps)
    with aba_favoritos:
        mostrar_favoritos()


if __name__ == "__main__":
    main()