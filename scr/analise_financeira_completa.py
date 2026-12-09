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

print('\nAnálise Despesas:')

#despesas
despesas = dfrelatorio[dfrelatorio['Valor']<0].copy()
print('\nDespesas:')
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
print('\nMês que mais gerou despesas:')
print(despesas_por_mes.idxmin())
print(despesas_por_mes.min())

#mes que gastou menos
print('\nMês que menos gerou despesas:')
print(despesas_por_mes.idxmax())
print(despesas_por_mes.max())

#plano de contas que mais gastou no total
print('\nPlano de contas que mais gerou despesa no geral:')
print(despesas_geral.idxmin())
print(despesas_geral.min())

#plano de contas que menos gastou no total
print('\nPlano de contas que menos gerou despesa no geral:')
print(despesas_geral.idxmax())
print(despesas_geral.max())

#despesa por mes e plano
despesa_mes_plano = despesas.groupby(['Mes', 'Plano de contas'])['Valor'].sum()

#plano de contas que mais gastou de cada mes
maior_despesa=despesa_mes_plano.groupby('Mes').idxmin()
print('\nPlano de contas que mais gerou despesa em cada mês:')
print(maior_despesa)

#plano de contas que menos gastou de cada mes
menor_despesa=despesa_mes_plano.groupby('Mes').idxmax()
print('\nPlano de contas que menos gerou despesa em cada mês:')
print(menor_despesa)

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
print('\nFornecedor que mais gerou despesas:')
print(fornecedor_maispago.idxmin())
print(fornecedor_maispago.min())

#fornecedor que gerou menos despesa no tempo total
fornecedor_menospago = despesas.groupby('Fornecedor Anonimado')['Valor'].sum()
print('\nFornecedor que menos gerou despesas:')
print(fornecedor_menospago.idxmax())
print(fornecedor_menospago.max())

#despesa por mes e fornecedor
despesa_mes_fornecedor = despesas.groupby(['Mes', 'Fornecedor Anonimado'])['Valor'].sum()

#fornecedores que mais gerou despesa em cada mes
maior_despesa_fornecedor=despesa_mes_fornecedor.groupby('Mes').idxmin()
print('\nFornecedor que mais gerou despesa em cada mês:')
print(maior_despesa_fornecedor)

#fornecedores que menos gerou despesa em cada mes
menor_despesa_fornecedor=despesa_mes_fornecedor.groupby('Mes').idxmax()
print('\nFornecedor que menos geou despesas em cada mês:')
print(menor_despesa_fornecedor)

despesas['Valor_Absoluto'] = despesas['Valor'].abs()

#desvio padrao geral
print('\nDesvio padrão Geral:')
print(despesas['Valor_Absoluto'].std())

#desvio padrao por mes
std_despesas_mensal = despesas.groupby('Mes')['Valor_Absoluto'].std()
print('\nDesvio padrão Mensal:')
print(std_despesas_mensal)

print('\nAnálise Quartis das Despesas:')

#analise quartis das despesas geral
q1_despesas = despesas['Valor'].abs().quantile(0.25)
q2_despesas = despesas['Valor'].abs().quantile(0.50)
q3_despesas = despesas['Valor'].abs().quantile(0.75)

print('Q1 (25%):', q1_despesas)
print('Q2 (50%):', q2_despesas)
print('Q3 (75%):', q3_despesas)

iqr_despesas = q3_despesas - q1_despesas
print('\nAmplitude interquartil das despesas:', iqr_despesas)

#grafico do quartis
sns.boxplot(y=despesas['Valor'].abs())
plt.title('Distribuição dos valores das despesas')
plt.ylabel('Valor (R$)')
#plt.show()
#plt.savefig('graficos_complemento/distribuicao_quartis_geral.png', bbox_inches='tight')
plt.close()

#comparacao mensal do quartis
sns.boxplot(data=despesas, x='Mes', y='Valor_Absoluto')
plt.title('Distribuição dos valores das despesas mensais')
plt.ylabel('Valor (R$)')
#plt.show()
#plt.savefig('graficos_complemento/distribuicao_quartis_mensal.png', bbox_inches='tight')
plt.close()

#Histograma das Despesas
sns.histplot(despesas['Valor'].abs(),bins=30,kde=True,color='lightgreen',edgecolor='red')
plt.xlabel('Valores')
plt.ylabel('Quantidade')
plt.title('Distribuição dos Valores das Despesas')
#plt.show()
#plt.savefig('graficos_complemento/histograma_despesas.png', bbox_inches='tight')
plt.close()

#Limites
limite_inferior_despesas = q1_despesas - (1.5 * iqr_despesas)
limite_superior_despesas = q3_despesas + (1.5 * iqr_despesas)

