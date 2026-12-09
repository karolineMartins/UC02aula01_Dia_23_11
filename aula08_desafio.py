import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import matplotlib
import sqlite3

# 6. Atividade Prática Leve (Em Sala)​
conexao = sqlite3.connect('vendas_online.db')
df_pedido = pd.read_sql_query('SELECT * FROM pedidos', conexao)
conexao.close()

# 2. Converte a coloca 'preco' (Series) para Array Numpy

valor_total_array = df_pedido['valor_total'].to_numpy()
print(type(valor_total_array), '-> Total:', len(valor_total_array))

# Calculando a distancia nos preços da loja
media = np.mean(valor_total_array)
mediana = np.median(valor_total_array)
distancia = (media - mediana) / mediana

print(f'Media: R$ {media:.2f}')
print(f'Mediana: R$ {mediana:.2f}')
print(f'Distancia: R$ {distancia * 100:.2f}%')
print('Mínimo:', df_pedido['valor_total'].min())
print('Máximo:', df_pedido['valor_total'].max())


# Como Interpretar essa Distância?​
if abs(distancia) <= 0.10:       # ate 10%
    print("A media é confiavel!")
elif abs(distancia) < 0.25:     # Entre 10% e 25%
    print('Influência moderada de valores extremos.')
else:                            # 25% ou mais
    print('Média NÃO confiável! Use a mediana como referência.')


plt.hist(valor_total_array, bins=15, edgecolor='red')
plt.title('Distribuição dos Valores dos Pedidos')
plt.xlabel('Valor dos pedidos (R$)')
plt.ylabel('Quantidade de pedidos')
plt.show()