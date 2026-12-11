import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import csv

# df = pd.read_csv('treinamento_aluno.csv')

# print(df.head(10))

linhas = []

with open('treinamento_alunos.csv', 'r', encoding='latin-1') as f:
    for partes in csv.reader(f):
        if len(partes) == 6:   # Corrige Lucas Ferrão ('850', '00')​
            partes = partes[:3] + [f'{partes[3]}.{partes[4]}'] + [partes[5]]
        linhas.append(partes)

df = pd.DataFrame(linhas[1:], columns=linhas[0])

# 1. Nomes de colunas curtos e sem acento​
df.columns = ['id', 'nome', 'data_nasc', 'mensalidade', 'curso']

# 2. Remove espaços (.strip) e corrige escapes '\xc3\xa3' -> 'ã'​
def corrigir_texto(texto):
    texto = str(texto).strip()
    if '\\x' in texto:
        texto = texto.encode('latin-1').decode('unicode_escape')
        texto = texto.encode('latin-1').decode('utf-8')
        return texto

df['nome'] = df['nome'].apply(corrigir_texto)
df['curso'] = df['curso'].apply(corrigir_texto)

# inicio do tratamento dos valores
def limpa_valor(valor):
    texto = str(valor).replace('R$', '').strip()
    if ',' in texto:  # Padrão BR: tira milhar e troca vírgula
        texto = texto.replace('.', '').replace(',', '.')
    return texto

# errors='coerce' transforma qualquer texto inválido em NaN​
df['mensalidade'] = pd.to_numeric(
    df['mensalidade'].apply(limpa_valor), errors='coerce'
)
df['id'] = pd.to_numeric(df['id'], errors='coerce')

# format='mixed' lê tanto '15/05/2000' quanto '2001-10-25'!​
df['data_nasc'] = pd.to_datetime(
    df['data_nasc'], dayfirst=True, format='mixed', errors='coerce')
print('Datas inválidas/Vazias:', df['data_nasc'].isna().sum()) # 2

# Mantém a linha e sinaliza a data no formato brasileiro​
df['data_fmt'] = df['data_nasc']. dt.strftime('%d/%m/%y')
df['data_fmt'] = df['data_fmt']. fillna('DATA INVÁLIDA')

# 1. Média vs. Mediana ANTES de limpar (7 linhas):​
media_antes = np.mean(df['mensalidade'])        # R$ 143.814,43
mediana_antes = np.median(df['mensalidade'])    # R$ 1.250,50​
dist_antes = (media_antes - mediana_antes) / mediana_antes

print(f'ANTES -> Média: R$ {media_antes:,.2f} | Mediana: R$ {mediana_antes:,.2f}')
print(f'Distância: {dist_antes * 100:.2f}%')

# 2. Remove João Silva duplicado (ID 101 e 105) e o Erro de Teste​
df = df.drop_duplicates(
    subset=['nome', 'data_nasc', 'mensalidade', 'curso'])
df_limpo = df[df['mensalidade'] < 50000].copy()

# Recalculando na base limpa (5 alunos reais):​
media = np.mean(df_limpo['mensalidade'])
mediana = np.median(df_limpo['mensalidade'])
distancia = (media - mediana) / mediana

print(f'DEPOIS -> Média: R$ {media:,.2f} | Mediana: R$ {mediana:,.2f}')
print(f'Distância: {distancia * 100:.2f}%')

# 1. Salvar CSV limpo (utf-8-sig abre perfeito no Excel!)​
df_limpo[['id', 'nome', 'data_fmt', 'mensalidade', 'curso']].to_csv(
    'alunos_limpos.csv', index=False, encoding='utf-8-sig')

# 2. Novo gráfico: barras horizontais (ótimo quando há nomes!)​
df_ord = df_limpo.sort_values(by='mensalidade')

plt.barh(df_ord['nome'], df_ord['mensalidade'], color='#008080')
plt.axvline(media, color='#292255', linestyle='--', label=f'Média: R$ {media:.2f}')
plt.title('Mensalidades após Limpeza') ; plt.xlabel('Mensalidade (R$)')

plt.legend() ; plt.tight_layout() ; plt.show()