print('Limite inferior:', limite_inferior_despesas)
print('Limite superior:', limite_superior_despesas)


#matriz das despesas
matriz_despesas = despesas.pivot_table(index='Plano de contas',columns='Mes',values='Valor_Absoluto',aggfunc='sum',fill_value=0)
sns.heatmap(matriz_despesas,annot=True,fmt='.0f',cmap='YlGnBu')
plt.xlabel('Mês')
plt.ylabel('Plano de contas')
plt.title('Despesas por Plano de Contas e Mês')
#plt.show()
#plt.savefig('graficos_complemento/matriz_despesas.png', bbox_inches='tight')
plt.close()

#outliers
outliers_despesas = despesas[
    (despesas['Valor_Absoluto'] < limite_inferior_despesas) |
    (despesas['Valor_Absoluto'] > limite_superior_despesas)
]

print(f'\nPossíveis outliers em despesas: {len(outliers_despesas)}')
print(outliers_despesas)



print('\nAnálise Receitas:')

#receitas
receitas = dfrelatorio[dfrelatorio['Valor']>0]
print('\nReceitas:')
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
print('\nMês que mais gerou receita:')
print(receitas_por_mes.idxmax())
print(receitas_por_mes.max())

#mes que menos teve receita
print('\nMês que menos gerou receita:')
print(receitas_por_mes.idxmin())
print(receitas_por_mes.min())

#media recebida por mes
media_receita_mensal = receitas.groupby('Mes')['Valor'].mean()
sns.barplot(x=media_receita_mensal.index, y=media_receita_mensal.abs().values)
plt.title('Media da Receita Mensal')
plt.xlabel('Mes')
plt.xticks(ha='right', fontsize=10)
#plt.show()
plt.savefig('graficos_complemento/media_da_receita_mensal.png', bbox_inches='tight')
plt.close()

#desvio padrao geral
print('\nDesvio padrão geral das receitas:')
print(receitas['Valor'].std())

#desvio padrao por mes
std_receita_mensal = receitas.groupby('Mes')['Valor'].std()
print('\nDesvio padrão geral das receitas por mês:')
print(std_receita_mensal)

print('\nAnálise Quartis das Receitas:')

#analise quartis das despesas geral
q1_receitas = receitas['Valor'].quantile(0.25)
q2_receitas = receitas['Valor'].quantile(0.50)
q3_receitas = receitas['Valor'].quantile(0.75)

print('Q1 (25%):', q1_receitas)
print('Q2 (50%):', q2_receitas)
print('Q3 (75%):', q3_receitas)

iqr_receitas = q3_receitas - q1_receitas
print('\nAmplitude interquartil das receitas:', iqr_receitas)

#Histograma das Receitas
sns.histplot(receitas['Valor'],bins=30,kde=True,color='lightgreen',edgecolor='red')
plt.xlabel('Valores')
plt.ylabel('Quantidade')
plt.title('Distribuição dos Valores das Receitas')
#plt.show()
#plt.savefig('graficos_complemento/histograma_receitas.png', bbox_inches='tight')
plt.close()

#Limites
limite_inferior_receitas = q1_receitas - (1.5 * iqr_receitas)
limite_superior_receitas = q3_receitas + (1.5 * iqr_receitas)

print('Limite inferior:', limite_inferior_receitas)
print('Limite superior:', limite_superior_receitas)

#grafico do quartis
sns.boxplot(y=receitas['Valor'].abs())
plt.title('Distribuição dos valores das receitas')
plt.ylabel('Valor (R$)')
#plt.show()
#plt.savefig('graficos_complemento/distribuicao_receita_quartis_geral.png', bbox_inches='tight')
plt.close()

#comparacao mensal do quartis
sns.boxplot(data=receitas, x='Mes', y='Valor')
plt.title('Distribuição dos valores das receitas mensais')
plt.ylabel('Valor (R$)')
#plt.show()
#plt.savefig('graficos_complemento/distribuicao_receita_quartis_mensal.png', bbox_inches='tight')
plt.close()

#matriz das receitas
matriz_receitas = receitas.pivot_table(index='Plano de contas',columns='Mes',values='Valor',aggfunc='sum',fill_value=0)
sns.heatmap(matriz_receitas,annot=True,fmt='.0f',cmap='YlGnBu')
plt.xlabel('Mês')
plt.ylabel('Plano de contas')
plt.title('Receitas por Plano de Contas e Mês')
#plt.show()
#plt.savefig('graficos_complemento/matriz_receitas.png', bbox_inches='tight')
plt.close()


#outliers
outliers_receitas = receitas[
    (receitas['Valor'] < limite_inferior_receitas) |
    (receitas['Valor'] > limite_superior_receitas)
]

