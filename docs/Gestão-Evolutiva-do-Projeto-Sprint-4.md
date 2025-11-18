# Gestão Evolutiva do Projeto — Sprint 4

Repositório: **2025-2A-T09-ES11-G03** 

Equipe (6 membros): **Davi, Luigi, Kaleb, Breno, Leandro, Maurício**

Período: **Sprint 4**

Artefatos concluídos nesta sprint:

  * **Pipeline ETL - Versão 2**
  * **Gestão Evolutiva do Projeto**
  * **Dashboards - Versão 1**

## Introdução

### Papéis desempenhados

## 1. Backlog Revisado

### 1.1 Features (Épicos) com Prioridade e Dependências

| ID   | Épico                        | Descrição                                                                  | Prioridade | Dependências |
| ---- | ---------------------------- | -------------------------------------------------------------------------- | ---------- | ------------ |
| EP01 | **Pipeline ETL - versão 2**            | Criação da Pipeline do ETL - versão 2          | Alta       | —            |
| EP02 | **Dashboards - versão 1** |  Testes de usabilidade a partir de um plano de tarefas realistas e documentar os resultados com base nos Dashboards.   | Alta       | -         |
| EP03 | **Gestão Evolutiva do Projeto**   | Estrutura de papéis, políticas de qualidade e classificação conforme LGPD versão 2. | Alta       | -         |

### 1.2 User Stories com Critérios de Aceitação

**EP01 – Pipeline ETL v2**

* **US01**: Como engenheiro de dados, quero ver o fluxo e pipeline de dados na versão final - camadas bronze, prata e ouro.
  **CA**: O pipeline deve extrair dados de pelo menos uma fonte definida.
  **CA**: O processo de transformação deve estar documentado em todos os níveis de camadas.
  **CA**: Os dados carregados devem estar acessíveis em um repositório único.
  **CA**: Deve haver logs básicos de execução (sucesso/erro).

* **US02**: Como analista, quero que os dados sejam normalizados no pipeline para reduzir inconsistências.
  **CA**: Dados duplicados eliminados.
  **CA**: Valores nulos tratados de forma padronizada.
  **CA**: Estrutura de schema validada antes do carregamento.
  **CA**: Scripts especializados de acordo com cada tabela.

**EP02 – Dashboards**

* **US03**: Como gestor do projeto, quero um dashboard com métricas-chave para que eu consiga acompanhar o progresso e desempenho do projeto de forma rápida
  **CA**: Dashboard apresenta as principais métricas do projeto.
  **CA**: Dashboard é acessível a todos os stakeholders autorizados.
  **CA**: Dados exibidos estão atualizados automaticamente com a frequência definida.

* **US04**:Como membro da equipe quero dashboards que possam ser personalizados para que cada usuário visualize as informações mais relevantes para suas funções
  **CA**: Usuários podem escolher quais métricas ou gráficos exibir.
  **CA**: Configurações de personalização são salvas por usuário.
  **CA**: Layout e visualização são responsivos, intuitivos e com recursos de acessibilidade.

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

**EP01 – Pipeline ETL v2** 

| Task | Descrição                      | Resp. | Est. (h) | Status |
| ---- | ------------------------------ | ----- | -------- | ------ |
| T01  | Comecar o CI do test containers | Kaleb | 0,25 | Done |
| T02  | Integração Contínua CI Pipeline V2 | Breno | 2 | Done |
| T03  | Terminar o Test Container | Kaleb | 1 | Done |
| T04  | Finalizar as querys da Camada Ouro | Kaleb | 1 | Done |
| T05  | Comecar a camada ouro | Kaleb | 0,5 | Done |
| T06  | Caos Engineering | Breno | 1,5 | Done |
| T07  | Módulo de Processamento Pipeline V2 | Davi | 1,5 | Done |
| T08  | Views da tabela fatos | Kaleb | 1 | Done |
| T09  | Implementação de Report com Base nos Cubos de Dados | Breno | 1 | Done |
| T10  | Fazer os scripts de dimensao | Kaleb | 1 | Done |
| T11  | Objetivo Pipeline V2 | Luigi | 0,5 | Done |
| T12  | Escopo Pipeline V2                | Luigi | 0,5        | Done   |
| T13  | Python-record e Feature-Flag | Luigi | 1,5 | Done   |
| T14  | Análise de possível ajuste na Orquestração do ETL | Luigi | 2        | Done   |
| T15  | Observabilidade Pipeline V2 | Luigi | 2        | Done   |
| T16  | Testes Automatizados Pipeline V2 | Luigi | 1        | Done   |
| T17  | Atualizar objetivo ETL | Luigi | 0,5        | Done   |
| T18  | Atualizar Escopo | Luigi | 0,5        | Done   |

