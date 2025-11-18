# Objetivo

Estabelecer a arquitetura de referência do pipeline de dados do ecossistema CESB, descrevendo suas visões de negócio, informação, computacional, engenharia e tecnologia, de forma a garantir ingestão, transformação e carga de dados com rastreabilidade, qualidade, observabilidade, segurança e alinhamento às necessidades de negócio, operação e compliance. Nesta Sprint 4, o objetivo foi expandido para contemplar a implementação e validação do workflow de Integração Contínua (CI), a execução local dos workflows utilizando Act, a realização de testes de integração entre módulos e serviços externos como MinIO e ClickHouse, a entrega da camada ouro do ETL (etapa final da pipeline), além da correção e refino do fluxo principal do ETL e a implantação de observabilidade com Prometheus e Grafana.

# Escopo

O projeto abrange o desenvolvimento de um módulo ETL em Python estruturado em arquitetura em camadas, a instalação e configuração de um orquestrador de DAGs (como Prefect, Apache Airflow ou n8n) e a implementação de um pipeline de Integração Contínua (CI) para automação de testes, análise de qualidade e verificação de código. Também contempla a adoção de mecanismos de observabilidade, com coleta de métricas, logs e traces por meio de Prometheus e visualização com Grafana, além da produção de documentação arquitetural baseada nas visões estabelecidas pela norma ISO/IEC 10746 e da modelagem UML dos principais componentes e fluxos do sistema. O escopo inclui ainda a aplicação de boas práticas de codificação, versionamento e manutenibilidade, garantindo consistência e qualidade no ciclo de desenvolvimento. Importante destacar que este projeto não contempla Deploy Contínuo (CD), sendo a liberação para ambientes superiores realizada manualmente após aprovação no pipeline de CI. Na Sprint 4, o escopo foi ampliado para incluir a configuração e validação do CI, testes locais com Act, testes de integração completos, entrega da camada ouro do ETL, correção do ETL flow e implantação da observabilidade da pipeline com Prometheus e Grafana.
- Implementação da camada ouro do ETL.
- Correção do ETL flow.
- Observabilidade da pipeline com Prometheus e Grafana.

# Testes

A aplicação conta com uma cobertura de testes automatizados e unitários implementados com o framework `Pytest`, garantindo a confiabilidade no Pipeline ETL.

## Tipos de testes implementados

**Testes Unitários**

Validam funções isoladas, como as transformações em transform.py (clean_data, normalize_strings, mark_invalid_records), assegurando que a entrada e saída estejam de acordo com o esperado. O objetivo principal dos testes unitários no nosso contexto, é nada mais ser uma cobertura às funções especializadas - funções que farão o processamento da pipeline em cada uma das tabelas. Cada CSV, terá seu grupo de funções especializadas.

**Testes de Integração**

Verificam a interação entre diferentes módulos, como os conectores MinIO e ClickHouse, simulando operações de leitura/escrita de arquivos e persistência de registros processados. Esses testes são mais genéricos e cobrem a maior parte do sistema, sem a necessidade de funções específicas ou relacionados.

**Testes de Consistência de Dados**

Avaliam a qualidade e padronização dos dados transformados, incluindo checagem de colunas obrigatórias, normalização de strings e marcação de registros inválidos.

## Execução dos testes

Os testes podem ser executados localmente de forma direcionado com:
``` bash
pytest -m src/tests/FatoImplanAgricola/test_transform.py
```
ou

De forma global
``` bash
pytest -v
```

É recomendado que ative o ambiente virtual e dê:

``` bash
pip install -r requirements.txt
```

# 8.1. Visões Arquiteturais (ISO/IEC 10746)

## Visão de Negócio

**Objetivo:** orquestrar a ingestão, transformação e carga de dados do ecossistema CESB para um Data Warehouse analítico com rastreabilidade, qualidade e observabilidade de ponta a ponta.
**Stakeholders:**

* **Gestão/Negócio (CESB / direção):** metas, SLAs, governança.
* **Analistas de Dados / Cientistas:** exploração, relatórios, modelos.
* **Engenharia de Dados:** evolução do pipeline, confiabilidade, custos.
* **Auditoria/Compliance:** trilhas, revisões, reprocessos e evidências.
* **Operações (NOC/DevOps):** disponibilidade, incidentes, SLO/SLI.

**Escopo de valor:**

* Reduzir tempo “file→insight” (lead time) e retrabalho.
* Aumentar cobertura e qualidade dos dados (com regras DQ explícitas).
* Garantir rastreabilidade (lineage, logs, traces, metadados de lote).
* Permitir reprocessos controlados (idempotência e versionamento).

**Indicadores (exemplos):**

* SLA de carga diária (p.ex. 08:00 BRT), *success rate* ≥ 99%.
* p95 de duração por etapa (extração/transformação/carga).
* % de linhas reprovadas por regra DQ / origem.
* MTTR/MTBF do pipeline; nº de *retries* e *rollbacks* por período.

## Visão de Informação

**Domínios de dados:** safra, produtor, localidade, produtividade, auditorias, ensaios, resultados.
**Camadas lógicas:**

