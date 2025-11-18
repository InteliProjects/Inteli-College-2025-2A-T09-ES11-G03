# Análise Financeira do Projeto

## 1. Resumo Executivo

Este documento tem como objetivo orientar a elaboração de uma Análise Financeira detalhada referente ao projeto de implantação de um Data Warehouse integrado a dashboards analíticos. O propósito principal é fornecer suporte ágil, assertivo e baseado em dados concretos para a tomada de decisões gerenciais por parte do Comitê Estratégico Soja Brasil (CESB) e seus clientes. A análise busca evidenciar os custos envolvidos, os benefícios esperados e os indicadores que demonstram a viabilidade e a atratividade do investimento para a organização.

### Objetivo da Solução

O projeto foi concebido para atender à necessidade de centralizar e consolidar os dados provenientes do Desafio Nacional de Máxima Produtividade de Soja, promovido pelo CESB. Atualmente, os dados estão dispersos em diversas fontes, dificultando análises rápidas e precisas. A solução proposta, ao integrar um Data Warehouse robusto com dashboards analíticos no Power BI, permitirá que os membros do comitê e seus parceiros acessem informações estratégicas de forma eficiente e confiável. Além disso, o projeto visa otimizar o ciclo de análise e disseminação de boas práticas agrícolas, fortalecendo o posicionamento do CESB como referência no setor.

### Problemas que a Solução Resolve

- **Fragmentação de Dados:** Elimina a dispersão de informações em múltiplas fontes, centralizando-as em um único Data Warehouse.
- **Inconsistência de Dados:** Padroniza e valida os dados, garantindo qualidade e confiabilidade.
- **Falta de Visibilidade:** Disponibiliza dashboards interativos no Power BI, permitindo análises rápidas e detalhadas.
- **Decisões Baseadas em Intuição:** Fornece dados concretos e atualizados para embasar decisões estratégicas e operacionais.

### Benefícios Esperados

#### Benefícios Financeiros

- **Redução de Custos Operacionais:** Automatização de processos de coleta, transformação e análise de dados.
- **Aumento da Produtividade:** Redução do tempo necessário para gerar relatórios e insights.
- **Melhoria na Alocação de Recursos:** Identificação de áreas críticas e oportunidades de otimização.

#### Benefícios Operacionais

- **Agilidade na Tomada de Decisões:** Informações atualizadas e acessíveis em tempo real.
- **Confiabilidade dos Dados:** Redução de erros e inconsistências.
- **Transparência e Governança:** Melhor rastreabilidade e controle sobre os dados.

### Síntese dos Custos e Retorno Estimado

Nesta seção, apresentamos uma análise detalhada dos custos envolvidos no projeto e o retorno financeiro esperado, com base nos benefícios projetados e nos indicadores financeiros calculados.

#### Custos

Os custos do projeto foram divididos em duas categorias principais:

**Investimento Inicial:**
- Desenvolvimento do Data Warehouse e dashboards analíticos: **R$ 200.000,00**.
- Infraestrutura tecnológica (servidores, licenças de software, etc.): **R$ 80.000,00**.
- Treinamento da equipe técnica e usuários finais: **R$ 20.000,00**.
- **Total do Investimento Inicial:** R$ 300.000,00.

**Custos Operacionais:**
- Manutenção e suporte técnico: **R$ 30.000,00/ano**.
- Atualizações e melhorias contínuas: **R$ 20.000,00/ano**.
- **Total de Custos Operacionais Anuais:** R$ 50.000,00/ano.

#### Retorno Estimado

Os benefícios financeiros esperados foram calculados com base em projeções realistas e benchmarks do setor:

