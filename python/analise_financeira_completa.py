#1-limpar
#2-formatar
#3-converter
#4-analisar

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#junho
dfjunho = pd.read_excel('dados_historico/junho.xlsx', skiprows=1, skipfooter=10)
#print(dfjunho.info())

#julho
dfjulho = pd.read_excel('dados_historico/julho.xlsx', skipfooter=7)
dfjulho.rename(columns={"Fornecedores Anonimados" : "Fornecedor Anonimado"}, inplace=True)
#print(dfjulho.info())

#agosto
dfagosto = pd.read_excel('dados_historico/agosto.xlsx', skiprows=1, skipfooter=7)
dfagosto.rename(columns={"Fornecedor" : "Fornecedor Anonimado"}, inplace=True)
#print(dfagosto.info())

#setembro
dfsetembro = pd.read_excel('dados_historico/setembro.xlsx', skipfooter=7)
dfsetembro.rename(columns={"Fornecedor Anonimizado" : "Fornecedor Anonimado"}, inplace=True)
#print(dfsetembro.info())

#agrupando os excels
dfrelatorio = pd.concat([dfjunho, dfjulho, dfagosto, dfsetembro], ignore_index=True)
#print(dfrelatorio)

#print(dfrelatorio.info())
#print(dfrelatorio.isnull().sum())
#print(dfrelatorio.duplicated().sum())

#convertendo a coluna data
dfrelatorio['Data'] = pd.to_datetime(dfrelatorio['Data'], format='%d/%m/%Y')

#adicionando coluna mes
dfrelatorio['Mes'] = dfrelatorio['Data'].dt.month

#Corrigindo os valores da coluna valor
dfrelatorio['Valor'] = dfrelatorio['Valor'].str.replace('.', '', regex=False)
dfrelatorio['Valor'] = dfrelatorio['Valor'].str.replace(',', '.', regex=False)
dfrelatorio['Valor'] = dfrelatorio['Valor'].str.replace('+ ', '', regex=False)
dfrelatorio['Valor'] = dfrelatorio['Valor'].str.replace('- ', '-', regex=False)
dfrelatorio['Valor'] = pd.to_numeric(dfrelatorio['Valor'])

#print(dfrelatorio.info())
#print(dfrelatorio['Valor'].describe())
#print(dfrelatorio['Data'].min())
#print(dfrelatorio['Data'].max())

#inicio das analises

#despesas
despesas = dfrelatorio[dfrelatorio['Valor']<0]
print(despesas['Valor'].sum())

despesas_geral = despesas.groupby('Plano de contas')['Valor'].sum()
sns.barplot(x=despesas_geral.index, y=despesas_geral.abs().values)
plt.title('Despesas de Junho a Setembro')
plt.xlabel('Plano de contas')
plt.xticks(rotation=45, ha='right', fontsize=6)
#plt.show()
#plt.savefig('graficos_complemento/despesas_gerais_por_plano.png', bbox_inches='tight')
plt.close()

despesas_por_mes = despesas.groupby('Mes')['Valor'].sum()
sns.barplot(x=despesas_por_mes.index, y=despesas_por_mes.abs().values)
plt.title('Despesas de Junho a Setembro')
plt.xlabel('Mes')
plt.xticks(ha='right', fontsize=10)
#plt.show()
#plt.savefig('graficos_complemento/despesas_gerais_por_mes.png', bbox_inches='tight')
plt.close()

#mes que mais gastou
print(despesas_por_mes.idxmin())
print(despesas_por_mes.min())

#mes que gastou menos
print(despesas_por_mes.idxmax())
print(despesas_por_mes.max())

#plano de contas que mais gastou no total
print(despesas_geral.idxmin())
print(despesas_geral.min())

#plano de contas que menos gastou no total
print(despesas_geral.idxmax())
print(despesas_geral.max())

#plano de contas que mais gastou de cada mes




#media de valores pagos mensal
media_paga_mensal = despesas.groupby('Mes')['Valor'].mean()
sns.barplot(x=media_paga_mensal.index, y=media_paga_mensal.abs().values)
plt.title('Media Paga Mensal')
plt.xlabel('Mes')
plt.xticks(ha='right', fontsize=10)
#plt.show()
#plt.savefig('graficos_complemento/media_paga_mensal.png', bbox_inches='tight')
plt.close()

