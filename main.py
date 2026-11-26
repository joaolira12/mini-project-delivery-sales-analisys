#imports:
import pandas as pd
import numpy as np

# 2. Carregamento dos Dados
# Carregue pedidos.csv
df_pedidos = pd.read_csv("mini_projeto_analise_de_delivery_de_refeicoes/pedidos.csv")

# 3. EDA
# Explore os dados
print(f"{df_pedidos.head()}\n")
print(f"{df_pedidos.tail()}\n")
df_pedidos.info()
print()
print(f"{df_pedidos.describe()}\n")
#Temos o total de 450  pedidos sendo que em 19 deles não consta a quantidade e em 20 deles não consta o preço. 
#Além disso, a data está em formato string, o que deve ser mudada e a quantidade está em float, não em inteiro.
#colunas: id do pedido, data, id do cliente, item, quantidade e preço unitário (6 no total)

# 4. Feature Engineering
# Criando coluna receita do item
df_pedidos["Receita_Item"] = df_pedidos["Quantidade"] * df_pedidos["Preco_Unitario"]
print(f"{df_pedidos.head()}\n")

# 5. Tratamento de Dados
# Lidando com valores ausentes
# Colocando A media de quantidade nos elementos com quantidade nula
df_pedidos_sem_valores_ausentes = df_pedidos.fillna({"Quantidade" : df_pedidos["Quantidade"].mean()})
print(f"{df_pedidos_sem_valores_ausentes.head()}\n")
df_pedidos_sem_valores_ausentes.info()
print()
# Removendo as linhas com valores ausentes na coluna Preço Unitário
df_pedidos_sem_valores_ausentes = df_pedidos_sem_valores_ausentes.dropna(subset=["Preco_Unitario"])
print(f"{df_pedidos_sem_valores_ausentes.head()}\n")
df_pedidos_sem_valores_ausentes.info()
print()
# Removendo todas as linhas com valores ausentes
df_pedidos_sem_valores_ausentes = df_pedidos_sem_valores_ausentes.dropna()
print(f"{df_pedidos_sem_valores_ausentes.head()}\n")
df_pedidos_sem_valores_ausentes.info()
print()

# 6. Agregações
# Analise por item
# Agrupando por item e calculando a quantidade e receita total
df_pedidos_agrupados = df_pedidos_sem_valores_ausentes.groupby("Item").agg( Quantidade_Total=("Quantidade", "sum"), Receita_Total=("Receita_Item", "sum")).reset_index()
print(f"{df_pedidos_agrupados}\n")
df_pedidos_agrupados.info()
# Ordenando por quantidade e por receita total
df_ordenado_quantidade = df_pedidos_agrupados.sort_values("Quantidade_Total", ascending=False)
print(f"{df_ordenado_quantidade}\n") # Item mais vendido é o Hamburguer
df_ordenado_receita = df_pedidos_agrupados.sort_values("Receita_Total", ascending=False)
print(f"{df_ordenado_receita}\n") # Item com maior receita é a Pizza Calabresa

# 7. Análise Temporal
# Analise por período
# Convertendo string para datetime
df_pedidos_sem_valores_ausentes["Data"] = pd.to_datetime(df_pedidos_sem_valores_ausentes["Data"])
print(f"{df_pedidos_sem_valores_ausentes.head()}\n")
# Agrupando por mês de venda e calculando receita total por mês
df_pedidos_sem_valores_ausentes["Mes_Venda"] = df_pedidos_sem_valores_ausentes["Data"].dt.month
df_vendas_mes = df_pedidos_sem_valores_ausentes.groupby("Mes_Venda")["Receita_Item"].sum().reset_index()
print(f"{df_vendas_mes}\n")
print(f"{df_vendas_mes["Receita_Item"].mean()}\n")
# Mês 2,5,7,8,9 Foram acima da média | Mês 10 e 11 foram muito abaixo

# 8. Merge
# Integre com cardápio
df_cardapio = pd.read_csv("mini_projeto_analise_de_delivery_de_refeicoes/cardapio.csv")
print(f"{df_cardapio.head()}\n")
# Fazendo o merge
df_merge = pd.merge(df_pedidos_sem_valores_ausentes, df_cardapio, on="Item", how="inner")
print(f"{df_merge.head()}\n")
#Agrupando por Categoria e calculando receita total por categoria
df_agrupado_categoria = df_merge.groupby("Categoria").agg(Receita_Total=("Receita_Item", "sum")).reset_index()
print(f"{df_agrupado_categoria}")
#Categoria com maior receita são os salgados e com a menor são as bebidas

# 9. Filtros
# Aplique filtros específicos
# Filtrando os salgados com quantidade superior a 10
print(f"{df_merge[(df_merge["Categoria"] == "Salgados") & (df_merge["Quantidade"] > 10)]}\n")
# Outra Forma
df_query = df_merge.query("Categoria == 'Salgados' and Quantidade > 10")
print(df_query)

# 10. KPIs
# Calcule indicadores
# Receita total do negócio
receita_total = df_merge["Receita_Item"].sum()
print(f"Receite total do negócio: $ {receita_total}\n")
# Total de itens vendidos
total_itens_vendidos = df_merge["Quantidade"].sum()
print(f"Total de itens vendidos: {total_itens_vendidos}\n")
# Ticket medio
ticket_medio = receita_total/len(df_merge)
print(f"Ticket médio: $ {ticket_medio}\n")

# 11. Calcule Percentis
# Percentis 25% 50% e 75% de preço unitário
quartis_preco_unitario = df_merge["Preco_Unitario"].quantile([0.25, 0.50, 0.75])
print(f"{quartis_preco_unitario}\n")
# Percentis 25% 50% e 75% de quantidade
quartis_quantidade = df_merge["Quantidade"].quantile([0.25, 0.50, 0.75])
print(f"{quartis_quantidade}\n")