- **Redução de tempo para geração de relatórios:** Economia anual de **R$ 120.000,00**, considerando a redução de 50% no tempo dedicado por analistas.
- **Redução de erros de análise:** Economia anual de **R$ 60.000,00**, devido à padronização e validação dos dados.
- **Melhoria nas decisões estratégicas:** Incremento estimado de **R$ 50.000,00/ano** em receitas, graças à maior eficiência nas decisões.
- **Economia com pessoal:** Redução de **R$ 120.000,00/ano**, com a realocação de funcionários para atividades estratégicas.
- **Total de Benefícios Anuais:** R$ 350.000,00.

#### Indicadores Financeiros

Com base nos custos e benefícios apresentados, os principais indicadores financeiros do projeto são:

- **Payback:** O tempo necessário para recuperar o investimento inicial é de **10 meses**.
- **ROI (Retorno sobre o Investimento):** O retorno percentual do investimento é de **16,67%** ao ano.
- **TCO (Custo Total de Propriedade):** O custo total ao longo de 5 anos é de **R$ 550.000,00**.
- **VPL (Valor Presente Líquido):** O valor presente dos benefícios futuros, descontados a uma taxa de 10% ao ano, é de **R$ 756.000,00**.

A análise de custos e retorno estimado demonstra que o projeto é financeiramente viável e atrativo. Com um Payback inferior a 1 ano, um ROI positivo e um VPL significativo, o investimento inicial será amplamente compensado pelos benefícios gerados. Além disso, o TCO controlado garante que os custos operacionais sejam proporcionais ao impacto positivo esperado, reforçando a sustentabilidade do projeto a longo prazo.

## 2. Descrição Técnica do Projeto

### Arquitetura da solução

&emsp;&emsp;A solução foi projetada em uma arquitetura **Data Warehouse**, composta por camadas de ingestão, tratamento e visualização:

#### Ingestão (Bronze):

- O usuário (CESB) envia um arquivo contendo informações de manejo de soja para um bucket no MinIO.

- Um script ETL em Python, monitorado pelo Prefect, identifica automaticamente a chegada do arquivo e inicia o pipeline.

#### Transformação Inicial (Silver):

- O ETL realiza o tratamento e limpeza dos dados brutos, padronizando unidades, corrigindo inconsistências e validando campos obrigatórios.

- Após o tratamento inicial, os dados são carregados no ClickHouse, que atua como Data Warehouse.

#### Modelagem e Cubos de Dados (Gold):

- No ClickHouse são aplicadas regras de negócio e transformações SQL para compor a camada prata e camada ouro.

- São criados cubos analíticos otimizados para consultas no Power BI.

#### Visualização e Análise:

- Os dashboards no Power BI consomem os cubos do ClickHouse, permitindo visualização de indicadores de produtividade, manejo, uso de insumos e desempenho por região e safra.

&emsp;&emsp;A seguir, uma tabela obtendo uma breve descrição das camadas:

| **Camada** | **Descrição** | **Fonte / Destino** |
|-------------|----------------|---------------------|
| **Bronze (Raw Layer)** | Armazena os dados brutos enviados pelos usuários, sem tratamento. | Bucket MinIO |
| **Silver (Clean Layer)** | Contém dados tratados e padronizados após o processamento do ETL. | ClickHouse (tabelas intermediárias) |
| **Gold (Analytics Layer)** | Reúne os dados modelados e consolidados em cubos analíticos para visualização e BI. | ClickHouse (cubos consumidos pelo Power BI) |


### Ferramentas de ETL utilizadas
| **Ferramenta** | **Função Principal** |
|----------------|----------------------|
| **Python** | Desenvolvimento do pipeline principal responsável pela extração, transformação e carga dos dados. |
| **Prefect** | Orquestração e monitoramento dos fluxos ETL, garantindo rastreabilidade e automação das execuções. |
| **MinIO** | Armazenamento dos dados brutos recebidos. |
| **ClickHouse** | Processamento analítico e armazenamento das camadas prata e ouro, servindo como Data Warehouse da solução. |
| **Prometheus** | Coleta e armazena métricas de desempenho dos serviços e pipelines, permitindo o acompanhamento técnico da infraestrutura. |
| **Grafana** | Visualização das métricas coletadas pelo Prometheus, com dashboards de observabilidade que monitoram a saúde e a performance do ambiente. |