**EP02 – Dashboards**

| Task | Descrição                      | Resp. | Est. (h) | Status |
| ---- | ------------------------------ | ----- | -------- | ------ |
| T19  | Montar e documentar os testes de usabilidade | Breno | 2        | Done   |
| T20  | Teste de usabilidade        | Luigi |  1,5       | Done   |

**EP03 – Gestão Evoluiva do Projeto**

| Task | Descrição                     | Resp.    | Est. (h) | Status |
| ---- | ----------------------------- | -------- | -------- | ------ |
| T21  | Planning Parte 1 | Todos | 1 | Done |
| T22  | Planning Parte 2 | Todos | 0,5        | Done   |
| T23  | Políticas de Gestão de Configuração | Luigi | 0,5        | Done   |
| T24  | Backlog Revisado          | Luigi | 0,5        | Done   |
| T25  | Métricas da Sprint 4          | Luigi | 0,5        | Done   |
| T26  | Conformidade com os Critérios do Escritório de Projetos | Luigi + Mauricio | 1        | Done   |
| T27  | Planejamento Sprint 4 | Luigi | 1       | Done   |
| T28  | Ajustes Backlog Revisado | Mauricio | 0,5        | Done   |
| T29  | Carga por pessoa | Mauricio | 1        | Done   |
| T30  | Metricas da Sprint 5 | Mauricio | 1,5        | Done   |
| T31  | Planejamento Sprint 4 | Luigi | 1 | Done   |

### Carga por pessoa

| Task | Descrição | Resp. |
|-|-|-|
|Kaleb|4,75|Desenvolvimento técnico (ETL – CI)|
|Breno|6,5|CI, Engenharia de Resiliência (Chaos Engineering) e Usabilidade|
|Davi|1,5|Desenvolvimento técnico (módulo de processamento do Pipeline V2)|
|Luigi|11|Arquitetura e Governança do ETL, Observabilidade, Testes e Gestão de Projeto|
|Mauricio|3|Gestão de Projeto e Backlog (carga, ajustes, métricas)|
|Todos|1,5|Planejamento coletivo (Planning Parte 1 e 2)|

## 2. Métricas da Sprint 4

  * Throughput: 31/31 tasks concluídas (100%) - 31 tasks / 10 dias uteis = 3,1 tasks por dia

  * Cycle Time: 10 dias uteis / 31 tasks = 0,32 dias por task

  * Burndown: começou acima da linha estimada e apresentou períodos de estagnação (ex.: Sep 19–21, Sep 24–25), seguidos de quedas abruptas (Sep 27–28). - O time conseguiu terminar todas as tarefas no prazo, mas com entregas concentradas mais no fim da sprint, indicando possível acúmulo de esforço ou validações/travamentos no meio.

<div align="center">
  <sub>Burndown</sub>
  <img src="../images/burndown-s4.png" alt="f" width="100%">
  <sup>Fonte: Elaborado pelos autores</sup>
</div>

## 3. Planejamento da Sprint 5

1. **Gestão evolutiva do projeto**

  * Features (Épicos): revisar e atualizar a lista completa de funcionalidades de alto nível do sistema; incluir novas features identificadas durante o planejamento ou descobertas de requisitos.
  * User Stories: alinhar as histórias de usuário às features, refinando detalhes, priorizando e garantindo que estejam prontas para execução.
  * Tasks: detalhar tarefas técnicas e de negócio associadas a cada user story, definindo responsáveis e critérios de conclusão.
  * Formato sugerido: organizar informações em tabelas ou listas, subdivididas por feature, incluindo status (pendente, em andamento, concluída) e responsáveis atribuídos.
  Throughput: medir o número de user stories ou tasks concluídas durante a sprint;
  * Calcular o tempo médio entre o início e a conclusão de cada user story;
  * Elaborar gráfico de evolução da sprint mostrando tarefas realizadas por dia;
  * Utilizar gráficos ou tabelas para visualizar os resultados; interpretar fatores que influenciaram os tempos; indicar se alguma meta foi descumprida e justificar o motivo.
  * Revisão dos objetivos do projeto: relembrar os objetivos e entregáveis planejados;
  * Avaliar como o grupo atende aos critérios definidos pelo Escritório de Projetos;
  * Controle de versões: uso de Git, revisão de pull requests.

