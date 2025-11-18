# 1. Estrutura Organizacional da Governança de Dados

&emsp;&emsp;A estrutura organizacional da governança de dados define os papéis, responsabilidades e hierarquias envolvidas na gestão dos dados dentro do projeto. A seguir, estão um análise do nível de maturidade da CESB em relação a sua estrutura de governança de dados e uma proposta de papéis e organização.

![Maturidade da Estrutura Organizacional da Governança de Dados](../images/estrutura_organizacional.png)

&emsp;&emsp;Segundo na imagem acima, a CESB apresenta uma maturidade de nível 2. Existem uma iniciativa de contratos com terceiros que impõe limitações, porém boa parte dos processos internos e externos ainda é informal e carece de documentação adequada, sem papéis claros.

## Proposta de Estrutura Organizacional da Governança

&emsp;&emsp;Neste tópico, apresentamos uma proposta de estrutura organizacional para a governança de dados do CESB, com a definição de papéis e responsabilidades.

### Data Owner (Proprietário dos Dados)

&emsp;&emsp;No âmbito da governança de dados do CESB, o Data Owner é o responsável final pelo uso estratégico das informações coletadas em pesquisas, desafios de produtividade e parcerias institucionais. Cabe a ele definir as regras de negócio que orientam a utilização dos dados de produtividade da soja, práticas agrícolas e indicadores técnicos, garantindo que sua aplicação esteja em conformidade com os objetivos do Comitê, especialmente no que diz respeito ao aumento sustentável da produtividade da soja no Brasil. No CESB, esse papel é desempenhado pela Diretoria Técnica e pelo Comitê de Governança.

### Data Steward (Administrador de Dados)

&emsp;&emsp;O Data Steward tem como função assegurar a qualidade, a consistência e a documentação dos dados provenientes de pesquisas de campo, ensaios experimentais e do Desafio de Máxima Produtividade. Esse papel também é responsável por manter atualizado o catálogo de dados, abrangendo descrições detalhadas de variáveis agronômicas, como produtividade, fertilidade do solo e uso de insumos. Além disso, o Data Steward atua como elo de integração entre pesquisadores, consultores e a equipe técnica, garantindo a adequada interpretação e padronização das informações. No contexto do CESB, essa função é desempenhada pela Equipe de Pesquisa e Análise de Dados.

### Data Custodian (Guardião Técnico dos Dados)

&emsp;&emsp;O Data Custodian é responsável por garantir a infraestrutura tecnológica que suporta o armazenamento e a gestão dos dados, incluindo bancos de dados, servidores e ambientes em nuvem. Suas atribuições envolvem a implementação de controles de segurança, backup, criptografia e gestão de acessos, assegurando a integridade e a disponibilidade das informações. Além disso, atua em conjunto com o Data Owner para garantir a conformidade com normas legais, como a LGPD, preservando a privacidade e a confiabilidade dos dados de produtores e parceiros. No CESB, essa responsabilidade recai sobre a Equipe de TI e os Engenheiros de Dados.

### Áreas-Chave da Governança de Dados

| Área                            | Responsável Principal       | Papel                                                                              |
| ------------------------------- | --------------------------- | ------------------------------------------------------------------------------------------- |
| **Metadados**                   | Data Steward                | Catalogar variáveis agronômicas e indicadores de produtividade.                             |
| **Catálogo de Dados**           | Data Steward                | Criar repositório unificado com informações sobre pesquisas, áreas produtoras e resultados. |
| **Qualidade dos Dados**         | Data Steward + Data Owner   | Validar dados de campo, evitar inconsistências e padronizar indicadores de produtividade.   |
| **Segurança dos Dados**         | Data Custodian              | Implementar políticas de segurança digital, proteger dados de produtores e parceiros.       |
| **Compliance e Regulamentação** | Data Owner + Data Custodian | Garantir conformidade com LGPD e políticas de privacidade em dados de produtores.           |

## Política de Qualidade de Dados

&emsp;&emsp;No contexto da governança de dados do CESB, a política de qualidade de dados estabelece os atributos que serão monitorados, as metas mínimas de aceitabilidade e as ações corretivas a serem aplicadas em caso de desvios, garantindo que os dados utilizados em pesquisas, desafios de produtividade e análises estratégicas sejam confiáveis, consistentes e precisos.

### Atributos de Qualidade de Dados

- **Acurácia**:
    - **Descrição**: Grau em que os dados refletem corretamente a realidade observada em campo ou em experimentos.

    - **Mensuração**: Comparação dos dados coletados com fontes oficiais ou medições de referência.

    - **KPI**: Percentual de registros corretos em amostras de verificação.

     - **Meta mínima**: ≥ 95% de acurácia.

    - **Ação corretiva**: Revisão e validação dos registros incorretos; treinamento de equipe de coleta de dados.

- **Completude**:

    - **Descrição**: Extensão em que todos os dados necessários estão presentes.

    - **Mensuração**: Percentual de campos obrigatórios preenchidos em cada registro.

    - **KPI**: Taxa de registros completos por período.

    - **Meta mínima**: ≥ 98% de completude.

    - **Ação corretiva**: Solicitação de complementação de informações faltantes; revisão do processo de coleta.

- **Atualidade (Timeliness)**:

    - **Descrição**: Grau em que os dados estão atualizados e disponíveis para uso no tempo necessário.

    - **Mensuração**: Diferença entre a data de ocorrência dos eventos (ex.: produtividade colhida) e a data de registro no sistema.

    - **KPI**: Percentual de dados lançados dentro do prazo estipulado.

    - **Meta mínima**: ≥ 95% de registros atualizados dentro do prazo.

    - **Ação corretiva**: Automatização de fluxos de entrada de dados; alertas de atraso.

- **Consistência**:

    - **Descrição**: Grau em que os dados seguem regras de integridade e não apresentam conflitos entre diferentes fontes ou registros.

    - **Mensuração**: Validação de regras de negócio (ex.: produtividade não pode ser negativa; fertilidade do solo dentro de limites plausíveis).

    - **KPI**: Percentual de registros sem inconsistências detectadas.

    - **Meta mínima**: ≥ 99% de consistência.

    - **Ação corretiva**: Correção manual ou automática de registros inconsistentes; ajuste de processos de coleta.

