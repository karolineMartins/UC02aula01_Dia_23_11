import numpy as np
from resolucao import df_transacoes

dados = np.array([12, 15, 17, 20, 22, 25, 28, 30, 35, 40])

# Calcular quartil com np.percentile():
q1 = np.percentile(dados, 25)   # 1º quartil (25% dos dados) -> 17.75​
q2 = np.percentile(dados, 50)   # 2º quartil (Mediana - 50%) -> 23.5
q3 = np.percentile(dados, 75)   # 3º quartil (75% dos dados) -> 29.5​

print(f"Q1: {q1} | Mediana (Q2): {q2} | Q3 {q3}")


# 2. Calcular Q1 (0.25), Mediana/Q2 (0.50) e Q3 (0.75) para 'preco':​
q1_preco = df_transacoes['preco'].quantile(0.25)   # Resultado: 14.5625​
q2_preco = df_transacoes['preco'].quantile(0.50)   # Mediana:   32.8434​
q3_preco = df_transacoes['preco'].quantile(0.75)   # Resultado: 42.9321​

print(f"O preço do Q1 é: {q1_preco:.2f}")
print(f"O preço do Q2 é: {q2_preco:.2f}")
print(f"O preço do Q3 é: {q3_preco:.2f}")

print(df_transacoes.describe())  # Contagem, média, desvio, mín, quartis e máx!​

print(df_transacoes.query("id_participante == 101"))