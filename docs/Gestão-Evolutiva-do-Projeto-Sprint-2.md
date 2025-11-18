# Gestão Evolutiva do Projeto — Sprint 2

> Repositório: **2025-2A-T09-ES11-G03**
> Equipe (6 membros): **Davi, Luigi, Kaleb, Breno, Leandro, Maurício**
> Período: **Sprint 2**
> Artefatos concluídos nesta sprint:
> • **Contextualização e Especificação de Requisitos – v2**
> • **Modelagem Dimensional do DW – v2**
> • **Governança de Dados do Projeto – v1**
> • **Especificação dos Dashboards em Power BI – v2**

## Introdução

&emsp;&emsp;A Sprint 2 representou um marco de consolidação no andamento do projeto. Diferente da Sprint 1, que se caracterizou por um esforço mais exploratório e pela construção inicial de requisitos e alinhamentos, nesta etapa o time focou em **refinar, formalizar e padronizar** os artefatos centrais que sustentam a solução. O trabalho concentrou-se em atividades **documentais e conceituais**, sem linhas de código entregues ainda, mas com uma clara preocupação em preparar a base que permitirá a execução prática nas próximas fases.

&emsp;&emsp;Foram concluídas quatro entregas de grande importância: a **versão 2 da Contextualização e Especificação de Requisitos**, que trouxe critérios de aceitação mais detalhados; a **versão 2 da Modelagem Dimensional do Data Warehouse**, estruturada no dbdocs e alinhada com práticas de SCD e convenções de nomenclatura; a **versão 1 da Governança de Dados**, com papéis, responsabilidades e políticas mínimas de qualidade e segurança; e a **versão 2 da Especificação dos Dashboards em Power BI**, que garantiu rastreabilidade entre requisitos e visões analíticas.

&emsp;&emsp;No aspecto organizacional, buscou-se corrigir pontos levantados na avaliação da Sprint 1: houve **melhor distribuição das responsabilidades entre os membros**, clareza na **atribuição de tasks** e maior cuidado com a **rastreabilidade entre requisitos, modelagem e dashboards**. O resultado foi uma sprint mais cadenciada, com entregas distribuídas ao longo do tempo e não concentradas apenas no final.

### Papéis desempenhados

* **Davi** atuou como articulador central, liderando a modelagem no dbdocs, conduzindo a gestão evolutiva e colaborando diretamente em pontos críticos da governança de dados.
* **Luigi** e **Kaleb** trabalharam fortemente na modelagem dimensional, garantindo consistência nas dimensões e fatos, além de contribuírem na definição de convenções de nomenclatura e aspectos da governança.
* **Breno** ficou responsável pela revisão de requisitos, adicionando critérios de aceitação e revisitando os RF/RNF, além de contribuir na modelagem e apoiar a governança.
* **Maurício** concentrou esforços na governança, sendo peça-chave na elaboração da matriz RACI, políticas de qualidade e classificação de dados conforme a LGPD.
* **Leandro** desempenhou papel de apoio nos dashboards, colaborando na estruturação inicial de relatórios e medidas DAX, mas com dedicação mais pontual nesta sprint.

&emsp;&emsp;Essa configuração de papéis possibilitou que cada área fosse atendida com profundidade, garantindo equilíbrio entre **estrutura conceitual do DW, políticas de governança e usabilidade futura via dashboards**.

## 1. Backlog Revisado

### 1.1 Features (Épicos) com Prioridade e Dependências

| ID   | Épico                        | Descrição                                                                  | Prioridade | Dependências |
| ---- | ---------------------------- | -------------------------------------------------------------------------- | ---------- | ------------ |
| EP01 | **Requisitos v2**            | Revisão de RF/RNF com critérios de aceitação e testes vinculados.          | Alta       | —            |
| EP02 | **Modelagem Dimensional v2** | Consolidação dos DBMLs (fatos/dimensões), incluindo granularidade e SCD.   | Alta       | EP01         |
| EP03 | **Governança de Dados v1**   | Estrutura de papéis, políticas de qualidade e classificação conforme LGPD. | Alta       | EP01         |
| EP04 | **Dashboards Power BI v2**   | Especificação de relatórios, filtros, medidas DAX e rastreabilidade.       | Média      | EP01, EP02   |

### 1.2 User Stories com Critérios de Aceitação

**EP01 – Requisitos v2**

* **US01**: Como parceiro, quero RFs revisados em formato de user story.
  **CA**: RFs numerados (RF01..), cada um vinculado a testes e matriz RF↔RNF atualizada.

**EP02 – Modelagem Dimensional v2**

