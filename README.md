# Google Play Dashboard
**Membros:** Bruno Dal Prá (Estudor), Bruno Shinjy Kemura (Bruno467890)
**Dataset:** Apps da Google Play (https://www.kaggle.com/datasets/lava18/google-play-store-apps)
**App publicado:** https://dashboard-play-biblioteca.streamlit.app/

## Funcionalidades
- [x] Leitura do CSV
- [x] Conversão das colunas
- [x] Total de apps
- [x] Preço Médio
- [x] Quantidade de apps com nota maior ou igual 4.5
- [x] App com maior quantidade de instalações
- [x] Faixa de preços
- [x] App de menor tamanho
- [x] Filtro de categorias
- [x] Buscar apps por nome
- [x] Filtro de recentemente atualizados
- [x] Apps favoritos
- [x] Comentários do usuário nos Apps
      
## Funcionalidade extra
*O que ela faz, como usar e como foi feita.*

**O que ela faz**
Uma funcionalidade que usa a data de atualização do app para mostrar os apps que foram atualizados
em um periodo de tempo, assim o usuário sabe se o jogo está abandonado ou atualizado

**Como usar**
Apenas clique no checkbox escrito "Filtro recente atualizados", ao lado do filtro de categorias.

**Como foi feita**
Foi utilizada o modulo datetime do Python para transformar as datas dos apps do dataset em um objeto date, que então é comparado com uma data utilizada 
pelo sistema para simular uma "Data atual" (Já que o dataset é de 2018), para saber se a data fica dentro de um período de 30 dias da "Data atual",
se sim, o filtro mostra o app, se não, não mostra.

## Trabalho M3
**Membros no M3:** 
Bruno Dal Prá, Bruno Shinjy Kemura

### O que mudou no app
Funcionalidades novas e como usar.

1.Adicionamos nova aba de "Favorito": na página inicial superior no lado do "Catálogo" quando clicamos em "Favorito" muda para outra página que contém apps favoritado pelo usuário.
2.Um selecionador de nome dos apps para favoritar: na página inicial inferior quando selecionamos o nome do app e clicar no botão "Adicionar aos favoritos", a informação do app é salvado em um arquivo e após das conversões dos variáveis, na página Favorito são mostrado a tabela que contém somente os apps favoritados.
3.Um selecionador de ordenação da tabela: na página inicial superior adicionamos selecionador que ordena pelo "Nome app", "Menor preço", "Maior preço", "Melhor nota", "Maior instalação", "Menor instalação", "Maior tamanho", "Menor tamanho", e "Data atualizado".
4.Faixa de preço: uma funcionalidade que filtra os apps pelo preço com intervalo selecionado pelo usuário.
5.Quantidade favoritos, preço total e tamanho total instalado: na página "Favorito" superior, mostramos quantidade favoritos, preço total, atravéz das funções. Sovre o tamanho total ele é atualizado quando apenas foram atualizado o status para "Instalado" selecionado pelo usuário, e quando o status é alterado para "Desinstalado" ou "Não instalado" é diminuído o tamanho total que aparece na página.
6.Mostrar lista de categorias e gêneros ainda sem favoritado na página favorito.
7.Escolher um app favorito e atualizar status e comentário clicando no botão "Salvar alteração", e remover um app da tabela e do arquivo clicando no botão "Remover".

## Como rodar
Comandos para rodar o app no computador.

temporario (dev) 
git config --global user.name "" 
git config --global user.email "" 
pip install -r trabalhoM2/requirements.txt 
python -m streamlit run trabalhoM2/app.py