* **Raw (MinIO):** CSVs originais versionados, *immutable*.
* **Staging (ClickHouse):** `staging.data_ingestion` com metadados do lote (batch\_id, file\_hash, processed\_at, quality\_status, issues).
* **DW (ClickHouse):** `dw.dim_*` (produtor, safra, localidade…) e `dw.fact_cesb` (grão/ensaio/resultado).

**Regras e qualidade (exemplos):**

* **Esquema mínimo obrigatório** (colunas, tipos e formatos).
* **Range checks** (ex.: produtividade ∈ \[0, 200] sc/ha).
* **Referential integrity** com dimensões (chaves substitutas).
* **Completeness** (campos críticos não nulos).
* **Temporalidade** (datas válidas, sem inversões).

**Metadados e lineage:**

* Por lote: `batch_id`, `source_object`, `source_prefix`, `file_hash`, `row_count`, *rules hit* e status.
* Por linha (quando aplicável): *data source id* e *event time*.
* Traços de execução atrelados a *flow\_run\_id* e *task\_run\_id* (OpenTelemetry).

**Privacidade & retenção:**

* Minimização de dados pessoais; *masking* quando necessário.
* Retenção configurável por camada (ex.: raw 24 meses, staging 12 meses, DW conforme política de negócio).

## Visão Computacional

**Principais componentes e interfaces:**

* **Prefect Server (Orion):** API/UI, agendamento, states, *artifacts*.

  * *API* para disparo de *flows*, parametrização e consultas de estado.
* **Prefect Agent/Workers:** executam *flows/tasks* em nós de execução.
* **Flows/Tasks do ETL (Python):**

  * `extract_minio(prefix)`: lista/baixa objetos do MinIO (S3 API).
  * `transform_validate(df)`: normaliza, valida (pandera/pydantic), enriquece.
  * `load_clickhouse(df, meta)`: *INSERT/UPSERT* em `staging.data_ingestion` e *merges* da DW.
* **MinIO (S3-compatible):** *Get/ListObject* via credenciais de serviço.
* **ClickHouse:** driver nativo/HTTP para DDL/DML, *merge tree*.
* **OpenTelemetry SDK/Collector:** exporta métricas/logs/traces (OTLP).
* **Prometheus/Loki/Tempo:** *scrape/push* de métricas, ingestão de logs e *traces*.
* **Grafana:** dashboards (Prometheus, Loki, Tempo, ClickHouse).

**Contratos/formatos:** CSV padronizado (separador, encoding, cabeçalho), JSON para logs, OTLP para telemetria, SQL para *DDL/DML* de ClickHouse.

## Visão de Engenharia

**Topologia (baseline Docker Compose; equivalente K8s opcional):**

* Rede interna única; volumes persistentes para MinIO, ClickHouse, Grafana, Loki, Tempo.
* Datasources do Grafana *pre-provisionados* (Prometheus, Loki, Tempo, ClickHouse).
* OTel Collector *gateway* único (recebe do ETL/Prefect e exporta para Prom/Loki/Tempo).

**Ambientes & promoção:**

* **DEV** (mock/fixtures), **HML** (datasets mascarados), **PRD** (dados reais).
* CD manual (fora de escopo), CI com *gates* (lint, testes, cobertura, typecheck).

**Escalabilidade & resiliência:**

* *Horizontal scaling* de agentes/trabalhadores do Prefect.
* Particionamento por data/part keys no ClickHouse.
* *Retries* com *backoff* nas tasks; idempotência por `file_hash`+`batch_id`.
* Circuit breakers/timeouts em IO com APIs/MinIO/ClickHouse.

**Segurança:**

* Segredos via *Secret Store* (Prefect blocks/vars).
* TLS interno quando aplicável; credenciais *least privilege*.
* Buckets com *versioning* e *lifecycle policies*.

## Visão de Tecnologia

**Stack:**

* **Orquestração:** Prefect 2.x (Server/Orion + Agent/Worker).
* **Linguagem:** Python 3.12+ (uv), pytest, ruff.
* **Storage Raw:** MinIO (S3).
* **DW:** ClickHouse (MergeTree).
* **Observabilidade:** OpenTelemetry (SDK/Collector), Prometheus, Loki, Tempo, Grafana.
* **CI:** GitHub Actions/GitLab CI (lint/test/typecheck/coverage/build).

# 8.2. Diagramas UML

## 8.2.1 Diagrama de Casos de Uso

### Fluxo do diagrama

- Operador/Engenharia de Dados: responsável por agendar, disparar e monitorar a execução do pipeline, além de reprocessar lotes quando necessário.
- Analista/Cientista de Dados: acessa a plataforma para consultar a qualidade dos dados e explorar informações já carregadas no Data Warehouse.
- NOC/DevOps: foca na investigação de incidentes relacionados à operação e disponibilidade da plataforma.
- Auditoria/Compliance: utiliza o sistema para gerar evidências, auditorias e relatórios de conformidade.

### Diagrama

