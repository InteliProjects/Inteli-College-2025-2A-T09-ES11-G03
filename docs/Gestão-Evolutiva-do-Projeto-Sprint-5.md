# Gestão Evolutiva do Projeto — Sprint 5

Repositório: **2025-2A-T09-ES11-G03** 

Equipe (6 membros): **Davi, Luigi, Kaleb, Breno, Leandro, Maurício**

Período: **Sprint 5**

Artefatos concluídos nesta sprint:

  * **Gestão Evolutiva do Projeto**
  * **Dashboards - Versão 2**
  * **Documentação técnica do projeto**
  * **Análise financeira do projeto**

## Introdução

### Papéis desempenhados

| Papel | Integrante | Responsabilidades |
|-------|-------------|-------------------|
| Product Owner | Kaleb / Breno | Definir prioridades, validar entregas e alinhar backlog com o parceiro. |
| Scrum Master | Luigi | Facilitar cerimônias e garantir remoção de impedimentos. |
| Desenvolvedor Dashboard | Leandro | Implementar APIs, serviços Flask e integrações com banco de dados. |
| Data Engineer | Davi | Construir pipelines de dados, ETL e modelagem analítica. |

## 1. Backlog Revisado

### 1.1 Features (Épicos) com Prioridade e Dependências

| ID   | Épico                        | Descrição                                                                  | Prioridade | Dependências |
| ---- | ---------------------------- | -------------------------------------------------------------------------- | ---------- | ------------ |
| EP01 | **Documentação Técnica do Projeto**            | Criação e documentação técnica do projeto incluindo manual para o parceiro, passos para o deploy da solução em ambiente externo de forma que outro desenvolvedor consiga replicar a aplicação sem dependências externas ou conhecimento prévio do projeto.       | Alta       | Independente            |
| EP02 | **Dashboards - versão 2** |  Testes de usabilidade a partir de um plano de tarefas realistas e documentar os resultados com base nos Dashboards e elementos necessários para a implementação final dos reports no Power BI, agora conectados diretamente aos cubos de dados derivados do repositório analítico.   | Alta       | Depende do EP01         |
| EP03 | **Gestão Evolutiva do Projeto**   | Estrutura de papéis, políticas de qualidade e classificação conforme LGPD versão 2. | Alta       | Independente         |
| EP04 | **Análise financeira do projeto**   | Elaborar uma análise financeira precisa e detalhada do projeto de implantação, processamento, arquitetura e construção do Data Warehouse conectado à Dashboards análiticos.       | Depende do EP02         |

### 1.5 Dependências entre Épicos

- EP01 → EP02 (documentação e firmação dos conceitos, visualizações e ideias antes dos dashboards)
- EP02 → EP04 (dashboards alimentam análise financeira e tomada de decisões)
- EP03 é independente, sem dependência direta.

**Ordem global de entrega:** EP01 → EP02 → EP04 → EP03

### 1.3 User Stories com Critérios de Aceitação

#### EP01 – Documentação Técnica do Projeto
- **US01.01**: Como desenvolvedor parceiro da CESB, quero seguir um guia de deploy para reproduzir o ambiente, para conseguir subir o sistema sem suporte da equipe de criação e desenvolvimento.
  - **Critérios de Aceitação:**
    - O manual inclui etapas de instalação e variáveis de ambiente.
    - A replicação deve ocorrer em até 1 hora.
    - Senhas e tokens não são expostos.

#### EP02 – Dashboards v2
- **US02.01**: Como analista da CESB, quero acessar dashboards interativos conectados ao cubo analítico, para visualizar KPIs de desempenho em tempo real.
  - **Critérios de Aceitação:**
    - O dashboard responde em < 2s para consultas simples.
    - Dados são atualizados automaticamente via pipeline.
    - Interface validada com 3 usuários de teste.

#### EP03 – Gestão Evolutiva
- **US03.01**: Como gestor de projeto da CESB, quero definir papéis e políticas de qualidade, para manter padronização e governança.
  - **Critérios de Aceitação:**
    - Papéis definidos em documentação.
    - Políticas de revisão de código implementadas (linting, PR obrigatório).

#### EP04 – Análise Financeira
- **US04.01**: Como stakeholder da CESB, quero visualizar o custo-benefício da solução, para entender o ROI do projeto.
  - **Critérios de Aceitação:**
    - Planilha com custos de infraestrutura e mão de obra.
    - Relatório de análise financeira integrado ao dashboard.