- **Integridade**:

    - **Descrição**: Grau em que os dados mantêm relações corretas entre diferentes tabelas ou conjuntos de dados (por exemplo, relação entre parcelas, produtores e ensaios).

    - **Mensuração**: Verificação de chaves estrangeiras, dependências e relacionamentos entre registros.

    - **KPI**: Percentual de registros com relacionamentos corretos.

    - **Meta mínima**: ≥ 99% de integridade.

    - **Ação corretiva**: Revisão das tabelas e correção de registros órfãos; validação automática de relacionamentos.

- **Confiabilidade (Reliability)**

    - **Descrição**: Grau em que os dados são consistentes ao longo do tempo e podem ser utilizados para análise histórica.

    - **Mensuração**: Comparação de dados históricos e repetição de medições para identificar desvios ou alterações não justificadas.

    - **KPI**: Percentual de dados consistentes entre períodos.

    - **Meta mínima**: ≥ 98% de confiabilidade.

    - **Ação corretiva**: Auditoria de registros inconsistentes e correção junto às equipes de coleta.

- **Precisão (Precision)**

    - **Descrição**: Grau de detalhamento e exatidão dos dados numéricos ou categóricos (ex.: produtividade por hectare, concentração de nutrientes no solo).

    - **Mensuração**: Comparação com padrões ou medições de referência.

    - **KPI**: Percentual de medições dentro da faixa aceitável de erro.

    - **Meta mínima**: ≥ 95% de precisão.

    - **Ação corretiva**: Ajuste de equipamentos de medição; revisão de processos de registro.

- **Acessibilidade**

    - **Descrição**: Grau em que os dados estão disponíveis e podem ser acessados pelos usuários autorizados de forma rápida e eficiente.

    - **Mensuração**: Tempo médio de acesso aos dados e percentual de usuários conseguindo acessar o que precisam.

    - **KPI**: Percentual de acessos bem-sucedidos e tempo médio de disponibilização.

    - **Meta mínima**: ≥ 95% de acessibilidade.

    - **Ação corretiva**: Revisão da infraestrutura de TI, otimização de bases de dados e permissões de acesso.

    - **Descrição**: Grau em que os dados estão disponíveis e podem ser acessados pelos usuários autorizados de forma rápida e eficiente.

    - **Mensuração**: Tempo médio de acesso aos dados e percentual de usuários conseguindo acessar o que precisam.

    - **KPI**: Percentual de acessos bem-sucedidos e tempo médio de disponibilização.

    - **Meta mínima**: ≥ 95% de acessibilidade.

    - **Ação corretiva**: Revisão da infraestrutura de TI, otimização de bases de dados e permissões de acesso.

    - **Descrição**: Grau em que os dados estão disponíveis e podem ser acessados pelos usuários autorizados de forma rápida e eficiente.

- **Auditabilidade**

    - **Descrição**: Capacidade de rastrear a origem, modificações e histórico de cada registro de dados.

    - **Mensuração**: Presença de logs completos de inserção, atualização e exclusão de dados.

    - **KPI**: Percentual de registros rastreáveis por histórico de alterações.

    - **Meta mínima**: 100% de auditabilidade.

    - **Ação corretiva**: Implementação de controles de versionamento e logs de auditoria.

&emsp;&emsp;O monitoramento dos atributos de qualidade de dados será conduzido pela Equipe de Pesquisa e Análise de Dados, que terá a responsabilidade de acompanhar periodicamente os indicadores por meio de dashboards e relatórios mensais. Caso sejam identificados desvios em relação às metas mínimas estabelecidas, estes deverão ser comunicados de forma imediata ao Data Owner, que, em conjunto com o Data Steward e o Data Custodian, definirá e implementará as ações corretivas necessárias para restabelecer os níveis adequados de qualidade dos dados.

&emsp;&emsp;Além disso, será instituído um mecanismo de avaliação da eficácia das ações corretivas, permitindo verificar se os ajustes aplicados resultaram em melhorias mensuráveis. Esse processo será conduzido de forma incremental, considerando a evolução da maturidade da governança de dados como um objetivo a ser conquistado em etapas, reforçando a melhoria contínua e o aprendizado organizacional.

## Gestão de Metadados e Catálogo de Dados

&emsp;&emsp;Esta seção define como o projeto organizará **descrições, definições e linhagem** dos dados para promover **reutilização, rastreabilidade e descoberta**. O objetivo é garantir que qualquer pessoa autorizada consiga entender **o que é cada dado, de onde veio, como foi transformado e como deve ser usado** — reduzindo ambiguidade, retrabalho e riscos de conformidade (LGPD).

### Estratégia e Ferramenta de Catalogação

**Abordagem híbrida (funcional + técnica):**

1. **Catálogo Técnico (fonte da verdade):**

   * Mantido no repositório (`/docs/catalogo/`) em **Markdown** (legível) + **CSV** (tabular) para automações.
   * O **dbdocs (arquivos `.dbml` em `/dbdocs/`)** continua como **espelho técnico** do modelo (tabelas, colunas, tipos, FKs) — versionado em Git, com PRs.
   * Cada PR que altera DBML **deve** atualizar o catálogo em Markdown/CSV.

2. **Glossário de Negócio (business):**

   * Seção única em `/docs/catalogo/Glossario.md`, com **termos** (ex.: “Produtividade\_Corrigida13\_sc\_ha”) e **definições de negócio**.
   * O **Data Steward** garante coerência entre Glossário ↔ Catálogo Técnico ↔ Dashboards.

3. **Linhagem (lineage) de ponta a ponta:**

   * Campo “**Origem**” + “**Transformação**” para cada coluna/medida.
   * Tabela de **Data Mapping** (já utilizada na Modelagem Dimensional) é **referenciada** no catálogo e recebe link cruzado.

4. **Classificação e Sensibilidade (LGPD):**

   * Todo item catalogado recebe **Classificação** (público, interno, confidencial, sensível) e, quando aplicável, **Tipo de dado pessoal** (PII, pseudonimizado, agregado).
   * Colunas marcadas como sensíveis ficam no **Sensitive Vault** (ver seção de Segurança).

> **Ferramentas:** GitHub (versionamento + PR), dbdocs (diagrama e esquema técnico), Markdown/CSV (catálogo legível), Power BI (consumo; medidas DAX catalogadas).

### Metadados Obrigatórios

&emsp;&emsp;Para garantir padronização, os seguintes campos são **obrigatórios** por tipo de artefato:

#### Tabelas de Fato (Fact)

