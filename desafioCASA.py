import sqlite3
import pandas as pd

conexao = sqlite3.connect('vendas_online.db')

# Desafio 1: Clientes com pedido acima de R$1000,00

q1 = '''
    SELECT c.nome, p.data_pedido, p.valor_total
    FROM clientes c
    JOIN pedidos p ON c.id_cliente = p.id_cliente
    WHERE p.valor_total > 1000
    ORDER BY p.valor_total DESC;
'''

df_d1 = pd.read_sql_query(q1, conexao)

print("\nResultado de pedidos acima de 1000,00")
print(df_d1)



# Desafio 2: Top Cliente por total gasto

q2 = '''
    SELECT c.nome, COUNT(p.id_pedido) AS qtd, SUM(p.valor_total) AS total
    FROM clientes c
    JOIN pedidos p ON c.id_cliente = p.id_cliente
    GROUP BY c.nome
    ORDER BY total DESC LIMIT 5

'''

df_d2 = pd.read_sql_query(q2, conexao)
print("\nResultado do Top Cliente por total gasto")
print(df_d2)


# Desafio 3: Faturamento por Categoria


q3 = '''
    SELECT pr.categoria, COUNT(p.id_pedido) AS vendas, SUM(p.valor_total) AS total
    FROM pedidos p
    JOIN produtos pr ON p.id_produto = pr.id_produto
    GROUP BY pr.categoria
    ORDER BY total DESC LIMIT 5
'''

df_d3 = pd.read_sql_query(q3, conexao)
print("\nResultado do Faturamento por Categoria")
print(df_d3)
