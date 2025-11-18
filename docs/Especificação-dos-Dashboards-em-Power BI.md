# 1. Visão Geral

&emsp;Os dashboards desenvolvidos têm como propósito central transformar os dados de manejo da soja em informações estratégicas para apoiar consultores, produtores e gestores do CESB. O objetivo é permitir a análise integrada da produtividade, das práticas adotadas nas lavouras e das tendências ao longo dos anos, tornando mais fácil identificar quais fatores contribuem para os melhores resultados.

&emsp;Com essas análises, busca-se responder perguntas essenciais do projeto, como: quais práticas estão mais associadas às maiores produtividades? Como a produtividade média varia entre regiões e consultores? A adoção de tecnologias, como inoculação e manejo de fertilidade, está aumentando ou diminuindo? Os dashboards funcionam como um painel de monitoramento estratégico, permitindo decisões mais embasadas e comunicação mais clara com todos os envolvidos.

# 2. Descrição dos Dashboards Criados

&emsp;Cada dashboard foi projetado para tratar uma dimensão específica do manejo agrícola, combinando análise de qualidade de dados, avaliação de produtividade e acompanhamento da adoção de tecnologias. As visualizações foram escolhidas considerando a clareza, a facilidade de interpretação e a possibilidade de exploração interativa pelos usuários.

## Dashboard 1 — Sanitização e Qualidade dos Dados

**Objetivo**: identificar inconsistências ou dados ausentes, permitindo correção rápida.

**Medidas utilizadas:**

- **QtdRegistrosInconsistentes** = `COUNTROWS(Filtro[Inconsistentes])`

- **PercentualCorrigido** = `DIVIDE([QtdCorrigida],[QtdTotal])`

**Filtros aplicados**: safra, região, consultor técnico.

**Visuais**:

- **Tabela detalhada**: exibir registros inconsistentes por tipo de erro.
- **Cartão KPI**: mostrar percentual de inconsistências já tratadas.
- **Gráfico de barras horizontal**: distribuição de erros por categoria.

**Justificativa**: gráficos tabulares permitem auditoria minuciosa, KPIs oferecem visão executiva.

## Dashboard 2 — Produtividade por Prática de Manejo

**Objetivo**: identificar quais práticas resultam nas maiores produtividades médias.

**Medidas utilizadas:**

- **ProdMediaManejo**= `AVERAGE(FatoProdutividade[Produtividade])`

- **QtdTalhoes** = `COUNT(FatoProdutividade[TalhaoID])`

**Filtros aplicados:** safra, região, tipo de solo, consultor técnico.

**Visuais:**

- **Gráfico de colunas agrupadas:** produtividade média por prática.

- **Segmentação lateral:** permitir filtro simultâneo por safra e região.

- **Card KPI:** destaque para a melhor prática da safra atual.

**Justificativa:** gráficos comparativos permitem rápida priorização das práticas mais eficientes.


## Dashboard 3 — Ranking de Produtividade por Consultor e Região

**Objetivo:** avaliar desempenho por consultor técnico e identificar regiões mais produtivas.

**Medidas utilizadas:**

**ProdMediaConsultor** = `AVERAGE(FatoProdutividade[Produtividade])`

**ProdTotalRegiao** = `SUM(FatoProdutividade[Produtividade])`

**Filtros aplicados:** ano da safra, consultor e região.

**Visuais:**

- **Gráfico de barras ordenado:** ranking de consultores.

- **Mapa de calor:** variação de produtividade média por região.

**Justificativa:** ranking facilita comparações individuais, mapa permite análise espacial clara.

[Clique aqui para baixar uma versão inicial do dashboard em Power BI](../dashboards/Dashboard_3.pbix)

> ⚠ **Aviso:** Esta é uma **versão inicial** do arquivo `.pbix` e pode não estar totalmente alinhada com a documentação descrita neste projeto. Alterações e ajustes vão ocorrer nas próximas versões.

## Dashboard 4 — Adoção de Tecnologias no Tempo

**Objetivo:** monitorar evolução da adoção de insumos, maquinário e práticas inovadoras.

**Medidas utilizadas:**

- **PercentualAdocao** = `DIVIDE([QtdProdutoresAdotaram],[QtdTotalProdutores])`

**Filtros aplicados:** ano da safra, tipo de tecnologia, região.

**Visuais:**

- **Linha temporal:** evolução percentual da adoção.

- **Gráfico de pizza:** participação de cada tecnologia no ano atual.

**Justificativa:** linha temporal evidencia tendências, pizza mostra composição instantânea.