| Campo                    | Descrição                                                                     |
| ------------------------ | ----------------------------------------------------------------------------- |
| **Nome**                 | Nome canônico (ex.: `FatoColheitaCustos_09b`).                                |
| **Descrição de Negócio** | O que a fato representa e **qual evento** mede.                               |
| **Grão (Granularidade)** | Nível do registro (ex.: 1 linha por **Inscrição por Safra**).                 |
| **Medidas**              | Lista de métricas (nome + definição).                                         |
| **Chaves**               | PK/NK, FKs e relacionamento com dimensões.                                    |
| **Periodicidade**        | Frequência de atualização (ex.: safra, mensal, anual).                        |
| **Fonte**                | Sistemas/planilhas de origem (com data mapping).                              |
| **Transformações**       | Síntese das regras críticas (limpeza, cálculos, unpivot, SCD).                |
| **Qualidade**            | Regras de validação e KPIs de qualidade relevantes.                           |
| **Classificação LGPD**   | Público/Interno/Confidencial/Sensível; se PII, indicar se **pseudonimizado**. |
| **Owner/Steward**        | Responsáveis por negócio (Owner) e curadoria (Steward).                       |
| **Data de Versão**       | SemVer do esquema (**x.y.z**) + data de alteração.                            |

#### Tabelas de Dimensão (Dimension)

| Campo                    | Descrição                                                                     |
| ------------------------ | ----------------------------------------------------------------------------- |
| **Nome**                 | Nome canônico (ex.: `DimSafra`, `DimLocalidade`).                             |
| **Descrição de Negócio** | Papel da dimensão no contexto analítico.                                      |
| **Atributos**            | Lista de colunas com definição (domínios/hierarquias).                        |
| **Chave Surrogada**      | Indicar SK e NK (se houver) e política de SCD (ex.: SCD2 para `DimProdutor`). |
| **Hierarquias**          | Ex.: Município → UF → Região → País.                                          |
| **Periodicidade**        | Frequência de atualização/ciclos de mudança esperados.                        |
| **Fonte**                | Origens e regras de integração.                                               |
| **Classificação LGPD**   | Inclusão de PII? Pseudonimização? Camada restrita?                            |
| **Owner/Steward**        | Responsáveis.                                                                 |
| **Data de Versão**       | SemVer do esquema (**x.y.z**) + data de alteração.                            |

#### Medidas (Métricas, incl. DAX/derivadas)

| Campo                    | Descrição                                                                                              |
| ------------------------ | ------------------------------------------------------------------------------------------------------ |
| **Nome da Medida**       | Nome canônico e amigável (ex.: `Margem_Bruta_percent`).                                                |
| **Definição de Negócio** | Fórmula de negócio em linguagem natural (o que significa).                                             |
| **Fórmula Técnica**      | Expressão (ex.: DAX/SQL) ou regra de cálculo equivalente.                                              |
| **Grão Esperado**        | Nível de agregação adequado (linha, gleba, safra, etc.).                                               |
| **Dependências**         | Campos/medidas/tabelas utilizados.                                                                     |
| **Unidade**              | Ex.: %, sc/ha, R\$/ha, R\$/sc.                                                                         |
| **Qualidade/Validações** | Tratamento de divisão por zero, nulos, outliers.                                                       |
| **Periodicidade**        | Frequência de recálculo/atualização.                                                                   |
| **Owner/Steward**        | Responsáveis pela medida (negócio e curadoria).                                                        |
| **Classificação**        | Sensível/Não sensível; se derivar PII, indicar **agregação** e **anonimização**.                       |
| **Data de Versão**       | Versão da medida (quando a fórmula muda, aumentar **minor** ou **major**, conforme impacto analítico). |

### Procedimentos de Atualização e Versionamento

**Fluxo de mudança (Change Management):**

1. **Proposição:** autor abre **Issue** descrevendo a mudança (nova coluna, ajuste de medida, renomeação).
2. **Impacto:** Data Steward avalia **impacto analítico e LGPD** (dimensões, fatos, dashboards afetados).
3. **Implementação:** abrir **PR** que **sempre** atualiza:

   * DBML (estrutura),
   * Catálogo (`/docs/catalogo/*.md` + CSV),
   * Glossário (se termo novo/alterado),
   * Data Mapping (se origem/transformação mudar).
4. **Revisão:** 1+ reviewer (Steward + Custodian quando envolver segurança/infra).
5. **Versionamento Semântico (SemVer):**

   * **MAJOR**: quebra compatibilidade (ex.: remove/renomeia coluna, muda grão).
   * **MINOR**: adiciona de forma compatível (nova coluna/medida).
   * **PATCH**: correções sem impacto semântico (typo, descrição).
6. **Tag/Release:** criar tag `catalogo-vX.Y.Z` e **anotações** do que mudou (changelog).
7. **Comunicação:** notificar interessados (Owner, time de BI) e atualizar referências em dashboards.

**Periodicidade de revisão:**

* **Mensal:** revisão de catálogo e glossário (Steward).
* **Sob demanda:** mudanças vindas de novas safras/planilhas ou ajustes de regras.

**Auditoria e trilhas:**

* PRs e Issues **são a trilha oficial**; todo item catalogado tem **autor, data e justificativa**.
* Logs de execução (ETL) referenciam a **versão do catálogo** vigente.

### Exemplo — Metadados da Tabela `FatoColheitaCustos_09b`

