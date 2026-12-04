# importa as bliblioteca
import sqlite3
import pandas as pd

# 1. Conectar no banco de dados(ou criar automaticamente, se nao existir). ​
conexao = sqlite3.connect('vendas_online.db')

# 2. Ler o CSV com Pandas e gravar na tabela 'produtos' do banco:​
df = pd.read_csv('vendas_produtos.csv')

# Pegar o arquivo CSV lido e armazena na tabela 'produtos' no bd:
df.to_sql('produtos', conexao, if_exists='replace', index=False)