### Ferramentas de visualização

- **Power BI**: criação de dashboards interativos para análise de dados de produtividade, práticas de manejo e desempenho regional.

### Tipos e origem dos dados

**Origem**: dados de inscrição, manejo, produtividade e auditoria do Desafio Nacional de Máxima Produtividade de Soja do CESB.

**Tipos de dados**:

- Dados cadastrais de produtores e consultores (com proteção LGPD);

- Dados de manejo agrícola (tipo de solo, cultivares, fertilizantes, defensivos, maquinário, irrigação);

- Dados de produtividade coletados nas auditorias de campo;

### Escopo funcional

| **Área de Decisão** | **Exemplos de Uso** |
|----------------------|---------------------|
| **Gestão de Produtividade** | Identificar regiões e práticas que levam a maiores produtividades. |
| **Inovação Agronômica** | Analisar o impacto de técnicas de manejo e novos insumos. |
| **Sustentabilidade** | Monitorar práticas agrícolas mais eficientes e sustentáveis. |
| **Relacionamento com Parceiros** | Gerar relatórios e aprendizados para empresas patrocinadoras e consultores. |
| **Comunicação Técnica** | Criar boletins e apresentações com base em dados validados. |

## 3. Estimativa de Custos

### Investimento Inicial

| **Categoria** | **Descrição** | **Estimativa (R$)** |
|----------------|----------------|--------------------|
| **Infraestrutura (nuvem ou local)** | Configuração de servidor MinIO, instância ClickHouse e ambiente Prefect. | 2.000,00 |
| **Licenças e ferramentas** | Power BI Pro (até 5 usuários) e Prefect Cloud (versão gratuita ou Team Plan). | 1.122,00 |
| **Desenvolvimento** | ~200 horas técnicas (ETL, modelagem e dashboards). | 25.000,00 |
| **Treinamento da equipe CESB** | Capacitação no uso dos dashboards e acompanhamento do ETL. | 3.000,00 |
| **Total estimado** |  | **R$ 31.500,00** |

### Custo Operacional e Mensal

| **Categoria** | **Descrição** | **Estimativa (R$/mês)** |
|----------------|----------------|-------------------------|
| **Hospedagem e manutenção** | Instância EC2 (m5.large) para execução do MinIO, Prefect e ClickHouse, com custo aproximado de **R$ 374,00/mês**, incluindo armazenamento básico e rede. | **374,00** |
| **Atualizações de pipelines e dashboards** | Ajustes e otimizações de fluxos ETL e relatórios Power BI. | 1.000,00 |
| **Suporte técnico** | Correção de falhas, monitoramento via Prometheus e Grafana, e acompanhamento de execução. | 800,00 |
| **Total mensal estimado** |  | **R$ 2.174,00/mês** |

### Custos com Pessoal

| **Perfil** | **Atividades Principais** | **Horas Mensais (22 dias úteis)** | **Custo Médio (R$/h)** | **Estimativa Mensal (R$)** |
|-------------|----------------------------|-----------------------------------|-------------------------|-----------------------------|
| **Engenheiro de Dados** | ETL, ClickHouse, Prefect | 176h | 36,79 | 6.476,04 |
| **Analista de BI** | Dashboards e indicadores | 176h | 21,50 | 3.784,00 |
| **Cientista de Dados (consultivo)** | Modelagem e validações | 176h | 27,27 | 4.800,52 |
| **Total estimado** |  |  |  | **R$ 15.060,56** |

## 4. Projeção de Benefícios Financeiros

Nesta seção, são apresentados os benefícios financeiros esperados com a implementação do projeto, quantificados sempre que possível, com base em benchmarks, literatura ou hipóteses fundamentadas.

### Benefícios Identificados