* **US02**: Como engenheiro de dados, quero fatos documentados com granularidade clara.
  **CA**: Fatos modelados no dbdocs, revisados por pares, consistentes com requisitos.
* **US03**: Como analista, quero dimensões com atributos/hierarquias padronizadas.
  **CA**: Dimensões com surrogate keys e hierarquias (ex.: Município → UF) registradas.

**EP03 – Governança v1**

* **US04**: Como organização, quero papéis de Data Owner, Steward e Custodian definidos.
  **CA**: Matriz RACI validada, organograma incluído, plano de classificação elaborado.

**EP04 – Dashboards v2**

* **US05**: Como executivo, quero dashboards com medidas DAX alinhadas aos RFs.
  **CA**: Documento com prints, lista de medidas, filtros e tabela RF↔dashboard.

### 1.3 Tasks por Épico (com responsáveis e esforço)

**EP01 – Requisitos v2**

| Task | Descrição                      | Resp. | Est. (h) | Status |
| ---- | ------------------------------ | ----- | -------- | ------ |
| T01  | Revisão dos RFs                | Breno | 4        | Done   |
| T02  | Ajuste de RNFs e critérios ISO | Luigi | 4        | Done   |

**EP02 – Modelagem Dimensional v2**

| Task | Descrição                      | Resp. | Est. (h) | Status |
| ---- | ------------------------------ | ----- | -------- | ------ |
| T03  | Modelagem fatos (DBML)         | Davi  | 6        | Done   |
| T04  | Modelagem dimensões (DBML)     | Kaleb | 6        | Done   |
| T05  | Ajuste convenções + SCD        | Luigi | 5        | Done   |
| T06  | Revisão integrada da modelagem | Breno | 5        | Done   |

**EP03 – Governança de Dados v1**

| Task | Descrição                     | Resp.    | Est. (h) | Status |
| ---- | ----------------------------- | -------- | -------- | ------ |
| T07  | Matriz RACI + papéis          | Maurício | 5        | Done   |
| T08  | Política de Qualidade         | Davi     | 5        | Done   |
| T09  | Classificação e LGPD          | Kaleb    | 4        | Done   |
| T10  | Catálogo inicial de metadados | Luigi    | 4        | Done   |

**EP04 – Dashboards v2**

| Task | Descrição                              | Resp.   | Est. (h) | Status |
| ---- | -------------------------------------- | ------- | -------- | ------ |
| T11  | Estruturação dos relatórios            | Leandro | 3        | Done   |
| T12  | Medidas DAX e filtros principais       | Leandro | 2        | Done   |
| T13  | Tabela de rastreabilidade RF↔dashboard | Leandro | 2        | Done   |

### Carga por pessoa

| Membro    | Est. (h) | Atuação principal                              |
| --------- | -------- | ---------------------------------------------- |
| Davi      | 11       | Modelagem + Governança + Gestão evolutiva      |
| Luigi     | 13       | Modelagem + Governança                         |
| Kaleb     | 10       | Modelagem + Governança                         |
| Breno     | 9        | Revisão de requisitos + Modelagem + Governança |
| Maurício  | 5        | Governança                                     |
| Leandro   | 7        | Dashboards (apoio pontual)                     |
| **Total** | **55h**  | —                                              |

> Nota: a carga horária estimada ficou em **\~55h**, consideravelmente abaixo da capacidade teórica de 150h. Isso reflete o caráter **documental** da sprint, sem desenvolvimento de código, mas com alto valor estratégico para o avanço do projeto.

## 2. Métricas da Sprint 2

* **Throughput**: 12/12 tasks concluídas (**100%**).
* **Cycle Time**: médio de 2 dias por task, sem gargalos críticos.
* **Burndown**: linear e estável, mostrando cadência constante, em contraste com o “big bang” da Sprint 1.

## 3. Planejamento da Sprint 3

1. Evoluir Governança (v2) com evidências práticas;
2. Implementar ETL inicial em ambiente de desenvolvimento;
3. Publicar dataset no Power BI com dashboards alimentados.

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

&emsp;&emsp;A Sprint 2 não trouxe código, mas consolidou os pilares do projeto. A equipe entregou documentação robusta, modelagem refinada, políticas de governança e dashboards alinhados às necessidades do parceiro.

&emsp;&emsp;Embora o esforço em horas tenha sido mais leve, o impacto estratégico foi elevado: agora há **base sólida e padronizada** para evoluir rumo à Sprint 3, que marcará a primeira entrega prática do pipeline ETL e a publicação de dashboards já conectados ao Data Warehouse.