| Campo                    | Valor                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Nome**                 | FatoColheitaCustos\_09b                                                                                                                                                                                                                                                                                                                                                                                                      |
| **Descrição de Negócio** | Consolida custos e produtividade do ciclo de **colheita → secagem → logística → armazenagem → comercialização** por **Inscrição** e **Safra**.                                                                                                                                                                                                                                                                               |
| **Grão**                 | 1 linha por **Inscrição** × **Safra**.                                                                                                                                                                                                                                                                                                                                                                                       |
| **Medidas (exemplos)**   | `Produtividade_Colheita_sc_ha`, `Produtividade_Corrigida13_sc_ha`, `Custo_Colheita_RS_ha`, `Custo_Secagem_RS_ha`, `Custo_Frete_RS_ha`, `Custo_Total_RS_ha`, `Custo_Total_RS_sc`, `Margem_Bruta_percent`.                                                                                                                                                                                                                     |
| **Chaves/FKs**           | PK: `Inscricao`; FKs: `Safra`→DimSafra, `DataInscricaoID`/`DataUltEdicaoID`→DimTempo, `LocalidadeID`→DimLocalidade, `CategoriaID`→DimCategoriaInscricao, `ProdutorID`→DimProdutor, `ConsultorID`→DimConsultor, `StatusAuditoriaID`→DimStatusAuditoria, `ColheitaOperacaoID`→DimColheitaOperacao, `SecagemID`→DimSecagem, `LogisticaID`→DimLogistica, `ArmazenagemID`→DimArmazenagem, `ComercializacaoID`→DimComercializacao. |
| **Periodicidade**        | Atualização por safra; revisões pontuais conforme retificações de planilhas.                                                                                                                                                                                                                                                                                                                                                 |
| **Fonte**                | `geral.xlsx` (métricas base), planilhas setoriais (secagem/logística/armazenagem/comercialização), `metadata.xlsx` (origem).                                                                                                                                                                                                                                                                                                 |
| **Transformações**       | Normalização de domínios; cálculos derivados (`Custo_Total_RS_sc = Custo_Total_RS_ha / Produtividade_Colheita_sc_ha`); unificação de categorias; validações de **ranges** e **consistência temporal**.                                                                                                                                                                                                                       |
| **Qualidade**            | Regras: produtividade > 0; custos ≥ 0; coerência entre `Umidade_Entrada` e `Umidade_Saida` (DimSecagem); KPIs acompanhados pelo Steward.                                                                                                                                                                                                                                                                                     |
| **Classificação LGPD**   | **Interno**; sem PII materializada (Produtor/Consultor **pseudonimizados** via SK e HashPII nas dimensões).                                                                                                                                                                                                                                                                                                                  |
| **Owner / Steward**      | Owner: Diretoria Técnica CESB; Steward: Equipe de Pesquisa e Análise de Dados.                                                                                                                                                                                                                                                                                                                                               |
| **Versão (SemVer)**      | **1.2.0** (adicionadas medidas de comercialização); anterior: 1.1.0 (inclusão `DimArmazenagem`), 1.0.0 (versão inicial).                                                                                                                                                                                                                                                                                                     |

**Exemplo — Atributos (colunas) da Fato (recorte):**

| Coluna                             | Tipo          | Definição de Negócio                           | Origem / Transformação                                   | Sensibilidade |
| ---------------------------------- | ------------- | ---------------------------------------------- | -------------------------------------------------------- | ------------- |
| Inscricao                          | varchar       | Identificador natural da inscrição no desafio. | `geral.xlsx:inscricao_id` (cópia direta)                 | Interno       |
| Safra                              | varchar       | Período agrícola (AAAA/AA).                    | Padronização e split Ano\_Inicio/Ano\_Fim (DimSafra).    | Público       |
| Produtividade\_Corrigida13\_sc\_ha | numeric(12,4) | Produtividade corrigida para 13% de umidade.   | Conversão + regra de correção na etapa de transformação. | Interno       |
| Custo\_Total\_RS\_sc               | numeric(12,4) | Custo total por saca colhida.                  | Derivação: `Custo_Total_RS_ha / Produtividade_Colheita`. | Interno       |
| BD\_Origem                         | varchar       | Sistema/planilha que originou o registro.      | `metadata.xlsx`                                          | Interno       |
| created\_at / updated\_at          | timestamp     | Auditoria de criação/atualização do registro.  | Geradas pelo ETL                                         | Interno       |

**Exemplo — Medida (catálogo de medidas):**

| Campo                   | Valor                                                                     |
| ----------------------- | ------------------------------------------------------------------------- |
| **Nome da Medida**      | Margem\_Bruta\_percent                                                    |
| **Definição (negócio)** | Percentual de margem bruta da operação de colheita até a comercialização. |
| **Fórmula técnica**     | `Margem_Bruta_percent = (Lucro_Bruto_RS_ha / Receita_Bruta_RS_ha) * 100`  |
| **Grão esperado**       | Inscrição × Safra (agregável por região/consultor).                       |
| **Unidade**             | %                                                                         |
| **Dependências**        | `Lucro_Bruto_RS_ha`, `Receita_Bruta_RS_ha` (FatoColheitaCustos\_09b).     |
| **Validações**          | Tratar divisão por zero e nulos; clamp de 0–100% quando aplicável.        |
| **Owner/Steward**       | Diretoria Técnica / Equipe de Pesquisa e Análise de Dados.                |
| **Versão**              | 1.0.1 (ajuste de arredondamento).                                         |
| **Classificação**       | Interno (derivada de dados não PII).                                      |

### Padrões de Nomenclatura (resumo)

* **Tabelas:** `Fato*`, `Dim*`, `Bridge*` (inglês técnico para tipos; português para domínio).
* **Colunas de métricas:** `Medida_Unidade` (ex.: `Custo_Total_RS_ha`, `Produtividade_sc_ha`).
* **IDs e chaves:** `*ID` para SK/FK; `Inscricao` e `Safra` como NK/relacionamento onde aplicável.
* **Datas:** `Data*ID` para FKs do tempo; formato ISO na origem.
* **Medidas DAX:** nomes descritivos + unidade quando relevante.

### Responsabilidades (RACI resumido)

| Atividade                      | Owner (O) | Steward (S) | Custodian (C) | Time (T) |
| ------------------------------ | --------- | ----------- | ------------- | -------- |
| Criar/alterar metadados        |           | **S**       |               | **T**    |
| Validar impacto (negócio/LGPD) | **O**     | **S**       | **C**         |          |
| Atualizar DBML e catálogo      |           | **S**       |               | **T**    |
| Revisão técnica / Segurança    |           |             | **C**         |          |
| Aprovação final e comunicação  | **O**     | **S**       |               |          |


## Classificação de Dados e Proteção

  Esta seção define **como classificar e proteger** os dados do projeto, com foco em **conformidade à LGPD**, redução de risco e suporte ao uso ético e seguro das informações. A classificação é **obrigatória** no catálogo (Seção 3) e orienta **acesso, criptografia, retenção e compartilhamento**.

### Categorias de Classificação