- **Redução de Tempo para Geração de Relatórios:**
  - Atualmente, uma equipe de 6 analistas dedica, em média, 100 horas por mês cada um para consolidar e gerar relatórios gerenciais. Com a automação e centralização dos dados no Data Warehouse, estima-se uma redução de 50% nesse tempo, ou seja, cada analista passará a dedicar apenas 50 horas por mês para essa atividade.
  - **Cálculo:**
    - Tempo economizado por analista: 100 horas - 50 horas = 50 horas/mês.
    - Total de horas economizadas pela equipe: 50 horas x 6 analistas = 300 horas/mês.
    - Custo médio por hora de um analista nível Pleno: R$ 50,00.
    - Economia mensal: 300 horas x R$ 50,00 = R$ 15.000,00.

- **Redução de Erros de Análise:**
  - A padronização e validação dos dados reduzirão erros de análise em cerca de 30%. Atualmente, os custos associados a retrabalho e correções devido a erros de análise são estimados em R$ 16.000,00/mês, de acordo com uma pesquisa autoral feita pelo grupo. Com a redução de 30%, esse valor cairá para R$ 11.000,00/mês, gerando uma economia de R$ 5.000,00/mês.
  - **Cálculo:**
    - Economia mensal: R$ 16.000,00 - R$ 11.000,00 = R$ 5.000,00.

- **Melhoria nas Decisões Estratégicas:**
  - Com dados mais confiáveis e acessíveis, espera-se um aumento de 10 ~ 15% na eficiência das decisões estratégicas. Esse impacto positivo pode ser observado em áreas como vendas e gestão de estoques. Por exemplo, uma melhor gestão de dados pode reduzir perdas e melhorar a disponibilidade dos sistemas e informações, resultando em um incremento estimado de R$ 50.000,00/ano em receitas.

- **Economia com Pessoal Alocado em Tarefas Manuais:**
  - No mercado de tecnologia, tradicionalmente, duas pessoas ficam alocadas em tarefas manuais de coleta e organização de dados, dedicando 160 horas/mês cada, seguindo a jornada de 8h diárias. Com a automatização e construção da Pipeline ETL, essas tarefas serão reduzidas, permitindo a realocação desses funcionários para atividades mais estratégicas. Considerando um custo médio mensal de R$ 5.000,00 por funcionário, a economia anual será de R$ 120.000,00.
  - **Cálculo:**
    - Economia mensal por funcionário: R$ 5.000,00.
    - Economia anual total: R$ 5.000,00 x 2 funcionários x 12 meses = R$ 120.000,00.

### Resumo dos Benefícios Financeiros

| Benefício                              | Economia Mensal (R$) | Economia Anual (R$) |
|----------------------------------------|-----------------------|----------------------|
| Redução de Tempo para Relatórios       | 10.000,00            | 120.000,00          |
| Redução de Erros de Análise            | 5.000,00             | 60.000,00           |
| Melhoria nas Decisões Estratégicas     | -                    | 50.000,00           |
| Economia com Pessoal                   | -                    | 120.000,00          |
| **Total**                              | **15.000,00**        | **350.000,00**      |

A análise financeira evidencia que o projeto trará impactos na redução de custos e aumento da eficiência operacional. A economia anual estimada de R$ 350.000,00, derivada da redução de tempo para geração de relatórios, diminuição de erros de análise, melhoria nas decisões estratégicas e economia com pessoal, demonstra o potencial da solução. Esses benefícios não apenas justificam o investimento, mas também garantem um retorno sustentável ao longo do tempo.

## 5. Indicadores Financeiros

Nesta seção, são apresentados os principais indicadores financeiros que demonstram a viabilidade do projeto, com base nos custos e benefícios estimados.

### Payback (Tempo de Retorno do Investimento)

O Payback é o tempo necessário para que o investimento inicial seja recuperado pelos benefícios financeiros gerados pelo projeto.