### 1.4 Tasks por Épico (com responsáveis e esforço)

**EP01 – Documentação Técnica do Projeto** 

| Task | Descrição                      | Resp. | Est. (h) | Status |
| ---- | ------------------------------ | ----- | -------- | ------ |
| T01  | Informações de Instalação, configuração e deploy | Kaleb | 2 | Done |

**EP02 – Dashboards V2**

| Task | Descrição                      | Resp. | Est. (h) | Status |
| ---- | ------------------------------ | ----- | -------- | ------ |
| T02  | Montar e documentar os testes de usabilidade | Breno | 2 | Done |
| T03  | Implementação de Reports com Base nos Cubos de Dados | Davi | 2 | Done |
| T04  | Plano de Tarefas para Testes de Usabilidade | Davi | 1 | Done |
| T05  | Execução e Validação das Tarefas | Leandro | 2 | Done |
| T06  | Avaliação da Qualidade Técnica e Funcional dos Reports | Leandro | 1 | Done |

**EP03 – Gestão Evoluiva do Projeto**

| Task | Descrição                     | Resp.    | Est. (h) | Status |
| ---- | ----------------------------- | -------- | -------- | ------ |
| T07  | Planning Parte 1 | Todos | 1 | Done |
| T08  | Backlog revisado | Luigi Otávio | 1.5 | Done |
| T09  | Política de Gestão | Luigi Otávio | 1.5 | Done |
| T10  | Retrospectiva Sprint 5 | Luigi Otávio / Mauricio | 2 | Done |
| T11  | Métricas Sprint 5 | Luigi Otávio | 1 | Done |
| T12  | Conformidade com os Critérios do EP (docs) | Mauricio | 0.5 | Done |
| T13  | Correções do EP | Kaleb | 1 | Done |
| T14  | Tasks por Épico | Mauricio | 1 | Done |
| T15  | Análise das Metricas da Sprint 5 | Mauricio | 1.5 | Done |
| T16  | Correções de Politica de Gestão | Mauricio | 0.5 | Done |

**EP04 – Análise Financeira do Projeto**

| Task | Descrição                     | Resp.    | Est. (h) | Status |
| ---- | ----------------------------- | -------- | -------- | ------ |
| T17  | Resumo Executivo | Luigi Otávio | 2 | Done |
| T18  | Descrição Técnica do Projeto | Breno | 1.5 | Done |
| T19  | Estimativa de Custos | Breno | 1.5 | Done |
| T20  | Projeção de Benefícios Financeiros | Kaleb | 2 | Done |
| T21  | Indicadores Financeiros | Kaleb | 1.5 | Done |
| T22  | Análise de Riscos e Premissas | Breno | 2 | Done |
| T23  | Síntese dos Custos e Retorno Estimado | Luigi Otávio | 2 | Done |
| T24  | Projeção de Benefícios Financeiros | Luigi Otávio | 1.5 | Done |
| T25  | Indicadores Financeiros | Luigi Otávio | 1.5 | Done |

**Outros**

| Task | Descrição                     | Resp.    | Est. (h) | Status |
| ---- | ----------------------------- | -------- | -------- | ------ |
| T26  | Escolha de algoritmos pra transformação por grafema | Davi | 1.5 | Done |
| T27  | Escolha de algoritmos para transformação por fonema | Davi | 1.5 | Done |
| T28  | Implementação do interceptador na camada silver da pipeline ETL | Davi | 2 | Done |
| T29  | Slides / Apresentação | Kaleb / Davi | 1 | Done |

### Carga por pessoa

| Integrante | Total de horas | Principais responsabilidades |
|-------------|----------------|-------------------------------|
| Luigi Otávio Neves Macedo | 14 | Analise Financeira / Gestão Evolutiva |
| Davi Ferreira Arantes  | 9 | ETL / Dashboards / Apresentação |
| Breno | 8 | Análise Financeira / Dashboards |
| Kaleb Isaias Souza de Carvalho | 8.5 | Documentação Técnica / Conformidade EP / Análise Financeira / Slides|
| Leandro | 4 | Dashboards |
| Mauricio Trapnell Felicissimo | 6.5 | Gestão Evolutiva |


## 2. Métricas da Sprint 5