```mermaid
flowchart LR

OP["Operador / Eng. Dados"]
AN["Analista / Scientist"]
AU["Auditoria / Compliance"]
NO["NOC / DevOps"]

subgraph Plataforma ETL CESB
  UC1["Agendar / Disparar Pipeline"]
  UC2["Acompanhar Execução"]
  UC3["Reprocessar Lote"]
  UC4["Consultar Qualidade dos Dados"]
  UC5["Explorar Dados (DW)"]
  UC6["Investigar Incidentes"]
  UC7["Gerar Evidências / Auditoria"]
end

OP --> UC1
OP --> UC2
OP --> UC3
AN --> UC4
AN --> UC5
NO --> UC6
AU --> UC7
```

## 8.2.2 Diagrama de Componentes

### Fluxo do diagrama

- Orquestração: realizada pelo Prefect Server (Orion), responsável pelo agendamento e controle de execução, e pelos Prefect Agents/Workers, que executam os fluxos e tarefas.
- ETL em Python: composto pelas tasks extract_minio, transform_validate e load_clickhouse, que implementam as etapas de extração, transformação/validação e carga no Data Warehouse.
- Observabilidade: composta pelo OpenTelemetry Collector, responsável por consolidar métricas, logs e traces, e pelo ecossistema Prometheus, Loki, Tempo e Grafana, que realiza a coleta, armazenamento e visualização dos dados de monitoramento.
- Armazenamento e DW: utiliza MinIO para armazenamento bruto compatível com S3 e ClickHouse como banco de dados para staging e Data Warehouse.

### Diagrama

```mermaid
flowchart TB

subgraph Orquestracao
  PS["Prefect Server (Orion)"]
  PA["Prefect Agent/Workers"]
end

subgraph ETL_Python
  EX["Task: extract_minio"]
  TR["Task: transform_validate"]
  LD["Task: load_clickhouse"]
end

subgraph Observabilidade
  OC["OTel Collector"]
  PR["Prometheus"]
  LO["Loki"]
  TE["Tempo"]
  GR["Grafana"]
end

MI[("MinIO / S3")]
CH[("ClickHouse: DW + Staging")]

PS --> PA
PA --> EX
EX --> MI
EX --> TR
TR --> LD
LD --> CH

EX -. "OTLP" .-> OC
TR -. "OTLP" .-> OC
LD -. "OTLP" .-> OC
PA -. "OTLP" .-> OC

OC --> PR 
OC --> LO
OC --> TE
GR --> PR
GR --> LO
GR --> TE
GR --> CH
```

## 8.2.3 Diagrama de Sequência (Flow ETL: gatilho → carga)

### Fluxo do diagrama

- O usuário/operador agenda ou dispara a execução do fluxo via Prefect Server.
- O Prefect Server enfileira a execução e delega para um Prefect Agent/Worker.
-O agente inicia a task de extração (extract_minio), que lista e obtém os arquivos do MinIO.
- Os metadados e caminhos dos arquivos são retornados, junto com a telemetria enviada ao OTel Collector.
- A execução segue com a task de transformação (transform_validate), que:
- Normaliza os dados.
- Valida conforme regras de qualidade.
- Enriquece as informações quando aplicável.
- Após validação, ocorre a task de carga (load_clickhouse), que realiza:
- INSERT/UPSERT nas tabelas.
- Atualização de dados no Data Warehouse (ClickHouse).
- O ClickHouse confirma a gravação dos dados e retorna o status da operação.
- Durante todo o processo, métricas, logs e traces são enviados para o OTel Collector, que repassa as informações para Prometheus, Loki e Tempo.

Ao final, o Grafana consolida os dados e apresenta dashboards sobre:
- Execução do pipeline.
- Qualidade dos dados.
- Volumetria processada.
- Integração com métricas do OTel Collector e consultas ao ClickHouse.

### Diagrama

```mermaid
sequenceDiagram
    autonumber
    actor User as Operador/Agendamento
    participant PS as Prefect Server (API/UI)
    participant PA as Prefect Agent/Worker
    participant EX as Task extract_minio
    participant TR as Task transform_validate
    participant LD as Task load_clickhouse
    participant MI as MinIO (S3)
    participant CH as ClickHouse (DW)
    participant OC as OTel Collector
    participant G as Grafana

    User->>PS: Agenda/Dispara flow (cron/webhook/param)
    PS->>PA: Enfileira run (flow_run_id)
    PA->>EX: Executa task (batch_id, prefix)
    EX->>MI: List/GetObjects (prefix)
    EX-->>PA: Retorna paths/metadata (+telemetria→OC)
    PA->>TR: Normaliza + valida (pandera/pydantic)
    TR-->>PA: Retorna df + dq_report (+telemetria→OC)
    PA->>LD: INSERT/UPSERT staging.data_ingestion
    LD->>CH: INSERT/UPSERT (SQL/HTTP)
    CH-->>LD: ACK (rows written)
    LD-->>PA: rows_count (+telemetria→OC)
    OC-->>G: Exposição (Prom/Loki/Tempo)
    G->>OC: Dashboards de métricas/logs/traces
    G->>CH: Painéis SQL (DQ/volumetria)
```