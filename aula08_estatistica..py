import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import matplotlib
import sqlite3

# 1. Conecta no banco que ja criamos na aula07 
conexao = sqlite3.connect('vendas_online.db')
df_produtos = pd.read_sql_query('SELECT * FROM produtos', conexao)

# 2. Converte a coloca 'preco' (Series) para Array Numpy

precos_array = df_produtos['preco'].to_numpy()
print(type(precos_array), '-> Total:', len(precos_array))

# Calculando a distancia nos preços da loja
media = np.mean(precos_array)
mediana = np.median(precos_array)
distancia = (media - mediana) / mediana

print(f'Media: R$ {media:.2f}')
print(f'Mediana: R$ {mediana:.2f}')
print(f'Distancia: R$ {distancia * 100:.2f}%')


# Como Interpretar essa Distância?​
if abs(distancia) <= 0.10:       # ate 10%
    print("A media é confiavel!")
elif abs(distancia) < 0.25:     # Entre 10% e 25%
    print('Influência moderada de valores extremos.')
else:                            # 25% ou mais
    print('Média NÃO confiável! Use a mediana como referência.')
    
# Plotagem do grafico: Hstograma
plt.hist(precos_array, bins=15, color='#008080', edgecolor='blue')
# teste mudar o valor de ins para 10 ou 30 para ver a diferenca
plt.title('Distribuição dos Preços dos Produtos')
plt.xlabel('Preço (R$)')
plt.ylabel('Quantidade de produtos')
plt.show()

# Dica: bins=20 divide os preços em 20 faixas. Teste mudar para 10 ou 30 e veja a diferença!​