| Nível            | Definição (LGPD/negócio)                                                                 | Exemplos (contexto CESB)                                                                                 | Base de Acesso (padrão)              |
| ---------------- | ---------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | ------------------------------------ |
| **Público**      | Informação que pode ser divulgada sem risco a titulares/negócio.                         | Estatísticas agregadas por **safra/região**; conteúdos do site; termos e glossário sem PII.              | Livre (sem autenticação)             |
| **Interno**      | Uso interno; impacto baixo se divulgado. Sem PII.                                        | Fatos/dimensões **não PII** (ex.: `FatoColheitaCustos_09b` sem identificação pessoal); regras DAX.       | Perfis **Read** e **Write**          |
| **Confidencial** | Uso restrito; pode conter segredos de negócio e dados contratuais; **sem PII sensível**. | Planilhas de **parceiros**, contratos, mapeamentos de custo detalhados; catálogos com preços negociados. | **Need-to-know**; aprovação do Owner |
| **Sensível**     | Dados pessoais (LGPD art. 5º, I) e/ou **dados pessoais sensíveis** (art. 5º, II).        | Identificadores de **produtor/consultor**, contatos, localização precisa, saúde/biometria (se houver).   | **Cofre (Vault)**; mínimo privilégio |

> **Observação:** “**PII**” (dados pessoais identificáveis) e “**dados pessoais sensíveis**” (ex.: saúde, religião) exigem controles reforçados e **base legal** explícita (LGPD art. 7º e art. 11).

### Critérios de Classificação (como decidir o nível)

1. **Identificabilidade:** o dado identifica (direta/indiretamente) uma pessoa?

   * Sim → **Sensível** (se incluir categoria sensível) ou **Confidencial (PII comum)**;
   * Não → avaliar valor de negócio/risco.
2. **Risco de divulgação:** vazamento impacta titulares/negócio/reputação?

   * Alto → **Confidencial**; Médio → **Interno**; Baixo → **Público**.
