# Análise Financeira: Python e Business Intelligence

## Sobre o projeto

Este projeto tem como objetivo realizar uma análise exploratória de dados financeiros, utilizando Python e Power BI para investigar o comportamento das receitas e despesas de uma empresa, denominada aqui de *Empresa Confidencial*, ao longo de quatro meses, de junho a setembro de 2026.

A análise busca identificar padrões financeiros, compreender a distribuição dos valores, acompanhar a evolução mensal das movimentações e identificar possíveis anomalias nos registros.

Os dados utilizados foram anonimizados para preservar a confidencialidade das informações.

## Metodologia e decisões analíticas

A análise foi conduzida separando receitas e despesas, permitindo investigar individualmente o comportamento e a distribuição de cada tipo de movimentação.

Para a análise estatística, foram utilizados indicadores como média, desvio padrão, quartis e intervalo interquartil (IQR).

O método IQR foi aplicado para identificar registros com valores potencialmente atípicos. Esses registros foram tratados como possíveis outliers, não necessariamente como erros, pois podem representar movimentações financeiras legítimas.

As comparações mensais foram utilizadas para observar variações entre os períodos analisados, considerando que a base contempla apenas quatro meses de movimentações.

Na análise financeira, também foi realizada uma distinção entre despesas operacionais e outras saídas financeiras, como a distribuição de lucros, evitando interpretar todas as movimentações de saída como despesas operacionais.

## Objetivos

- Analisar a distribuição das receitas e despesas.
- Identificar os principais planos de contas e fornecedores envolvidos nas movimentações financeiras.
- Comparar o comportamento financeiro entre os meses.
- Investigar a dispersão dos valores e possíveis outliers.
- Analisar taxas, tarifas e impostos.
- Avaliar a receita após as deduções consideradas no estudo.
- Desenvolver visualizações que facilitem a interpretação dos resultados.

## Tecnologias e ferramentas

- **Python:** linguagem utilizada para tratamento, análise e visualização dos dados.
- **Pandas:** manipulação, limpeza, agrupamento e análise dos dados.
- **Matplotlib:** construção de visualizações.
- **Seaborn:** visualização e análise de distribuições.
- **Power BI:** desenvolvimento de dashboards e análise visual interativa.

## Etapas do projeto

### 1. Importação e tratamento dos dados
- Importação de arquivos Excel.
- Padronização dos nomes das colunas.
- Consolidação das bases mensais.
- Conversão e tratamento de datas e valores monetários.
- Separação dos registros entre receitas e despesas.

### 2. Análise exploratória
- Agrupamentos por mês, fornecedor e plano de contas.
- Cálculo de médias e desvios padrão.
- Análise de quartis e intervalo interquartil (IQR).
- Construção de histogramas, boxplots e mapas de calor.*(As chamadas savefig() podem ser habilitadas conforme a necessidade de reprodução dos gráficos.)*
- Identificação de possíveis outliers.

### 3. Análise financeira
- Comparação mensal de receitas e despesas.
- Análise de taxas, tarifas e impostos.
- Cálculo da receita após as deduções consideradas.
- Avaliação da participação das saídas financeiras em relação às receitas.

### 4. Business Intelligence
Desenvolvimento de um dashboard no Power BI para complementar a análise realizada em Python, permitindo explorar os indicadores financeiros por meio de visualizações interativas.

## Principais resultados e insights

A análise identificou diferenças relevantes no comportamento financeiro entre os meses. Setembro apresentou o maior volume de saídas financeiras, com aproximadamente R$ 165,5 mil, enquanto agosto registrou a maior receita bruta, com aproximadamente R$ 186 mil.

Também foram identificadas concentrações de movimentações em determinados planos de contas e fornecedores, além de registros com valores acima dos limites estatísticos definidos pelo método do intervalo interquartil (IQR), indicando possíveis outliers que merecem investigação.

Os resultados detalhados, acompanhados das interpretações, estão disponíveis em `conclusoes_e_insights.md`.

## Estrutura do projeto

```text
analise-dados-financeiros/
│
├── dados_historico/
│   ├── agosto.xlsx
│   ├── julho.xlsx
│   ├── junho.xlsx
│   └── setembro.xlsx
│
├── graficos_complemento/
│   ├── despesas_gerais_por_mes.png
│   ├── despesas_gerais_por_plano.png
│   ├── distribuicao_quartis_geral.png
│   ├── distribuicao_quartis_mensal.png
│   ├── distribuicao_receita_quartis_geral.png
│   ├── distribuicao_receita_quartis_mensal.png
│   ├── histograma_despesas.png
│   ├── histograma_receitas.png
│   ├── impostos_mensal.png
│   ├── matriz_despesas.png
│   ├── matriz_receitas.png
│   ├── media_da_receita_mensal.png
│   ├── media_paga_mensal.png
│   ├── media_paga_por_plano_mensal.png
│   ├── receita_liquida_mensal.png
│   ├── receita_bruta_despesas_receita_liquida.png
│   ├── receitas_gerais_por_mes.png
│   ├── receitas_gerais_por_plano.png
│   └── tarifa_recebimentos_por_mes.png
│
├── power_bi/
│   ├── analise_financeira_complemento.pbix
│   └── analise_financeira_complemento.pdf
│
├── power_bi_imagens/
│   ├── capa.jpg
│   ├── despesas_relatorios.jpg
│   ├── despesas.jpg
│   ├── receitas_relatorios.jpg
│   ├── receitas.jpg
│   └── resultado.jpg
│
├── python/
│   └── analise_financeira_completa.py
│
├── conclusoes_e_insights.md
├── LICENSE
├── README.md
└── requirements.txt
```

### Power BI

Para visualizar e interagir com o dashboard, abra o arquivo `.pbix` utilizando o **Power BI Desktop**.

#### Visão geral

![Visão geral do dashboard](power_bi_imagens/capa.jpg)

#### Análise de despesas

![Análise de despesas](power_bi_imagens/despesas.jpg)

#### Análise de receitas

![Análise de receitas](power_bi_imagens/receitas.jpg)


## Evolução do projeto

O projeto foi iniciado com uma análise exploratória de um único mês, com o objetivo de compreender a estrutura dos dados e identificar os primeiros padrões financeiros.

Posteriormente, a base foi expandida para quatro meses de movimentações, permitindo uma análise mais abrangente, com comparações mensais, investigação da distribuição dos valores, análise estatística e identificação de possíveis outliers.

Essa evolução possibilitou ampliar o escopo da análise e obter uma visão mais consistente do comportamento financeiro da empresa.


## Licença

Este projeto está disponível sob a licença **MIT**.