* Período da sprint: 29 de setembro a 10 de outubro
* Duração: 10 dias úteis (sem fins de semana)
* Eixo azul: Actual remaining effort (esforço real restante)
* Eixo vermelho: Estimated remaining effort (planejado)

<img src="../images/s5-burndown.png" alt="f" width="50%"><br>

Throughput: 
* 30/30 tasks concluídas (100%) – 30 tasks / 10 dias úteis = 3 tasks por dia

Cycle Time:
* Usando Little’s Law (CT = WIP / Throughput):
* WIP médio estimado ≈ 8 tasks / 3 tasks por dia = 2,67 dias por task

Burndown:
* O burndown começou alinhado à linha estimada, mas apresentou períodos de estagnação entre Oct 1–5, seguidos de quedas abruptas nos dias Oct 6–7 e Oct 9, quando o time finalizou a maior parte das tarefas.
* O time conseguiu terminar todas as tarefas antes do prazo, porém com entregas concentradas no final da sprint — o que indica acúmulo de WIP e possíveis bloqueios/revisões no meio do ciclo.

## 3. Retrospectiva da Sprint 5
No começo do projeto definimos os seguintes objetivos:
* Centralizar em um Data Warehouse todos os dados provenientes dos participantes do Desafio Nacional de Máxima Produtividade de Soja.
* Padronizar e consolidar as informações, garantindo consistência e qualidade dos dados.
* Disponibilizar dashboards e relatórios interativos no Power BI para apoiar análises estratégicas.
* Otimizar a tomada de decisão dos membros do comitê com base em evidências concretas.

O grupo atingiu com sucesso todos os objetivos estabelecidos no início do projeto. Conseguimos centralizar em um Data Warehouse todos os dados provenientes dos participantes do Desafio Nacional de Máxima Produtividade de Soja, criando uma base única e estruturada para análises integradas.

Desenvolvemos uma pipeline completa de ETL, organizada nas camadas Bronze, Prata e Ouro, que realiza automaticamente todo o processo, desde a coleta e extração das informações brutas, passando pela transformação e padronização dos dados, até a carga final no Data Warehouse. Essa arquitetura garantiu consistência, qualidade e rastreabilidade em cada etapa do fluxo de dados.

Com os dados já consolidados, elaboramos um dashboard interativo no Power BI, que reúne indicadores estratégicos e permite a análise detalhada dos resultados de produtividade. Essa ferramenta tornou possível a visualização intuitiva e dinâmica das informações, apoiando a tomada de decisão baseada em evidências concretas pelos membros do comitê.

Em resumo, o grupo conseguiu entregar uma solução completa, automatizada e confiável, cumprindo plenamente todos os objetivos definidos — desde a integração e padronização dos dados até a disponibilização de insights estratégicos para o comitê.

## 4. Conformidade

Na Sprint passada recebemos o feedback de que o nosso projeto faltava o seguinte:
1. Um sumário com todos os arquivos .md
2. Readme sem referências
3. Logo do inteli quebrada
4. Não consta informações de instalação e configuração de ambiente produtivo

O grupo se juntou para atacar esses problemas, e cumprir todos os requisitos de conformidade do escritorio de projetos.

Segue algumas evidências dessas correções: <br>
<img src="../images/logo-consertada.png" alt="f" width="30%"><br>
<img src="../images/sumarios-md.png" alt="f" width="30%"><br>
<img src="../images/instrucoes-config.png" alt="f" width="50%"><br>

Críamos um sumário com todos os arquivos .md, incluímos as referências no readme, consertamos a logo do Inteli e adicionamos uma seção com informações de instalação e confuiguração do ambiente produtivo:

Com isso, podemos concluir que estamos 100% alinhados com o escritorio de projetos, e cumprimos todos os requisitos.

* Todos os Commits contem descrições bem feitas;
* Todos os PR são revisados por outro membro;
* Estrutura de pastas padronizada (`docs/`, `dbdocs/`, `dashboards/`);
* Rastreabilidade clara (RFs → Modelagem → Dashboards);
* Planejamento de releases com tags a partir da próxima sprint;
* Sumário com todos os arquivos .md;
* Informações de instalação e confuiguração do ambiente produtivo.

## 5. Políticas de Gestão de Configuração

* Fluxo simplificado de branches (`main`, `develop`, `feature/*`);
* PRs revisadas e branch protection;
* Templates de PR e Issues aplicados;
* Commits convencionais (*Conventional Commits*).

