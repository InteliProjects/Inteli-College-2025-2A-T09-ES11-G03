# Implementação de Reports com Base nos Cubos de Dados

&emsp;&emsp;Os relatórios de Implantação e Tratamento de Sementes (TS) foram implementados a partir do cubo construído sobre o repositório analítico, alimentado pela ETL. A seguir, detalha-se o cubo, medidas, dimensões, relacionamentos, filtros e cálculos utilizados.

## Cubo de Tratamento de Sementes

&emsp;&emsp;O cubo de Tratamento de Sementes possui informações sobre o tratamento utilizado nas sementes das sojas, ranking de cultivares e participação de empresas no fornecimento de sementes.

**Fonte Principal**: DimSementeLote, DimProdutoAtivo, FatoTratamentoSementes, DimProcessoTS, BridgeFatoProdutoTS, BridgeFatoInoculanteTS e FatoTratamentoSementes.

## Medidas e Dimensões por Visualização

Para o auxílio da visualização dos dados e pipeline ETL foram avaliados dois dashboards em Power BI relacionados à Implantação e Tratamento de Sementes (TS), cada um trazendo diferentes perspectivas visuais sobre os dados. O primeiro dashboard apresenta gráficos de ranking de cultivares, participação de empresas de sementes, produtividade por estado e filtros por região. Já o segundo dashboard foca na realização do tratamento de sementes, principais classes de produtos e formas de execução do tratamento.

### Dashboard 1 – Implantação e Cultivares

![alt text](</images/dashboard1.jpg>)

#### Ranking de Cultivares (barra horizontal):

- **Medida**: Contagem de inscrições ou área plantada por cultivar.

- **Dimensão**: DimSementeLote.Cultivar.

#### Empresas de Cultivares (pizza):

- **Medida**: Quantidade total de cultivares fornecidos.

- **Dimensão**: DimProdutoAtivo.Fabricante.

#### Filtro por Região (botões):

- **Dimensão**: DimLocalidade.Regional.

### Dashboard 2 – Tratamento de Sementes (TS)

![alt text](</images/dashboard2.jpg>)

#### Realização do TS (pizza):

- **Medida**: Percentual de propriedades que realizaram TS.

- **Dimensão**: DimProcessoTS.Realizou_TS.

#### Principais Classes de Produtos (barra horizontal):

- **Medida**: Frequência de uso por classe de produto.

- **Dimensão**: DimProdutoAtivo.Classe.

#### Forma de Realização do TS (barra vertical):

- **Medida**: Percentual de métodos aplicados.

- **Dimensão**: DimProcessoTS.Metodo_Aplicacao.

## Relacionamentos entre Fatos e Dimensões

#### A tabela fato central é FatoTratamentoSementes, que conecta:

- **DimSafra** → identificação da safra analisada.

- **DimTempo** → datas de inscrição, edição e realização do TS.

- **DimLocalidade** → análise por região, estado ou município.

- **DimPropriedade** / **DimProdutor** / **DimConsultor** → identificação da origem da inscrição.

- **DimSementeLote** → identificação do cultivar utilizado.

- **DimProcessoTS** → informações detalhadas sobre o processo de tratamento.

- **Tabelas Bridge** (BridgeFatoProdutoTS e BridgeFatoInoculanteTS) permitem relacionar múltiplos produtos e inoculantes aplicados por inscrição.

#### Os relacionamentos foram manipulados para garantir:

- **Cardinalidade correta** (1:N entre dimensões e fatos).

- **Integridade referencial** (uso de chaves estrangeiras como ProcessoTSID, SementeLoteID, LocalidadeID).

- **Granularidade no nível de inscrição por safra**, permitindo agregações por região, safra, cultivar ou método de aplicação.

## Filtros, Segmentações e Hierarquias

| Tipo                         | Origem / Dimensão         | Detalhamento                                      |
|------------------------------|---------------------------|--------------------------------------------------|
| **Filtros Regionais**        | `DimLocalidade.Regional` | Permite análises por região geográfica (ex.: CO, SE, S, NE, N). |
| **Filtros Temporais**        | `DimSafra`, `DimTempo`   | Possibilita análise por safra, ano, trimestre, mês e dia. |
| **Segmentações por Produto** | `DimProdutoAtivo.Classe` | Filtragem e comparação entre classes de produtos (fungicida, inseticida etc.). |
| **Hierarquia Localidade**    | `DimLocalidade`          | Regional → Estadual → Municipal.                  |
| **Hierarquia Temporal**      | `DimTempo`               | Ano → Trimestre → Mês → Dia.                      |

## Medidas DAX Personalizadas

&emsp;&emsp;Para compor os indicadores exibidos nos dashboards, foram necessárias medidas DAX que se conectam ao modelo multidimensional no ClickHouse. Exemplos:

### Percentual de Realização do TS

```
% Realização TS = 
    DIVIDE(
        COUNTROWS(FILTER(FatoTratamentoSementes, DimProcessoTS[Realizou_TS] = TRUE())),
        COUNTROWS(FatoTratamentoSementes),
        0
    )
``` 

### Participação por Empresa de Cultivar

```
% Empresa Cultivar = 
    DIVIDE(
        COUNTROWS(FatoTratamentoSementes),
        CALCULATE(COUNTROWS(FatoTratamentoSementes), ALL(DimProdutoAtivo[Fabricante])),
        0
    )
```

### Ranking de Classes de Produto

```
% Classe Produto = 
    DIVIDE(
        COUNTROWS(BridgeFatoProdutoTS),
        CALCULATE(COUNTROWS(BridgeFatoProdutoTS), ALL(DimProdutoAtivo[Classe])),
        0
    )

```

### Forma de Realização do TS

```
% Método Aplicação = 
    DIVIDE(
        COUNTROWS(FatoTratamentoSementes),
        CALCULATE(COUNTROWS(FatoTratamentoSementes), ALL(DimProcessoTS[Metodo_Aplicacao])),
        0
    )
```

&emsp;&emsp;Essas medidas, permitem criar indicadores percentuais dinâmicos, mantêm a consistência com a modelagem no Clickhouse e permitem análisem por filtros de tempo, localidade, safra e empresa sem a perda de granularidade.

# Testes de Usabilidade 

&emsp;&emsp;Os testes de usabilidade têm como objetivo avaliar a experiência dos usuários ao interagir com os dashboards desenvolvidos no Power BI. A intenção não é medir o conhecimento técnico dos participantes, mas sim observar como eles compreendem as informações apresentadas, utilizam filtros, segmentações e hierarquias, e extraem insights para a tomada de decisão.

&emsp;&emsp;Durante a execução do teste, os usuários são convidados a realizar tarefas práticas que simulam situações reais de uso, como aplicar filtros regionais e navegam pelas hierarquias de localidade. Ao final, registramos suas percepções sobre clareza, facilidade de uso e sugestões de melhoria.

&emsp;&emsp;Essa avaliação é fundamental para garantir que os dashboards atendam às necessidades do público-alvo, sejam acessíveis a diferentes perfis de usuários e ofereçam uma experiência intuitiva, eficiente e satisfatória. Os resultados dos testes orientam ajustes de design, acessibilidade e usabilidade, contribuindo para a evolução contínua da solução analítica.

## Roteiro do Teste

### Contextualização

&emsp;&emsp;Inicialmente, os participante serão contextualizados sobre o projeto com a CESB e onde o dashboard se insere. Após essa etapa, os testers terão tarefas a cumprir e atribuirão pontos de 1 a 5 para o nível de dificuldade, sendo 1 muito fácil e 5 muito difícil.


### Tarefas

- **Tarefa 1**: Localize o maior produtor de soja na região norte

- **Tarefa 2**: Localize a empresa de cultivadores com mais participação na região Sudeste

- **Tarefa 3**: Localize a terceira maior classe de produto

- **Tarefa 4**: Encontre o Ranking dos maiores cultivadores do estado de Minas Gerais

- **Tarefa 5**: Legibilidade dos títulos e recursos de acessibilidade

## Resultados

| Nome        | Idade | Tarefa 1 | Tarefa 2 | Tarefa 3 | Tarefa 4 | Tarefa 5 | Feedback adicional                               |
|-------------|-------|----------|----------|----------|----------|----------|-------------------------------------------------|
| Umabel Negrononte   | 23    | 1        | 2        | 3        | 1        | 3        | Dashboard bem organizado, mas poderia ter mais cores distintas. |
| Dennis Emanuel   | 23    | 1        | 2        | 4        | 2        | 3        | Achei fácil de usar, só precisei me acostumar com as legendas. |
| Raissa Vieira | 20    | 1        |   1      | 2        | 2        | 4        | Algumas legendas estavam pequenas, difícil de ler. |
| Pedro Reis  | 24    | 1        | 1        | 2        | 1        | 1        | O ranking foi fácil de entender, gostei do design. |
| Matheus Ramos | 26    | 1        | 3        | 2        | 4        | 3        | Achei intuitivo, mas o gráfico de pizza estava confuso. |

