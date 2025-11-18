# Gestão Evolutiva do Projeto — Sprint 3

Repositório: **2025-2A-T09-ES11-G03** 

Equipe (6 membros): **Davi, Luigi, Kaleb, Breno, Leandro, Maurício**

Período: **Sprint 3**

Artefatos concluídos nesta sprint:

  * **Pipeline ETL - Versão 1**
  * **Governança de Dados do Projeto - Versão 2**
  * **Gestão Evolutiva do Projeto**

## Introdução

### Papéis desempenhados

## 1. Backlog Revisado

### 1.1 Features (Épicos) com Prioridade e Dependências

| ID   | Épico                        | Descrição                                                                  | Prioridade | Dependências |
| ---- | ---------------------------- | -------------------------------------------------------------------------- | ---------- | ------------ |
| EP01 | **Pipeline ETL v1**            | Criação da Pipeline do ETL - versão 1          | Alta       | —            |
| EP02 | **Governança de Dados do Projeto v2** | Estrutura de papéis, políticas de qualidade e classificação conforme LGPD - versão 2   | Alta       | -         |
| EP03 | **Gestão Evolutiva do Projeto**   | Estrutura de papéis, políticas de qualidade e classificação conforme LGPD. | Alta       | -         |

### 1.2 User Stories com Critérios de Aceitação

**EP01 – Pipeline ETL v1**

* **US01**: Como engenheiro de dados, quero ver o fluxo e pipeline de dados na versão inicial.
  **CA**:O pipeline deve extrair dados de pelo menos uma fonte definida.
  **CA**:O processo de transformação deve estar documentado.
  **CA**:Os dados carregados devem estar acessíveis em um repositório único.
  **CA**:Deve haver logs básicos de execução (sucesso/erro).

* **US02**: Como analista, quero que os dados sejam normalizados no pipeline para reduzir inconsistências.
  **CA**:Dados duplicados eliminados.
  **CA**Valores nulos tratados de forma padronizada.
  **CA**Estrutura de schema validada antes do carregamento.

**EP02 – Governança de Dados do Projeto v2**

* **US03**: Como gestor do projeto, quero um catálogo inicial de dados para que todos entendam os ativos disponíveis.
  **CA**: Catálogo criado e acessível a todos os stakeholders.
  **CA**:Cada ativo de dado possui dono definido.
  **CA**:Metadados mínimos documentados (fonte, tipo, periodicidade).

* **US04**: Como organização, quero papéis de Data Owner, Steward e Custodian definidos.
  **CA**: Matriz RACI validada.
  **CA**:Organograma de papéis incluído no repositório do projeto.
  **CA**:Plano de classificação elaborado e aprovado.

**EP03 – Gestão Evoluiva do Projeto**

* **US05**: Como PO, quero relatórios de evolução do projeto para acompanhar entregas de cada sprint.
  **CA**: Dashboard atualizado com status de épicos e features.
  **CA**:Indicadores de progresso (burndown, velocity).
  **CA**:Última versão disponível a cada fechamento de sprint.

* **US06**: Como organização, quero revisões trimestrais de compliance de dados para garantir alinhamento regulatório.
  **CA**: checklist de conformidade aplicado trimestralmente.
  **CA**:Relatório de gaps publicado e validado com o time.
  **CA**:Plano de ação documentado quando houver não-conformidade.

### 1.3 Tasks por Épico (com responsáveis e esforço)

**EP01 – Pipeline ETL v1**

| Task | Descrição                      | Resp. | Est. (h) | Status |
| ---- | ------------------------------ | ----- | -------- | ------ |
| T01  | Testagem com Framework | Breno | 4        | Done   |
| T02  | Base Pipeline                | Kaleb | 4        | Done   |
| T03  | Integracao Pipeline | Davi | 4        | Done   |
| T04  | Módulo de processamento Pipeline                | Todos | 4        | Done   |
| T05  | Testes automatizados | Todos | 4        | Done   |
| T06  | Boas práticas de código | Todos | 4        | Done   |

**EP02 – Governança de Dados do Projeto v2**

| Task | Descrição                      | Resp. | Est. (h) | Status |
| ---- | ------------------------------ | ----- | -------- | ------ |
| T07  | Política de Qualidade de Dados         | Davi e Breno  | 6        | Done   |
| T08 | Gestão de Metadados e Catálogo de Dados     | Davi e Breno | 6        | Done   |
| T09 | Classificação de Dados e Proteção       | Davi e Breno | 5        | Done   |
| T10  | Segurança e Acesso aos Dados | Davi e Breno | 5        | Done   |
| T11  | Ciclo de Vida dos Dados | Davi e Breno | 5        | Done   |
| T12  | Avaliação de Maturidade em Governança | Davi e Breno | 5        | Done   |
| T13  | Estrutura Organizacional da Governança de Dados | Davi e Breno | 5        | Done   |