3. **Obrigação legal/contratual:** contratos de parceiro ou LGPD impõem restrições?

   * Sim → **Confidencial**/**Sensível** conforme o caso.
4. **Necessidade de negócio:** existe propósito legítimo e proporcional (minimização)?

   * Se não, **não coletar/armazenar**.

**Exemplos práticos**

* **Safra (AAAA/AA)**, **Produtividade média por região**: **Público** (agregado, sem PII).
* **Fatos com custos por inscrição** **sem** identificação pessoal: **Interno**.
* **Planilha de parceiro com condições comerciais**: **Confidencial**.
* **Cadastro de produtor/consultor (antes da pseudonimização)**: **Sensível** → armazenar **apenas no Vault**.

### Controles Técnicos e Organizacionais por Nível

| Controle                         | Público            | Interno                 | Confidencial                       | Sensível (PII)                                                   |
| -------------------------------- | ------------------ | ----------------------- | ---------------------------------- | ---------------------------------------------------------------- |
| **Acesso (RBAC/IAM)**            | Livre              | Read/Write por time     | **Need-to-know** + aprovação Owner | **Mínimo privilégio**, dupla aprovação (Owner + Custodian)       |
| **Criptografia em repouso**      | Opcional           | Recomendado             | **Obrigatório (AES-256)**          | **Obrigatório (AES-256)** em Vault                               |
| **Criptografia em trânsito**     | TLS 1.3            | TLS 1.3                 | **TLS 1.3**                        | **TLS 1.3**                                                      |
| **Pseudonimização/Anonimização** | Não aplicável      | Recomendado p/ amostras | Recomendado                        | **Obrigatório** (hash/PK substituta; separar chaves em cofre)    |
| **Segregação por camadas**       | Analytics          | Trusted/Analytics       | Trusted/Analytics (restrito)       | **Sensitive Vault** (isolado, sem acesso BI direto)              |
| **Logs/Auditoria imutável**      | Básico             | Padrão                  | **Detalhado** (acesso/extração)    | **Detalhado + alertas SIEM**                                     |
| **Backups/DR**                   | Semanal            | Diário                  | **Diário + retenção mensal**       | **Diário + testes de restauração trimestrais**                   |
| **Retenção**                     | Conforme utilidade | Por política            | Prazo contratual                   | **Mínimo necessário** (LGPD art. 15); exclusão segura (wipe/TTL) |
| **Teste de intrusão/Hardening**  | N/A                | Recomendado             | **Semestral**                      | **Semestral + revisão de segredos**                              |
| **Treinamento/Conscientização**  | N/A                | Anual                   | **Semestral direcionado**          | **Semestral (LGPD + incidentes)**                                |

### Registro de Consentimento e Base Legal (LGPD)

**Bases legais usuais no projeto** (art. 7º e 11):

* **Execução de contrato** (parcerias, participação no desafio);
* **Legítimo interesse** (com **LIA** – Legitimate Interest Assessment – documentado);
* **Pesquisa** (com **anonimização** sempre que possível);
* **Consentimento** (quando necessário, **livre, informado e inequívoco**).

**Como registramos o consentimento e bases legais**

* Tabela/arquivo **`Consentimentos`** (ou coleção) com:
  `TitularID` (hash), `BaseLegal`, `Finalidade`, `EscopoDados`, `Versao_Termos`, `Data_Captura`, `Canal` (form/app), `Validade`, `Revogado?`, `Data_Revogacao`, `Prova` (hash do documento/termo).
* O **catálogo (Seção 3)** referencia **BaseLegal** por **tabela/coluna** quando há PII.
* Qualquer **uso secundário** (nova finalidade) exige **nova avaliação** (e consentimento se aplicável).

**Direitos do titular (art. 18) — procedimento**

1. **Recebimento do pedido** (e-mail/form) → ticket no helpdesk;
2. **Validação de identidade** (sem coletar mais do que o necessário);
3. **Rastreio**: localizar dados via catálogo + linhagem (Data Mapping) e por **TitularID/Hash**;
4. **Atendimento**: acesso/portabilidade/correção/eliminação/anonimização conforme elegibilidade;
5. **Registro**: logar ação e prazo de atendimento.

### Rastreabilidade e Evidências

* **Linhagem ponta a ponta** no catálogo: cada coluna/medida registra **Origem**, **Transformação** e **Classificação**.
* **Logs auditáveis** (quem, quando, o que, de onde) — retidos por **12 meses** (mínimo); exportáveis para compliance.
* **Etiquetas de classificação** (labels) aplicadas no esquema e propagadas aos relatórios (ex.: `Classificação = Interno`).
* **Checks automáticos** no CI (pré-merge): impedir PR que **reduz** nível de proteção (ex.: mover PII do Vault para Analytics).

### Exemplos práticos (aplicados ao DW)

**Exemplo 1 — `DimProdutor` (SCD2, com PII)**

* Classificação: **Sensível** → armazenar no **Vault**.
* DW analítico usa **`ProdutorID` (SK)** e **`HashPII`**; nenhum **nome/CPF** no Analytics.
* Acesso: somente Custodian + Steward sob demanda.
* Consentimento: base legal **contratual**; se uso adicional (marketing), exigir **consentimento** específico.

**Exemplo 2 — `FatoColheitaCustos_09b` (sem PII)**

* Classificação: **Interno**.
* Publicação externa: apenas **agregados** (regional/safra) → passam a **Público** após anonimização/revisão do Owner.

**Exemplo 3 — Planilhas de parceiro com preços**

* Classificação: **Confidencial**.
* Acesso condicionado a NDA/contrato; criptografia em repouso; logs detalhados de download/consulta.

### Procedimentos Operacionais (runbook)

**Fluxo de classificação ao criar/alterar dado**

1. Autor abre **Issue** com proposta e **nível sugerido**;
2. Steward avalia **classificação + minimização**;
3. Custodian define **controles técnicos** (Vault, RBAC, criptografia);
4. Owner aprova; PR aplica **label** no catálogo e, se PII, cria/atualiza entrada em `Consentimentos`.

**Incidente de segurança (resumo)**

* **Detectar → Conter → Notificar** (Owner + Jurídico; ANPD/afetados quando aplicável) → **Erradicar** → **Lições aprendidas**;
* SLA inicial de avaliação: **24h**; relatório pós-incidente arquivado.

### Tabelas de apoio (modelo sugerido)

**Tabela `Consentimentos` (camada Confidencial/Sensível)**

| Campo              | Tipo     | Descrição                                                          |
| ------------------ | -------- | ------------------------------------------------------------------ |
| TitularHash        | varchar  | Hash estável do titular (não reversível)                           |
| BaseLegal          | enum     | `contrato`, `legitimo_interesse`, `pesquisa`, `consentimento`, ... |
| Finalidade         | text     | Propósito específico (ex.: “participação no desafio 20XX”)         |
| EscopoDados        | text     | Quais dados (categorias)                                           |
| VersaoTermos       | varchar  | Versão do termo aceito                                             |
| DataCaptura        | datetime | Quando foi obtido                                                  |
| Canal              | varchar  | Onde foi obtido (app, formulário, e-mail)                          |
| Revogado           | boolean  | Se o titular revogou                                               |
| DataRevogacao      | datetime | Quando revogou                                                     |
| ProvaDocumentoHash | varchar  | Hash/ID do termo/arquivo armazenado                                |

## Segurança e Acesso aos Dados

&emsp;&emsp;A segurança da informação e o controle de acesso são pilares centrais da governança de dados no CESB, garantindo que **somente usuários autorizados** tenham acesso a dados conforme sua função, que **dados sensíveis** sejam tratados em conformidade com a LGPD e que a **integridade, confidencialidade e disponibilidade** da informação sejam preservadas em todo o ciclo de vida.

### Perfis de Acesso

&emsp;&emsp;Para assegurar o princípio do **menor privilégio** e evitar riscos de exposição indevida, os perfis de acesso serão segmentados da seguinte forma:

* **Leitura (Read-Only):**
&emsp;&emsp;Usuários com permissão apenas de consulta, destinados a analistas e consultores que necessitam visualizar relatórios e indicadores sem alterar os dados.

* **Edição Controlada (Write):**
&emsp;&emsp;Permite inclusão ou atualização de registros em camadas de **staging** ou **trusted**, sendo restrita a engenheiros de dados e equipe de pesquisa, sob supervisão do Data Steward.

* **Administração (Admin):**
&emsp;&emsp;Responsável por configurar ambientes, gerenciar acessos e aplicar políticas de segurança. Restrito ao Data Custodian e equipe de TI.

* **Acesso Governamental/Parceiros:**
&emsp;&emsp;Perfil eventual, concedido sob demanda, com recorte apenas de datasets específicos, anonimizados e auditados.

### Segregação por Camadas

&emsp;&emsp;Para reforçar a governança, os dados serão organizados em **camadas de segurança**:

* **Staging:** dados brutos, acessíveis apenas pela equipe técnica, sem uso analítico direto.
* **Trusted:** dados já limpos e padronizados, com acesso restrito a engenheiros de dados e pesquisadores.
* **Analytics:** camada final, onde ficam os datasets consumidos por dashboards e relatórios, acessíveis a perfis de leitura.
* **Sensitive Vault (Cofre de Dados):** camada isolada para dados pessoais e sensíveis (PII), com acesso altamente restrito e criptografado.

### Práticas de Segurança

&emsp;&emsp;As seguintes práticas técnicas serão aplicadas para assegurar a proteção dos dados:

* **Criptografia:**
  Dados sensíveis serão criptografados em repouso (AES-256) e em trânsito (TLS 1.3).
* **Auditoria e Logs:**
  Todas as operações de leitura, gravação e exclusão serão registradas em logs centralizados e imutáveis.
* **Backups e Recuperação:**
  Rotinas automáticas de backup serão executadas diariamente, com retenção de cópias semanais e mensais, armazenadas em ambiente redundante.
* **Segregação de Ambientes:**
  Desenvolvimento, homologação e produção serão isolados para evitar vazamentos de dados em testes.
* **Monitoramento Contínuo:**
  Ferramentas de SIEM (Security Information and Event Management) monitorarão acessos suspeitos e alertarão a equipe de TI em tempo real.

### Autenticação e Controle de Sessões

&emsp;&emsp;Para garantir que somente usuários autorizados tenham acesso aos sistemas, os seguintes mecanismos serão aplicados:

* **Autenticação Multifator (MFA):** exigida para perfis de escrita e administração.
* **Controle de Sessões:** sessões expiram automaticamente após 30 minutos de inatividade.
* **Gestão de Identidades:** integração com sistemas de IAM (Identity and Access Management), permitindo rastrear usuários e revogar acessos de forma centralizada.
* **Política de Senhas:** senhas fortes, com expiração a cada 90 dias, sendo vedado o reuso de senhas anteriores.

## Ciclo de Vida dos Dados

&emsp;&emsp;Esta seção estabelece o **fluxo ponta a ponta** dos dados no projeto — da **ingestão** ao **descarte seguro** — e define **retenções**, **procedimentos de auditoria/versionamento/arquivamento**, além de **regras de reúso e rastreabilidade** entre fontes e o DW.

### Modelo do Ciclo (visão textual)

1. **Coleta & Ingestão (Landing/Raw)**

   * Entrada de planilhas, exports de sistemas, formulários e arquivos parceiros.
   * Validações mínimas de formato/Esquema (schema-on-read) e antivírus.
   * Registro inicial no catálogo: *fonte, data, checksum, proprietário, base legal*.

2. **Qualidade & Staging (pré-tratamento)**

   * Padronização de tipos/unidades, normalização de domínios, tratamento de nulos.
   * Regras iniciais de qualidade (completude, ranges, datas plausíveis).
   * Nada é consumido diretamente desta camada.

3. **Transformação & Trusted (modelo canônico)**

   * Aplicação das regras de negócio, deduplicação, SCD, pseudonimização/anonimização.
   * Carga das **Dim**\* e **Fato**\* conforme DBML (dbdocs).
   * Linhagem detalhada (mapeamentos e fórmulas) registrada no catálogo.

4. **Publicação & Analytics**

   * Criação de datasets analíticos (views, marts) para BI/Power BI.
   * Catálogo de **medidas** (DAX/SQL) com fórmulas e grão esperado.

5. **Consumo & Governança Operacional**

   * Dashboards, relatórios, extrações controladas.
   * Monitoramento de SLAs e KPIs de qualidade; alertas e correções.

6. **Arquivamento & Retenção**

   * Congelamento de “fotografias” por **safra** (snapshots) para reprodutibilidade.
   * Armazenamento criptografado em *cold storage* com metadados imutáveis.

7. **Descarte Seguro (EOL)**

   * Eliminação conforme política/lei (LGPD), com **wipe criptográfico** e evidência de descarte.
   * Propagação da exclusão para derivados (linhagem reversa).

### Prazos de Retenção e Descarte

| Camada / Artefato                          | Retenção padrão                                                                   | Descarte / Observações                                                                                    |
| ------------------------------------------ | --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| **Landing/Raw (originais recebidos)**      | **12 meses**                                                                      | Wipe criptográfico após prazo; manter **hash** + metadados para prova de integridade (sem conteúdo).      |
| **Staging (arquivos/tabelas temporárias)** | **90 dias**                                                                       | Eliminar automaticamente (TTL) após promoção para Trusted.                                                |
| **Trusted (DW canônico, sem PII)**         | **10 anos** (histórico por safra)                                                 | Avaliar extensão conforme valor analítico; anonimização adicional para compartilhamentos externos.        |
| **Analytics (marts/views para BI)**        | **5 anos** ou enquanto o relatório estiver ativo                                  | Regerar a partir do Trusted quando necessário; remover artefatos órfãos trimestralmente.                  |
| **Sensitive Vault (PII e sensíveis)**      | Pelo **menor** entre *fim do contrato + 5 anos* **ou** revogação do consentimento | Em revogação: anonimizar/eliminar no prazo máximo **30 dias**; manter *prova de consentimento* (sem PII). |
| **Logs/Auditoria de acesso e ETL**         | **24 meses**                                                                      | Exportáveis a compliance; armazenamento imutável (WORM) quando aplicável.                                 |
| **Backups (nível base de dados)**          | Diários: **30 dias**; Semanais: **3 meses**; Mensais: **12 meses**                | Criptografados; testes de restauração **trimestrais** documentados.                                       |
| **Snapshots por Safra (arquivos “foto”)**  | **5 anos**                                                                        | Congelados com checksum, versão do catálogo e do DBML.                                                    |
| **Catálogo/Metadados/Glossário**           | **Permanente**                                                                    | Nunca descartar; é a fonte de verdade da linhagem e governança.                                           |

> **Obs.:** prazos podem ser ajustados por **contrato** ou **requisito legal**; sempre registrar exceções no catálogo.

### Auditoria, Versionamento e Arquivamento

**Auditoria**

* ETL e acessos registrados com: *quem, quando, de onde, o quê* (tabelas/colunas afetadas).
* Correlações com **versão do catálogo** e **hash do pacote de dados** (integridade).
* Retenção mínima de logs: **24 meses** (SIEM + storage imutável onde aplicável).

**Versionamento (SemVer)**

* **DBML/Esquema**: `MAJOR` (quebra), `MINOR` (aditivo), `PATCH` (correção).
* **Catálogo/Medidas**: versão própria por artefato + *changelog* em PR.
* Datasets analíticos publicados com **rótulo de versão** (ex.: `analytics.custos_v1_2`).

**Arquivamento**

* Snapshots por **safra**: export de fatos/dimensões relevantes **+** catálogo correspondente **+** data mapping (ZIP assinado + checksum).
* Armazenamento **criptografado** em classe *cold storage*; política WORM quando exigida.

### Regras de Reúso e Rastreabilidade (Fonte → DW → BI)

**Reúso**

* É **proibido** consumir dados diretamente de **Landing** ou **Staging**.
* Toda derivação deve partir de **Trusted**; **Analytics** é a camada preferencial para consumo.
* Reusos externos exigem **anonimização/pseudonimização** e revisão do **Data Owner**.

**Rastreabilidade (Lineage)**

* Cada coluna/medida no catálogo possui: **Origem**, **Transformação**, **Dependências**, **Classificação**, **Base Legal**.
* Códigos de ETL embutem a **versão do catálogo** e do **DBML** ao gravar (`created_at`, `updated_at`, `catalog_version`, `schema_version`).
* **Propagação de direitos**: pedidos de correção/eliminação (LGPD) se propagam por **linhagem reversa** (Trusted → Staging → Raw e Analytics).

### Procedimentos Operacionais (Checklists)

**Ingestão**

* [ ] Validar formato, vírus, integridade (checksum);
* [ ] Registrar **fonte**, **base legal** e **classificação** no catálogo;
* [ ] Salvar no **Landing** (criptografado).

**Promoção para Trusted**

* [ ] Executar regras de qualidade e normalização;
* [ ] Aplicar **pseudonimização**/anonimização quando houver PII;
* [ ] Atualizar **DBML** e **catálogo** via PR;
* [ ] Registrar **versionamento** e **linhagem**.