# 3. Tabela de Rastreabilidade RF ↔ Dashboards

&emsp;A tabela a seguir relaciona os Requisitos Funcionais (RFs) com os dashboards correspondentes, garantindo que todas as necessidades identificadas no projeto sejam atendidas de forma sistemática:

| RF   | Nome do Relatório                      | Tipo Visual Principal   | Medidas Utilizadas                              |
| ---- | -------------------------------------- | ----------------------- | ----------------------------------------------- |
| RF01 | Sanitização e Qualidade dos Dados      | Tabela + KPI            | QtdRegistrosInconsistentes, PercentualCorrigido |
| RF02 | Produtividade por Prática de Manejo    | Colunas agrupadas + KPI | ProdMediaManejo, QtdTalhoes                     |
| RF03 | Ranking de Produtividade por Consultor | Barras ordenadas + Mapa | ProdMediaConsultor, ProdTotalRegiao             |
| RF04 | Adoção de Tecnologias no Tempo         | Linha temporal + Pizza  | PercentualAdocao                                |

# 4. Medidas DAX Criadas

&emsp;DAX (Data Analysis Expressions) é a linguagem utilizada no Power BI para criar medidas, colunas calculadas e tabelas personalizadas, permitindo análises avançadas além do que seria possível apenas com tabelas estáticas. 

&emsp;As medidas foram desenvolvidas para fornecer métricas confiáveis e consistentes em todos os dashboards. Elas refletem cálculos críticos de produtividade, adoção de práticas e qualidade de dados, facilitando interpretação e decisão rápida.

## 1. Produtividade Média por Região

```DAX
ProdMediaRegiao = AVERAGE(FatoProdutividade[Produtividade])
```

**Objetivo**: comparar desempenho médio entre regiões.

**Uso**: dashboards 2 e 3.

## 2. Qtd de Registros Inconsistentes

```DAX
QtdRegistrosInconsistentes = COUNTROWS(Filtro[Inconsistentes])
```

**Objetivo**: medir volume de erros nos dados.

**Uso**: dashboard 1.

## 3. Percentual de Correção dos Dados

```DAX
PercentualCorrigido = DIVIDE([QtdCorrigida],[QtdTotal])
```

**Objetivo**: acompanhar progresso de limpeza dos dados.

**Uso**: dashboard 1.

## 4. Percentual de Adoção de Tecnologia

```DAX
PercentualAdocao = DIVIDE([QtdProdutoresAdotaram],[QtdTotalProdutores])
```

**Objetivo**: medir adoção de práticas inovadoras.

**Uso**: dashboard 4.

## 5. Produtividade Média por Consultor

```DAX
ProdMediaConsultor = AVERAGE(FatoProdutividade[Produtividade])
```

**Objetivo**: comparar desempenho médio entre consultores.

**Uso**: dashboard 3.

# 5. Filtros e Segmentações

&emsp;Os filtros foram definidos para oferecer flexibilidade e detalhamento nas análises. Eles permitem ao usuário explorar diferentes dimensões e identificar padrões específicos, tornando os dashboards ferramentas de decisão prática.

&emsp;Além do filtro temporal por Ano da Safra, todos os dashboards possibilitam segmentação por Região, Tipo de Solo, Consultor Técnico e Produto ou Tecnologia Aplicada. Esses filtros afetam diretamente as visualizações, atualizando gráficos, rankings e indicadores em tempo real, permitindo que o usuário investigue causas de variações de produtividade, tendências de adoção de práticas ou discrepâncias de dados.

&emsp;Essa abordagem garante que as análises não sejam apenas descritivas, mas também exploratórias, possibilitando ao CESB identificar rapidamente insights acionáveis e apoiar decisões estratégicas com dados confiáveis.

# 6. Considerações Técnicas

&emsp; As diretrizes técnicas estabelecem parâmetros essenciais para a construção dos dashboards, garantindo qualidade, conformidade e alinhamento com as melhores práticas. A modelagem deve ser fundamentada exclusivamente nas tabelas de fato e dimensões previamente projetadas, assegurando consistência nos indicadores e eliminando riscos de distorções analíticas. Informações pessoais precisam ser anonimizadas ou omitidas, em estrita observância à LGPD, preservando a privacidade dos indivíduos. 

&emsp;Além disso, aspectos de desempenho, como tempo de carregamento e responsividade das páginas, serão avaliados criteriosamente para garantir uma experiência fluida ao usuário final. Por fim, visualizações redundantes ou de baixo valor informativo devem ser evitadas, priorizando representações gráficas objetivas, intuitivas e orientadas à tomada de decisão.