2. **Análise Financeira do Projeto**

  * Objetivo da solução: apresentar de forma clara o propósito central do projeto;
  * Problemas resolvidos: destacar os principais desafios que a solução pretende mitigar;
  * Benefícios esperados: ganhos financeiros e operacionais, como aumento de eficiência, redução de custos ou melhor tomada de decisão;
  * Síntese dos custos e retorno estimado: visão geral dos investimentos necessários e do retorno projetado.
  * Arquitetura da solução: breve descrição das camadas do Data Warehouse;
  * Redução de tempo para geração de relatórios;
  * Riscos potenciais: dependência de fontes externas, resistência de usuários, falhas de integração.

3. **Documentação Técnica do Projeto**

  * Descrever o passo a passo para clonar o repositório em ambiente local;
  * Garantir que qualquer desenvolvedor consiga acessar o código-fonte;
  * Incluir instruções básicas de navegação no repositório após o clone;
  * Indicar a linguagem e versão suportada;
  * Explicar como instalar bibliotecas, pacotes ou frameworks necessários;
  * Orientar a criação de ambiente isolado
  * Especificar como instalar e configurar o banco de dados alvo;
  * Documentar scripts de criação de tabelas e schemas.

4. **Dashboards - versão 2**

  * Especificar quais cubos foram utilizados, organizados por tema, métrica ou área de negócio;
  * Definir as medidas e dimensões aplicadas em cada visualização;
  * Explicar como os relacionamentos entre fatos e dimensões foram manipulados no modelo analítico;
  * Elaborar um plano de tarefas baseado nos reports construídos sobre os cubos de dados;
  * Simular interações reais de usuários explorando funcionalidades de análise;
  * Realizar os testes definidos no plano, interagindo diretamente com os reports;
  * Avaliar a precisão dos dados apresentados em diferentes cenários;
  * Verificar clareza e coerência visual das representações gráficas;
  * Avaliar organização lógica e disposição das visualizações.

## 4. Conformidade

* Todos os Commits contem descrições bem feitas;
* Todos os PR são revisados por outro membro;
* Estrutura de pastas padronizada (`docs/`, `dbdocs/`, `dashboards/`);
* Rastreabilidade clara (RFs → Modelagem → Dashboards);
* Planejamento de releases com tags a partir da próxima sprint.

## 5. Políticas de Gestão de Configuração

* Fluxo simplificado de branches (`main`, `develop`, `feature/*`);
* PRs revisadas e branch protection;
* Templates de PR e Issues aplicados;
* Commits convencionais (*Conventional Commits*).

## 6. Conclusão

A Sprint 4 representou um avanço significativo para o projeto, consolidando entregas técnicas e de gestão que sustentam o progresso das próximas etapas. Os três principais artefatos planejados foram concluídos com sucesso: Pipeline ETL v2, Dashboards v1 e Gestão Evolutiva do Projeto, atendendo aos critérios de aceitação definidos no backlog revisado.

Do ponto de vista quantitativo, as métricas demonstram um bom desempenho da equipe. O throughput médio de 3,1 tasks por dia e o cycle time de 0,32 dias por task refletem a boa divisão das atividades e a efetividade no cumprimento das entregas. O burndown chart indicou momentos de estagnação seguidos de quedas rápidas, sinalizando que parte do trabalho ficou concentrada no final da sprint. Apesar disso, todas as tasks foram concluídas dentro do prazo estabelecido.

Qualitativamente, observa-se que os papéis estiveram bem distribuídos: Luigi liderou esforços de arquitetura e governança; Breno e Kaleb concentraram-se no desenvolvimento do pipeline e integrações; Maurício ficou responsável pela gestão e métricas; Davi contribuiu no processamento técnico do ETL; e houve também participação coletiva no planejamento. A ausência de entregas atribuídas a Leandro será considerada no planejamento da próxima sprint para garantir equilíbrio de carga entre os membros.

Com base nos resultados, pode-se afirmar que a equipe alcançou os objetivos traçados para esta sprint, tanto em termos de entregáveis técnicos quanto de práticas de gestão. A preparação da Sprint 5 agora se concentra em expandir os dashboards, refinar o backlog e avançar na documentação técnica, assegurando que a base construída até aqui continue evoluindo de forma estruturada e alinhada aos critérios do Escritório de Projetos.

&emsp;&emsp;