**Publicação para Analytics**

* [ ] Criar views/tabelas com **nomenclatura e versão**;
* [ ] Catalogar **medidas** e **filtros**;
* [ ] Testes de regressão em dashboards críticos.

**Arquivamento & Descarte**

* [ ] Gerar **snapshot** (dados + metadados + checksums);
* [ ] Mover para **cold storage**;
* [ ] Programar **TTL**/Wipe conforme tabela de retenção;
* [ ] Registrar **evidência de descarte** (ticket + hash).

### Diagrama (alto nível – fluxo lógico)

```
[Fontes/Parceiros/Formulários]
          |
          v
     Landing / Raw  --(valida formato/antivírus, cataloga)-->
          |
          v
        Staging  --(limpeza/normalização/qualidade)-->
          |
          v
        Trusted  --(regras negócio, SCD, pseudonimização)-->
          |                     \
          |                      \---> Sensitive Vault (PII)
          v
       Analytics  --(marts/views, medidas)--> Dashboards/Relatórios/Extracts
          |
          v
   Snapshots (Safra) / Arquivo frio  <--- Backups/Logs (auditoria)
          |
          v
      Descarte Seguro (wipe + evidência)
```

## Avaliação de Maturidade em Governança de Dados

&emsp;&emsp;Para avaliar a maturidade da governança de dados no CESB, utilizamos como referência o **DAMA-DMBOK (Data Management Body of Knowledge)**, amplamente adotado para diagnosticar práticas organizacionais, técnicas e culturais. O modelo avalia a maturidade em níveis que vão de **Ad hoc (1)** até **Otimizado (5)**, considerando pilares como **estratégia, pessoas, processos, tecnologia e cultura**.

