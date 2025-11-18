# Introdução

&emsp;&emsp;A gestão evolutiva do projeto, conduzida durante a Sprint 1, tem como objetivo garantir que o desenvolvimento da solução para o Comitê Estratégico Soja Brasil (CESB) ocorra de forma organizada, rastreável e alinhada aos objetivos estratégicos estabelecidos. Por meio da aplicação de práticas ágeis e de políticas de gestão de configuração, o presente documento consolida o backlog revisado, descrevendo as funcionalidades de alto nível, histórias de usuário e tarefas necessárias para a entrega do produto esperado.

&emsp;&emsp;Este registro busca fornecer uma visão clara das etapas já planejadas e priorizadas, permitindo o acompanhamento contínuo do progresso do time e a adaptação às necessidades do parceiro. A abordagem proposta foca na implementação de um sistema capaz de sanitizar, padronizar e visualizar dados de manejo de soja, garantindo segurança, desempenho e usabilidade, de modo a gerar valor real para o CESB e para os produtores participantes do Desafio Nacional de Máxima Produtividade de Soja.

## 1. Backlog

### 1.1 Features (Épicos)

| ID   | Feature (Épico)                 | Descrição                                                                                       |
| ---- | ------------------------------- | ----------------------------------------------------------------------------------------------- |
| EP01 | Sanitização de Dados            | Implementar processo automatizado para identificar e corrigir inconsistências na base de dados. |
| EP02 | Padronização de Campos de Texto | Padronizar campos de preenchimento livre para evitar erros de categorização.                    |
| EP03 | Dashboard Interativo            | Criar painel visual interativo para exploração dos dados com filtros e segmentações avançadas.  |
| EP04 | Segurança e Governança de Dados | Implementar controles de segurança, criptografia e conformidade com LGPD.                       |
| EP05 | Performance e Usabilidade       | Garantir tempo de resposta rápido e interface intuitiva para usuários não técnicos.             |

### 1.2 User Stories

**Feature EP01 — Sanitização de Dados**

* **US01:** Como coordenador técnico do CESB, quero identificar e corrigir automaticamente inconsistências nos dados de manejo para garantir a confiabilidade das informações.
* **US02:** Como analista de dados, quero validar os resultados da sanitização para assegurar que não haja perda de informações relevantes.

**Feature EP02 — Padronização de Campos de Texto**

* **US03:** Como analista de dados, quero padronizar automaticamente campos de texto de preenchimento livre para reduzir erros e melhorar análises.
* **US04:** Como consultor técnico, quero sugerir termos a serem incluídos na base de padronização.

**Feature EP03 — Dashboard Interativo**

* **US05:** Como diretor executivo, quero visualizar as informações de manejo em gráficos e tabelas interativas para extrair insights rapidamente.
* **US06:** Como consultor técnico parceiro, quero filtrar dados por região, safra e prática de manejo para identificar padrões replicáveis.

**Feature EP04 — Segurança e Governança de Dados**

* **US07:** Como gestor de dados, quero criptografar dados pessoais em repouso e em trânsito para garantir a conformidade com a LGPD.
* **US08:** Como gestor de dados, quero controlar o acesso por níveis de permissão para proteger informações sensíveis.

**Feature EP05 — Performance e Usabilidade**

* **US09:** Como usuário, quero que os dashboards carreguem em até 3 segundos para agilizar a tomada de decisão.
* **US10:** Como usuário final, quero que a interface seja intuitiva para que possa operar sem treinamento extenso.

### 1.3 Tasks

**EP01 — Sanitização de Dados**

* T01: Mapear principais inconsistências presentes na base histórica (16 safras).
* T02: Implementar rotina de detecção de inconsistências.
* T03: Criar módulo de correção automática ou semiautomática.
* T04: Validar sanitização com amostra real e feedback do CESB.

**EP02 — Padronização de Campos de Texto**

* T05: Criar dicionário de termos padronizados (produtos, máquinas, práticas de manejo).
* T06: Implementar rotina de normalização de texto.
* T07: Integrar rotina de padronização com sanitização.

**EP03 — Dashboard Interativo**

* T08: Definir layout e componentes principais do dashboard.
* T09: Implementar gráficos de produção por safra e região.
* T10: Adicionar filtros dinâmicos e segmentações.
* T11: Criar exportação de relatórios.