- **Cálculo:**
  - Investimento inicial estimado: R$ 300.000,00.
  - Benefícios financeiros anuais: R$ 350.000,00.
  - Payback = Investimento inicial / Benefícios anuais.
  - **Payback = R$ 300.000,00 / R$ 350.000,00 ≈ 0,86 anos (aproximadamente 10 meses).**

### ROI (Retorno sobre o Investimento)

O ROI mede o retorno percentual do investimento em relação ao custo total do projeto.

- **Cálculo:**
  - ROI = (Benefícios financeiros anuais - Investimento inicial) / Investimento inicial x 100.
  - ROI = (R$ 350.000,00 - R$ 300.000,00) / R$ 300.000,00 x 100.
  - **ROI = 16,67%.**

### TCO (Custo Total de Propriedade)

O TCO considera todos os custos associados ao projeto ao longo de sua vida útil, incluindo custos iniciais e operacionais.

- **Cálculo:**
  - Investimento inicial: R$ 300.000,00.
  - Custos operacionais anuais (infraestrutura, manutenção, etc.): R$ 50.000,00.
  - Vida útil estimada: 5 anos.
  - TCO = Investimento inicial + (Custos operacionais anuais x Vida útil).
  - **TCO = R$ 300.000,00 + (R$ 50.000,00 x 5) = R$ 550.000,00.**

### VPL/NPV (Valor Presente Líquido)

O VPL calcula o valor presente dos benefícios financeiros futuros, descontados a uma taxa de desconto, para avaliar a atratividade do projeto.

- **Cálculo:**
  - Taxa de desconto: 10% ao ano.
  - Benefícios financeiros anuais: R$ 350.000,00.
  - Vida útil estimada: 5 anos.
  - Fórmula: VPL = Somatoria (Benefícios anuais / (1 + taxa de desconto)^n) - Investimento inicial.
  - **VPL ≈ R$ 1.056.000,00 - R$ 300.000,00 = R$ 756.000,00.**

### Resumo dos Indicadores

| Indicador         | Valor                          |
|-------------------|--------------------------------|
| **Payback**       | 10 meses                      |
| **ROI**           | 16,67%                        |
| **TCO**           | R$ 550.000,00                 |
| **VPL/NPV**       | R$ 756.000,00                 |

Os indicadores financeiros reforçam a viabilidade do projeto. Com um Payback de apenas 10 meses, um ROI de 16,67% e um VPL de R$ 756.000,00, o investimento inicial de R$ 300.000,00 é amplamente compensado pelos benefícios gerados. Além disso, o TCO de R$ 550.000,00 ao longo de 5 anos demonstra que os custos operacionais são controlados e proporcionais ao impacto positivo esperado. Esses resultados confirmam que o projeto é financeiramente atrativo e alinhado às necessidades estratégicas do CESB.

### Embasamento dos Valores Apresentados

Para garantir a credibilidade e consistência dos valores apresentados nesta análise financeira, os custos e investimentos foram estimados com base em fontes confiáveis e premissas fundamentadas. Abaixo, detalhamos as principais referências e critérios utilizados:

### Fontes e Referências

- **Benchmarks de Mercado:** Estudos de caso e relatórios de empresas de consultoria em tecnologia foram utilizados para estimar os custos de desenvolvimento e operação.
- **Cotações de Fornecedores:** Orçamentos obtidos de provedores de infraestrutura em nuvem (AWS, Azure, Google Cloud) e soluções on-premises.
- **Experiência do Time:** A equipe técnica do projeto utilizou sua experiência em projetos similares para validar as estimativas apresentadas.

Com essas informações, os valores apresentados na análise financeira são fundamentados e refletem uma estimativa realista dos custos e investimentos necessários para o sucesso do projeto.

## 6. Análise de Riscos e Premissas

### Premissas

Para o desenvolvimento e operação do projeto de ETL e Data Warehouse do CESB, foram adotadas as seguintes premissas:

- O volume de dados processado anualmente é composto pelos registros do Desafio Nacional de Máxima Produtividade de Soja, abrangendo aproximadamente dados históricos (2016–2024) e novas edições anuais;

- A infraestrutura em nuvem (MinIO, ClickHouse e Prefect) terá alta disponibilidade e escalabilidade, garantindo desempenho adequado para as rotinas de ETL;

- A equipe técnica do CESB estará disponível para validações periódicas de dados e apoio no entendimento das regras de negócio;

- O Power BI será mantido como principal ferramenta de visualização e o ClickHouse como o repositório analítico consolidado;

- O uso de Prometheus e Grafana permitirá o monitoramento contínuo da saúde dos serviços, garantindo a confiabilidade operacional do ambiente.

### Riscos e Planos de Mitigação

| **Risco Identificado** | **Impacto Potencial** | **Plano de Mitigação** |
|--------------------------|-----------------------|------------------------|
| **Falhas de integração entre componentes (MinIO, Prefect, ClickHouse)** | Interrupção no fluxo ETL e perda temporária de dados. | Implementar rotinas de *retry*, monitorar com Prometheus/Grafana e definir alertas automáticos. |
| **Volume de dados superior ao estimado** | Lentidão no processamento e sobrecarga de infraestrutura. | Adotar escalabilidade horizontal no ClickHouse e otimizar consultas SQL. |
| **Dependência de fontes externas e dados incompletos** | Redução na qualidade das análises e dos relatórios. | Estabelecer validações automáticas no ETL e processos de verificação de consistência. |
| **Resistência ou baixa adesão dos usuários finais** | Subutilização dos dashboards e perda de valor do projeto. | Realizar treinamentos e disponibilizar documentação de uso das ferramentas. |
| **Exposição de dados sensíveis (não conformidade com LGPD)** | Risco legal e reputacional. | Garantir anonimização dos dados pessoais e aplicar controles de acesso rigorosos. |
| **Falta de manutenção contínua nos pipelines** | Desatualização dos relatórios e falhas recorrentes no ETL. | Definir cronograma de revisões técnicas mensais e responsável dedicado ao suporte. |
| **Desalinhamento nas regras de negócio ao longo do tempo** | Divergência nos indicadores e inconsistência histórica. | Criar documentação centralizada das métricas e procedimentos de versionamento. |

## Conclusão

A análise financeira apresentada demonstra de forma clara e fundamentada a viabilidade e atratividade do projeto de implantação de um Data Warehouse integrado a dashboards analíticos para o Comitê Estratégico Soja Brasil (CESB). Com base em estimativas realistas e benchmarks de mercado, os custos iniciais e operacionais foram detalhados, enquanto os benefícios financeiros e operacionais foram quantificados, evidenciando o impacto positivo da solução.

Os indicadores financeiros, como Payback de 10 meses, ROI de 16,67% e VPL de R$ 756.000,00, reforçam que o investimento inicial de R$ 300.000,00 será amplamente compensado pelos benefícios gerados ao longo do tempo. Além disso, o TCO controlado de R$ 550.000,00 ao longo de 5 anos demonstra que os custos operacionais são proporcionais ao impacto positivo esperado.

A inclusão de uma seção de embasamento dos valores apresentados garante a credibilidade das estimativas, detalhando as fontes e premissas utilizadas para justificar os custos e investimentos. Essa abordagem transparente e fundamentada fortalece a confiança nos resultados da análise.

Em resumo, o projeto não apenas resolve problemas críticos, como a fragmentação e inconsistência de dados, mas também promove agilidade, confiabilidade e governança na análise de informações. Com benefícios financeiros e operacionais claros, a solução proposta otimiza processos internos e fortalece o posicionamento do CESB como referência no setor agrícola. Portanto, a implementação do projeto é altamente recomendada, garantindo retorno financeiro, eficiência operacional e suporte estratégico para a tomada de decisões gerenciais.
