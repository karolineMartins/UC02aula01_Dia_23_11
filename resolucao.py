import pandas as pd

# DAtaFremes: Lendo planilhas do exel

df = pd.read_excel('base_invest.xlsx')
# Lé a planilha exel da pasta

#print(df.head())                       # Exibe as 5 primeiras linhas

# Abrir abas de planilhas do execel diferentes
df_transacoes = pd.read_excel('base_invest.xlsx', sheet_name='Transacoes')

df_ativos = pd.read_excel('base_invest.xlsx', sheet_name='Ativo')

#print(df_transacoes.head())
#print(df_ativos.head())


# Perguntas da analise:
# 1. Quais sao as maximas e minimas de operacao e vendas das transacoes?
# 2. Qual CNPJ tem o ativo de maior valor?
# 3. Qual o valor total em transacoes de cada participantes?

# Pergunta 1 (Maximo e Minimo)

# 1 filtrar o DataFrame pela coluna 'operacao'
df_compra = df_transacoes[df_transacoes['operacao'] == 'compra']
df_venda = df_transacoes[df_transacoes['operacao'] == 'venda']


# 2 ENcontrar o preço maximo e minimo em cada operacao:
max_compra_preco = df_compra['preco'].max()
min_compra_preco = df_compra['preco'].min()
max_venda_preco = df_compra['preco'].max()
min_venda_preco = df_compra['preco'].min()

#print("----- RESPONTA PERGUNTA 1-------")

#print(max_compra_preco)
#print(min_compra_preco)
#print(max_venda_preco)
#print(min_venda_preco)

# 3. pergunta 2: Total por ativo

# Calcule o valor total de cada transacao (Quantidade * preco)
df_transacoes['valor_total'] = df_transacoes['quantidade'] * df_transacoes['preco']

# Agrupar por 'id_ativo' e somar o 'valor_total' utilizando o (.grouby())
valor_por_ativo = df_transacoes.groupby('id_ativo')['valor_total'].sum()

# Encontrar o 'id_ativo' com maior valor total utilizadado (.idxmax())
id_ativo_maior_valor = valor_por_ativo.idxmax()

#print("----------RESPOSTA PERGUNTA 2.1-------------")
#print(id_ativo_maior_valor)


# 3.2 Pergunta2 (agora buscando pelo cnpj)
# Filtar df_ativo pelo id campeao
cnpj_maior_valor = df_ativos[df_ativos['id_ativo'] == id_ativo_maior_valor]['cnpj'].iloc[0]

#print("----------RESPOSTA PERGUNTA 2.2 CNPJ-------------")
#print(cnpj_maior_valor)


# Use .grouby () em 'id_participante' e depois .sum() na coluna 'valor_total'
valor_por_participante = df_transacoes.groupby('id_participante')['valor_total'].sum()

#print("----------RESPOSTA PERGUNTA 3-------------")
#print(valor_por_participante)