**EP04 — Segurança e Governança de Dados**

* T12: Implementar criptografia em repouso e em trânsito.
* T13: Criar política de permissões de acesso.
* T14: Validar conformidade LGPD.

**EP05 — Performance e Usabilidade**

* T15: Otimizar consultas ao banco de dados.
* T16: Ajustar carregamento assíncrono no dashboard.
* T17: Realizar testes de usabilidade com stakeholders.

## 2. Métricas da Sprint 1

Nesta seção são apresentadas as medições de desempenho da Sprint 1, considerando **Throughput**, **Cycle Time** e o **Burndown Chart**.

### 2.1 Throughput

O throughput da sprint foi de **14 tasks concluídas**, representando **100%** das entregas planejadas.
Todas as tasks foram finalizadas no último dia da sprint, garantindo a entrega integral do backlog previsto.

![Throughput](../images/sprint1_throughput.png)

### 2.2 Cycle Time

O **tempo médio** entre o início e a conclusão de cada task foi de **1,64 dias**.
O menor ciclo registrado foi de 1 dia e o maior de 2 dias, o que reflete um ritmo concentrado de execução próximo à data de entrega.

**Principais fatores que influenciaram o Cycle Time:**

* Execução paralela de diversas tarefas nos últimos dias da sprint;
* Acúmulo de entregas para revisão e finalização no mesmo período;
* Priorização de atividades de preparação e alinhamento antes da implementação efetiva.

### 2.3 Burndown Chart

O burndown chart demonstra que o volume de tarefas permaneceu constante durante quase toda a sprint, com a redução total ocorrendo no último dia.
Isso indica um padrão de **"big bang delivery"**, onde as entregas são concentradas no final do ciclo.

![Burndown Chart](../images/sprint1_burndown_chart.png)

**Interpretação:**

* O backlog foi completamente entregue, mas a concentração de finalizações no último dia aumenta riscos de gargalos e imprevistos.
* Para as próximas sprints, recomenda-se distribuir a conclusão das tarefas ao longo do ciclo, permitindo maior visibilidade de progresso e mitigando riscos.
* Apesar da concentração, todas as metas estabelecidas foram atingidas dentro do prazo.

## 3. Planejamento da Sprint 2

&emsp;&emsp;A Sprint 2 foi planejada para dar continuidade à evolução do projeto, incorporando as práticas e aprendizados obtidos na Sprint 1. O foco está na consolidação da modelagem de dados, documentação técnica e implementação de processos essenciais para garantir a qualidade e consistência do Data Warehouse, bem como a entrega de dashboards iniciais para análise.

### 3.1 Objetivos da Sprint 2

* Consolidar a modelagem de dados, incluindo tabelas de fato e dimensão;
* Criar e documentar as regras e scripts ETL, garantindo padronização e rastreabilidade;
* Implementar transformações de dados, assegurando consistência e integridade;
* Desenvolver dashboards iniciais no Power BI para visualização e análise;
* Garantir a governança de dados e o atendimento aos requisitos funcionais e não funcionais.

### 3.2 User Stories Selecionadas

| ID   | User Story                                                                                  |
| ---- | ------------------------------------------------------------------------------------------- |
| US01 | Criar e documentar tabelas de fato com nomes, granularidade e medidas consistentes.         |
| US02 | Criar e documentar tabelas de dimensão com atributos, hierarquias e regras de nomenclatura. |
| US03 | Elaborar mapeamento de dados (campos fonte, campos DW, transformações).                     |
| US04 | Validar a integridade dos mapeamentos.                                                      |
| US05 | Implementar transformações ETL (limpeza, joins, padronizações).                             |
| US06 | Documentar regras e scripts ETL.                                                            |
| US07 | Criar dashboards iniciais no Power BI (layout, visuais, filtros).                           |
| US08 | Documentar justificativas de visuais e medidas DAX.                                         |
| US09 | Criar documento de governança de dados (papéis, políticas, segurança, ciclo de vida).       |
| US10 | Consolidar requisitos funcionais e não funcionais.                                          |

### 3.3 Tasks Planejadas por Story

**US01 — Tabelas de fato**

* Criar documento Tabelas de Fato (nomes, granularidade, medidas).