print(f'\nPossíveis outliers em receitas: {len(outliers_receitas)}')
print(outliers_receitas)



#taxas de recebimentos
taxas_de_recebimentos = despesas[despesas['Plano de contas'] == 'Taxas/Tarifas']
print('\nTaxas referentes ao recebimento:')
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
print('\nMês que maior tarifa:')
print(tarifas_por_mes.idxmin())
print(tarifas_por_mes.min())

#mes que menos teve descontos no recebimento
print('\nMês co menor tarifa:')
print(tarifas_por_mes.idxmax())
print(tarifas_por_mes.max())

#media do valor pago referente tarifas de recebimento
print('\nValor médio pago das tarifas de recebimento:')
print(tarifas_por_mes.mean())

print('\nAnálise Quartis das Taxas de Recebimento:')

#analise quartis das despesas geral
q1_taxas_de_recebimentos = taxas_de_recebimentos['Valor'].quantile(0.25)
q2_taxas_de_recebimentos = taxas_de_recebimentos['Valor'].quantile(0.50)
q3_taxas_de_recebimentos = taxas_de_recebimentos['Valor'].quantile(0.75)

print('Q1 (25%):', q1_taxas_de_recebimentos)
print('Q2 (50%):', q2_taxas_de_recebimentos)
print('Q3 (75%):', q3_taxas_de_recebimentos)

iqr_taxas_de_recebimentos = q3_taxas_de_recebimentos - q1_taxas_de_recebimentos
print('\nAmplitude interquartil das taxas de recebimentos:', iqr_taxas_de_recebimentos)



print('\nAnálise Impostos:')

#impostos
impostos = despesas[despesas['Plano de contas'] == 'Impostos - Simples Nacional']
print('\nImpostos:')
print(impostos['Valor'].sum())

#Impostos de cada mes
impostos_por_mes = impostos.groupby('Mes')['Valor'].sum()
sns.barplot(x=impostos_por_mes.index, y=impostos_por_mes.abs().values)
plt.title('Impostos por mês')
plt.xlabel('Mês')
plt.xticks(ha='right', fontsize=10)
#plt.show()
#plt.savefig('graficos_complemento/impostos_mensal.png', bbox_inches='tight')
plt.close()

#valor medio pago dos impostos
valor_medio_impostos = impostos['Valor'].abs().mean()
print('\nValor médio pago em impostos:')
print(valor_medio_impostos)

print('\nAnálise Receita Líquida:')

#receita liquida
receita_liquida = receitas['Valor'].sum() + taxas_de_recebimentos['Valor'].sum() + impostos['Valor'].sum()
print('\nReceita Líquida:')
print(receita_liquida)

#grafico receita liquida mensal
receita_liquida_mensal = (receitas.groupby('Mes')['Valor'].sum()+ taxas_de_recebimentos.groupby('Mes')['Valor'].sum()+ impostos.groupby('Mes')['Valor'].sum())
sns.barplot(x=receita_liquida_mensal.index,y=receita_liquida_mensal.values)
plt.title('Receita líquida por mês')
plt.xlabel('Mês')
plt.ylabel('Valor (R$)')
#plt.show()
#plt.savefig('graficos_complemento/receita_liquida_mensal.png', bbox_inches='tight')
plt.close()




print('\nAnálise Despesas, Receita Bruta e Líquida:')

#receita bruta e despesas
dfmensal = pd.DataFrame({
    'Receitas': receitas_por_mes,
    'Despesas': despesas_por_mes,
    'Receita Liquida': receita_liquida_mensal
})

dfmensal.plot(kind='bar',figsize=(10, 6))
plt.title('Receitas, Despesas e Receita Líquida por Mês')
plt.xlabel('Mês')
plt.ylabel('Valor (R$)')
plt.xticks(rotation=0)
plt.legend(title='Indicadores')
#plt.show()
#plt.savefig('graficos_complemento/receitabruta_despesas_receitaliquida.png', bbox_inches='tight')
plt.close()


#Percentual das despesas sobre a receita bruta
percentual_receita_despesa = (despesas_por_mes.abs() / receitas_por_mes)*100
print('\nPercentual das despesas sobre a receita bruta:')
print(percentual_receita_despesa)

#Diferença
diferenca = receitas_por_mes - despesas_por_mes.abs()
print('\nDiferença das despesas sobre a receita bruta:')
print(diferenca)

#dataframe com os 2 para mlehor visualização
indicadores_mensais = pd.DataFrame({'Percentual de Despesas (%)': percentual_receita_despesa,'Diferença Receita - Despesas': diferenca})
print(indicadores_mensais)