**EP03 – Gestão Evolutiva do Projeto**

| Task | Descrição                     | Resp.    | Est. (h) | Status |
| ---- | ----------------------------- | -------- | -------- | ------ |
| T14  | Backlog Revisado          | Luigi e Davi | 5        | Done   |
| T15  | Planejamento Sprint 4         | Luigi e Davi     | 5        | Done  |
| T16  | Conformidade com Critérios do Escritório de Projetos           | Luigi e Davi    | 4        | Done   |
| T17  | Políticas de Gestão de Configuração | Luigi e Davi   | 4        | Done   |
| T18  | Métricas da Sprint 3 | Luigi e Davi    | 4        | Done   |

### Carga por pessoa

## 2. Métricas da Sprint 3

  * Throughput: 18/18 tasks concluídas (100%).

  * Cycle Time: médio de 3 dias por task, refletindo maior complexidade em comparação às sprints anteriores devido à implementação prática do ETL.

  * Burndown: concentração de entrega no final.

<div align="center">
  <sub>Burndown</sub>
  <img src="../images/burndown.png" alt="f" width="100%">
  <sup>Fonte: Elaborado pelos autores</sup>
</div>

## 3. Planejamento da Sprint 4

1. **Evoluir o Sistema ETL (v2)**

    * Observabilidade: integrar Prometheus para coleta de métricas (tempo de execução, volume processado, status das execuções) e disponibilizar painéis no Grafana para acompanhamento contínuo.

    * Scripts específicos: desenvolver módulos adicionais no ETL para ingestão de planilhas heterogêneas oriundas do MinIO, com validação de schema e tratamento de inconsistências.

    * Testes automatizados: ampliar a cobertura de testes unitários e de integração, contemplando cenários de falhas, dados inválidos e volume elevado.

    * Integração contínua: atualizar o pipeline de CI para executar os novos testes e validar a instrumentação de métricas antes do merge.

2. **Implementar Reports com Cubos de Dados no Power BI (v1)**

   * Conectar os dashboards aos cubos derivados do Data Warehouse.
   * Definir medidas DAX personalizadas para indicadores críticos.
   * Estruturar filtros hierárquicos (período, região, categoria) e navegação com drill-down/drill-through.
   * Elaborar e executar plano de testes de usabilidade com base em tarefas realistas.

3. **Gestão Evolutiva do Projeto (v4)**

   * Revisar backlog e atualizar épicos, user stories e tasks conforme aprendizados da Sprint 3.
   * Consolidar métricas da sprint (throughput, cycle time, burndown) e avaliar desempenho.
   * Garantir conformidade com critérios do Escritório de Projetos.
   * Aplicar políticas de gestão de configuração, assegurando versionamento e rastreabilidade.

## 4. Conformidade

* Estrutura de pastas padronizada (`docs/`, `dbdocs/`, `dashboards/`);
* Rastreabilidade clara (RFs → Modelagem → Dashboards);
* Commits descritivos e PRs revisadas;
* Planejamento de releases com tags a partir da próxima sprint.

## 5. Políticas de Gestão de Configuração

* Fluxo simplificado de branches (`main`, `develop`, `feature/*`);
* PRs revisadas e branch protection;
* Templates de PR e Issues aplicados;
* Commits convencionais (*Conventional Commits*).

## 6. Conclusão

&emsp;&emsp;A Sprint 3 marcou a transição do projeto do nível conceitual e documental para a esfera prática e operacional. A equipe entregou a primeira versão do Pipeline ETL, consolidando a capacidade de extração, transformação e carga de dados em um fluxo inicial funcional. Paralelamente, a Governança de Dados evoluiu para uma versão mais madura, incorporando políticas e estruturas que reforçam a qualidade e a segurança das informações.

&emsp;&emsp;No âmbito da gestão evolutiva, o time manteve cadência constante, cumpriu integralmente o backlog planejado e apresentou métricas de execução que refletem estabilidade e previsibilidade. O aprendizado adquirido com a implementação prática do ETL reforça a necessidade de ampliar a observabilidade, diversificar os scripts de ingestão e aumentar a robustez dos testes, pontos já contemplados no planejamento da próxima sprint.

&emsp;&emsp;Assim, a Sprint 3 representou um avanço decisivo no projeto, estabelecendo uma base técnica sólida e validada que permitirá, na Sprint 4, a integração de mecanismos de observabilidade, a implementação dos reports conectados aos cubos de dados e a continuidade da governança como eixo de sustentação da solução.