#media paga de cada plano de contas
media_paga_plano_mensal = despesas.groupby('Plano de contas')['Valor'].mean()
sns.barplot(x=media_paga_plano_mensal.index, y=media_paga_plano_mensal.abs().values)
plt.title('Media Paga Mensal')
plt.xlabel('Plano de contas')
plt.xticks(rotation=45, ha='right', fontsize=10)
#plt.show()
#plt.savefig('graficos_complemento/media_paga_por_plano_mensal.png', bbox_inches='tight')
plt.close()

#fornecedor que gerou mais despesa no tempo total
fornecedor_maispago = despesas.groupby('Fornecedor Anonimado')['Valor'].sum()
print(fornecedor_maispago.idxmin())
print(fornecedor_maispago.min())

#fornecedor que gerou menos despesa no tempo total
fornecedor_menospago = despesas.groupby('Fornecedor Anonimado')['Valor'].sum()
print(fornecedor_menospago.idxmax())
print(fornecedor_menospago.max())

#fornecedores que mais gerou despesa em cada mes




#fornecedores que menos gerou despesa em cada mes






#receitas
receitas = dfrelatorio[dfrelatorio['Valor']>0]
print(receitas['Valor'].sum())

receitas_gerais = receitas.groupby('Plano de contas')['Valor'].sum()
sns.barplot(x=receitas_gerais.index, y=receitas_gerais.values)
plt.title('Receitas de Junho a Setembro')
plt.xlabel('Plano de contas')
plt.xticks(rotation=45, ha='right', fontsize=6)
#plt.show()
#plt.savefig('graficos_complemento/receitas_gerais_por_plano.png', bbox_inches='tight')
plt.close()

receitas_por_mes = receitas.groupby('Mes')['Valor'].sum()
sns.barplot(x=receitas_por_mes.index, y=receitas_por_mes.values)
plt.title('Receitas de Junho a Setembro')
plt.xlabel('Mes')
plt.xticks(ha='right', fontsize=10)
#plt.show()
#plt.savefig('graficos_complemento/receitas_gerais_por_mes.png', bbox_inches='tight')
plt.close()

#mes que mais teve receita
print(receitas_por_mes.idxmax())
print(receitas_por_mes.max())

#mes que menos teve receita
print(receitas_por_mes.idxmin())
print(receitas_por_mes.min())



#taxas de recebimentos
taxas_de_recebimentos = despesas[despesas['Plano de contas'] == 'Taxas/Tarifas']
print(taxas_de_recebimentos['Valor'].sum())

tarifas_por_mes = taxas_de_recebimentos.groupby('Mes')['Valor'].sum()
sns.barplot(x=tarifas_por_mes.index, y=tarifas_por_mes.abs().values)
plt.title('Tarifas de recebimentos por mês')
plt.xlabel('Mês')
plt.xticks(ha='right', fontsize=10)
#plt.show()
#plt.savefig('graficos_complemento/tarifa_recebimentos_por_mes.png', bbox_inches='tight')
plt.close()

#mes que mais teve descontos no recebimento
print(tarifas_por_mes.idxmin())
print(tarifas_por_mes.min())

#mes que menos teve descontos no recebimento
print(tarifas_por_mes.idxmax())
print(tarifas_por_mes.max())

#media do valor pago referente tarifas de recebimento
print(tarifas_por_mes.mean())



#impostos
impostos = despesas[despesas['Plano de contas'] == 'Impostos - Simples Nacional']
print(impostos['Valor'].sum())

#Impostos de cada mes
impostos_por_mes = impostos.groupby('Mes')['Valor'].sum()
sns.barplot(x=impostos_por_mes.index, y=impostos_por_mes.abs().values)
plt.title('Imponstos por mês')
plt.xlabel('Mês')
plt.xticks(ha='right', fontsize=10)
#plt.show()
#plt.savefig('graficos_complemento/impostos_mensal.png', bbox_inches='tight')
plt.close()



#receita liquida
receita_liquida = receitas['Valor'].sum() + taxas_de_recebimentos['Valor'].sum() + impostos['Valor'].sum()
print(receita_liquida)

#grafico receita liquida mensal



#receita bruta e despesas
#tem que pegar 2 formuals em 1 grafico...