&emsp;&emsp;Os resultados do teste de usabilidade indicam que o dashboard apresentou boa facilidade de uso em grande parte das tarefas, especialmente nas duas primeiras, que receberam notas predominantemente entre 1 e 2, mostrando que as informações principais estão bem organizadas e acessíveis. Apesar disso, algumas atividades, como a identificação da terceira maior classe de produto e o ranking por estado, exigiram maior esforço dos participantes, refletido em avaliações mais altas. A tarefa relacionada à análise de sementes tratadas por sulco de plantio e nutrição também apresentou nível de dificuldade intermediário, sugerindo que os filtros e legendas poderiam ser mais claros. Nos comentários, foram apontadas questões relacionadas à legibilidade de legendas, ao uso das cores e à interpretação de determinados gráficos, em especial o de pizza, que causou confusão para alguns usuários. Diante disso, recomenda-se melhorar a paleta de cores para aumentar o contraste, ampliar o tamanho de legendas e rótulos, reavaliar o uso do gráfico de pizza substituindo-o por formatos mais adequados, como barras ou colunas, e tornar os filtros mais intuitivos, principalmente nas análises por região e por classe de produto. De modo geral, o dashboard é considerado intuitivo e bem estruturado, mas ajustes de design e clareza visual podem contribuir para uma experiência ainda melhor

# Checklist de QA do Dashboard

&emsp;&emsp;Checklist de QA é uma tabela de verificação sistemática que garante a confiança nos seus dados e na usabilidade do seu dashboard. Ele transforma a qualidade em um processo auditável, garantindo que os números estejam corretos (precisão de dados) e que a navegação seja clara (boa experiência do usuário).

&emsp;&emsp;Abaixo, projetamos um Checklist de QA, para validar os dashboards criados para a CESB:

## 1. Qualidade e Consistência de Dados (QA)

| Item | Pág. | Descrição da Verificação | Status |
| :--- | :--- | :--- | :--- |
| **Consistência Total** | 1 & 2 | Os totais gerais conferem com a soma de todos os itens nos gráficos? | $\square$ |
| **Realização TS** | 1 | A soma dos percentuais "SIM" e "NÃO" é exatamente 100,00%? | $\square$ | 
| **Filtro Aplicado** | 1 & 2 | Se houver filtros padrão (ex: Safra Atual), eles estão aplicados e visíveis para o usuário? | $\square$ | 
| **KPIs Dinâmicos** | 1 & 2 | Todas as medidas DAX recalculam corretamente ao aplicar o "Filtro por Região"? (Ex: O ranking de cultivares muda ao clicar em "NORTE"?) | $\square$ | 

---

## 2. Design e Experiência do Usuário (UX)

| Item | Pág. | Descrição da Verificação | Status |
| :--- | :--- | :--- | :--- |
| **Legibilidade (UX)** | 1 & 2 | O tamanho da fonte (rótulos de dados, legendas de eixos e títulos) é **visualmente claro**? | $\square$ | 
| **Título do Relatório** | 1 & 2 | O título principal está centralizado e consistente em ambas as páginas? | $\square$ | 
| **Navegação (UX)** | 1 & 2 | A troca entre as páginas (Página 1 e Página 2) funciona corretamente e mantém o contexto de filtros, se aplicável? | $\square$ | 
| **Consistência Visual** | 1 & 2 | As cores, fontes e planos de fundo são consistentes em ambas as páginas? | $\square$ | 
| **Eixos de Gráfico** | 1 | O eixo X do gráfico **Principais Classes de Produtos** está formatado corretamente como percentual (%) ou valor numérico? | $\square$ | 
| **Interatividade** | 1 & 2 | A seleção de uma fatia da pizza ou de uma barra do ranking filtra corretamente os outros visuais da mesma página? | $\square$ | 

---

## 3. Funcionalidade e Formatação

| Item | Pág. | Descrição da Verificação | Status |
| :--- | :--- | :--- | :--- |
| **Formato Numérico** | 1 & 2 | Todos os valores estão formatados corretamente? | $\square$ | 
| **Mapa** | 2 | O mapa de Produtividade (sc/ha) por estado está funcionando e colorindo as regiões corretamente com base no filtro aplicado? | $\square$ | 
| **Botões de Filtro** | 2 | Os botões de Filtro por região desaplicam o filtro anterior quando um novo é selecionado | $\square$ | 
| **Tooltip (Dicas)** | 1 & 2 | As dicas de ferramenta estão configurados para fornecer informações adicionais relevantes ao passar o mouse sobre os dados? | $\square$ | 
| **Ordenação** | 2 | Os gráficos estam ordenados corretamente (do maior para o menor) pela medida principal? | $\square$ | 
| **Camadas e Agrupamento** | 1 & 2 | Se algum visual depender de camadas (eixo duplo, agrupamento), as legendas e a leitura estão desambíguas? | $\square$ | 

---
## Próximos Passos:

&emsp;&emsp;Após a execução deste checklist, sugerimos para a CESB que garanta que todas as correções de Dados sejam registradas em um Caderno de Validação e todas as alterações de Design sejam documentadas em uma Planilha de Diferenças, antes de publicar o relatório, para maior consistência e melhor registro dos dados.