### Diagnóstico Atual (CESB)

**Nível identificado: 2 — Reativo/Inicial**
(Baseado em evidências já descritas no diagnóstico anterior)

* **Técnico:**

  * Dados são armazenados em múltiplas planilhas e sistemas, com iniciativas recentes de consolidação em DW.
  * Ausência de padronização plena nos metadados, embora haja esforços crescentes em catalogação.
  * Ferramentas de segurança (criptografia, backups, logs) já em implementação.

* **Organizacional:**

  * Estrutura de papéis definida (Owner, Steward, Custodian), mas ainda em fase de formalização.
  * Políticas de acesso segmentado (Read, Write, Admin) desenhadas, mas com baixa aderência cultural.
  * Responsabilidades documentadas, mas execução ainda parcial e dependente de indivíduos.

* **Cultural:**

  * Engajamento em crescimento, mas ainda centrado em iniciativas técnicas.
  * Pouca disseminação da cultura de dados entre áreas de negócio.
  * Dependência de consultorias/terceiros para padronização de processos.

### Lacunas e Riscos

1. **Padronização insuficiente:** catalogação e nomenclatura ainda não internalizadas em todos os times.
2. **Qualidade de dados inconsistente:** validações aplicadas de forma reativa, sem monitoramento contínuo automatizado.
3. **Gestão de mudanças fragmentada:** versionamento ocorre, mas falta disciplina em integração com PRs e comunicação aos stakeholders.
4. **Cultura de dados incipiente:** foco técnico maior que a valorização do uso estratégico e transversal de dados.
5. **Risco de conformidade LGPD:** embora controles já estejam previstos, há risco de exposição em fluxos manuais e dispersos de PII.

### Oportunidades

* Aproveitar a **estruturação do DW e catálogo** como base para instituir políticas corporativas de dados.
* Utilizar **KPIs de qualidade e auditoria** como gatilho para evolução cultural e alinhamento entre áreas.
* Expandir a função de **Data Stewardship** como ponte entre equipes técnicas e agronômicas.
* Posicionar o CESB como **referência em governança de dados agrícolas**, fortalecendo parcerias e legitimidade.

### Plano de Ação (Roadmap de Evolução)

**Horizonte curto (0–6 meses):**

* Formalizar papéis (Owner, Steward, Custodian) com atribuições explícitas em documentos internos.
* Instituir **revisão mensal obrigatória** do catálogo de metadados.
* Criar treinamentos básicos em **qualidade e classificação de dados** para pesquisadores e consultores.
* Implantar **checklists operacionais** para ingestão, transformação e publicação.

**Horizonte médio (6–18 meses):**

* Automatizar monitoramento de qualidade (acurácia, completude, consistência).
* Expandir auditoria de logs para relatórios de **compliance trimestrais**.
* Estabelecer **processo formal de change management**: PR + catálogo + DBML + comunicação.
* Introduzir **comitê de governança de dados** com reuniões bimestrais.

**Horizonte longo (18–36 meses):**

* Avançar para nível **3 (Proativo)** de maturidade: processos padronizados e auditáveis.
* Implantar **data lineage automatizado** integrado ao DW/ETL.
* Promover cultura de dados com **workshops interdisciplinares** (TI, agronomia, consultoria, diretoria).
* Certificação/adesão a frameworks internacionais de **data governance** (ISO 8000, DCAM).

### Síntese — Roadmap de Evolução de Maturidade

| Dimensão           | Nível Atual (2 – Reativo)                | Meta (3 – Proativo)                          | Ação-chave                                        |
| ------------------ | ---------------------------------------- | -------------------------------------------- | ------------------------------------------------- |
| **Técnico**        | DW inicial, catálogo parcial             | DW consolidado, catálogo completo/versionado | Automatizar qualidade, lineage e auditoria        |
| **Organizacional** | Papéis definidos mas informais           | Estrutura formal com comitê de governança    | Institucionalizar Owner, Steward, Custodian       |
| **Cultural**       | Conscientização restrita ao time técnico | Cultura disseminada em todas as áreas        | Treinamentos, workshops e dashboards de qualidade |
| **Compliance**     | Controles previstos mas pouco testados   | Controles ativos e auditáveis regularmente   | Relatórios trimestrais de LGPD e auditoria        |

**Conclusão:**
&emsp;&emsp;O CESB encontra-se no nível 2 (Reativo) de maturidade, caracterizado por práticas emergentes, dependência de iniciativas técnicas e baixa integração cultural e organizacional.

&emsp;&emsp;O plano proposto prioriza ações estruturantes (formalização de papéis, catálogo e treinamentos) no curto prazo, seguidas de automação e governança compartilhada no médio prazo, culminando em cultura de dados disseminada e certificações de referência no longo prazo.

&emsp;&emsp;Esse caminho permitirá, em até 3 anos, evoluir para o nível 3 (Proativo), garantindo maior confiabilidade, conformidade regulatória e uso estratégico dos dados. Assim, o CESB estará mais alinhado com seus direcionadores de negócio — fortalecer a legitimidade como referência agrícola, ampliar a eficiência em pesquisas e consolidar os dados como ativo central de competitividade e inovação.