**US02 — Tabelas de dimensão**

* Criar documento Tabelas de Dimensão (atributos, hierarquias).
* Garantir consistência de nomenclaturas nas dimensões.

**US03 — Mapeamento de dados**

* Elaborar Data Mapping (campos fonte, campos DW, transformações).

**US04 — Validação de mapeamentos**

* Validar integridade dos mapeamentos.

**US05 — Transformações ETL**

* Implementar transformações ETL (limpeza, joins, padronizações).

**US06 — Documentação ETL**

* Documentar regras e scripts ETL.

**US07 — Dashboards iniciais**

* Criar dashboards iniciais no Power BI (layout, visuais, filtros).

**US08 — Justificativas de DAX**

* Documentar justificativa de visuais e medidas DAX.

**US09 — Governança de dados**

* Criar documento Governança de Dados (papéis, políticas, segurança, ciclo de vida).

**US10 — Requisitos**

* Consolidar requisitos funcionais e não funcionais.

### 3.4 Critérios de Pronto (Definition of Done)

* Documentos técnicos revisados e aprovados;
* Scripts e rotinas ETL testados e validados;
* Dashboards funcionais publicados em ambiente de homologação;
* Governança de dados documentada e validada;
* Aprovação final do Product Owner.

### 3.5 Quadro Kanban

&emsp;&emsp;O controle das tarefas será feito no **Trello**, com monitoramento contínuo do status das tasks: https://trello.com/b/xpBlhOzN/sprint-2


##  4. Conformidade com os Critérios do Escritório de Projetos

&emsp;&emsp;O grupo está seguindo as diretrizes estabelecidas pelo Escritório de Projetos, garantindo que a organização dos arquivos e a padronização da documentação estejam de acordo com as boas práticas definidas. Para isso, foram adotadas as seguintes medidas:

- A pasta de documentação foi nomeada como docs, conforme a convenção oficial.

- A pasta destinada a imagens e outros recursos visuais foi nomeada como assets, seguindo o padrão estabelecido.

- O arquivo README.md foi elaborado de acordo com o modelo definido pelo Escritório de Projetos, contendo as seções obrigatórias, formato visual padronizado e instruções claras sobre o projeto.

&emsp;&emsp;Essas medidas garantem facilidade de navegação, manutenção e colaboração no repositório, além de assegurar que qualquer membro ou avaliador do projeto possa compreender rapidamente sua estrutura e propósito.

| Critério do Escritório de Projetos       | Status       | Observações                                     |
|-------------------------------------------|--------------|-------------------------------------------------|
| Pasta de documentação nomeada `docs`      | ✅ Atendido  | Estrutura criada e organizada                   |
| Pasta de imagens nomeada `assets`         | ✅ Atendido  | Contém todos os recursos visuais do projeto     |
| `README.md` conforme padrão oficial       | ✅ Atendido  | Inclui descrição, objetivos, instruções e créditos |

## 5. Políticas de Gestão de Configuração

&emsp;&emsp;O projeto segue as políticas mínimas de gestão de configuração estabelecidas para o módulo, garantindo rastreabilidade, controle e padronização no desenvolvimento e manutenção dos artefatos.

| Política de Gestão de Configuração                                         | Aplicação no Projeto                                                                                 | Evidências |
|-----------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|------------|
| **Controle de versões dos documentos** (Git, pull requests revisadas)      | Uso do GitHub como repositório oficial, com versionamento contínuo e revisões antes de merges.       | [Exemplo de Pull Request](https://github.com/Inteli-College/2025-2A-T09-ES11-G03/pull/1) |
| **Registro de mudanças com histórico e justificativa**                      | Todas as alterações são registradas via commits descritivos, documentando motivo e escopo da mudança.| [Histórico de Commits](https://github.com/Inteli-College/2025-2A-T09-ES11-G03/compare/main...develop) |
| **Padronização de nomenclaturas, pastas e convenções do repositório**        | Pastas nomeadas `docs` (documentação) e `assets` (imagens), seguindo padrão do Escritório de Projetos.| [Estrutura do Repositório](link_para_repositorio) |
| **Uso de tags ou releases para marcos importantes**                         | Criação de tags no GitHub para identificar entregas e versões estáveis do projeto.                   | [Lista de Tags](link_para_tags) |
