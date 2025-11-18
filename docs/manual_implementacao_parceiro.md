# Manual de Implementação da Solução Viland

Este manual descreve os passos necessários para realizar o deploy da solução de ETL do projeto Viland em um novo ambiente. O guia foi projetado para que um desenvolvedor possa replicar a aplicação de forma autônoma, sem necessidade de conhecimento prévio do projeto.

A arquitetura do projeto é baseada em contêineres gerenciados por Docker e Docker Compose, o que simplifica significativamente o processo de implantação.

## 1. Pré-requisitos

Antes de iniciar, certifique-se de que os seguintes softwares estão instalados em seu ambiente:

- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/install/)

## 2. Clonagem do Repositório

O primeiro passo é clonar o repositório do projeto para sua máquina local. Utilize o seguinte comando em seu terminal:

```bash
git clone https://github.com/Inteli-College/2025-2A-T09-ES11-G03.git
````

Após a clonagem, acesse a pasta do projeto:

```bash
cd 2025-2A-T09-ES11-G03
```

## 3\. Instalação de Dependências do Processo de ETL

Todas as dependências da linguagem Python e dos frameworks utilizados no processo de ETL são gerenciadas e instaladas automaticamente durante a construção da imagem Docker. O arquivo `requirements.txt`, presente no projeto, lista todas as bibliotecas necessárias.

O Docker irá cuidar dessa etapa ao executar o comando de implantação na seção seguinte. Nenhuma instalação manual de dependências é necessária se você estiver utilizando o ambiente conteinerizado.

## 4\. Implantação e Execução do Pipeline ETL

Para implantar e executar toda a pilha de serviços da solução (MinIO, ClickHouse, Prefect, Prometheus, Grafana e o worker do pipeline), execute o comando abaixo na raiz do repositório clonado.

Este comando irá construir as imagens dos contêineres, caso ainda não existam, e iniciará todos os serviços em segundo plano (`-d`).

```bash
docker-compose up --build -d
```

Após a execução, os serviços estarão disponíveis nos seguintes endereços:

  - **Interface do Orquestrador (Prefect UI)**: `http://localhost:24200`
  - **Console do Data Lake (MinIO)**: `http://localhost:29001`
      - **Usuário**: `minioadmin`
      - **Senha**: `minioadmin123`
  - **Dashboard de Observabilidade (Grafana)**: `http://localhost:3000`
      - **Usuário**: `admin`
      - **Senha**: `admin`
  - **Monitoramento de Métricas (Prometheus)**: `http://localhost:9090`
  - **Conexão HTTP com o Data Warehouse (ClickHouse)**: `http://localhost:28123`

Para monitorar os logs gerados pelo worker do pipeline em tempo real, utilize o comando:

```bash
docker logs -f pipeline-worker
```

Para encerrar todos os contêineres da aplicação, utilize o comando:

```bash
docker-compose down
```

## 5. Adicionando Arquivos Raw no MinIO

Para que o pipeline ETL possa processar os dados, os arquivos CSV brutos devem ser enviados para o MinIO, que atua como nossa camada "Raw".

1. Acesse o Console do MinIO no seu navegador: http://localhost:29001.

2. Faça login com as credenciais:

        Usuário: minioadmin

        Senha: minioadmin123

3. No menu à esquerda, navegue até Buckets. Você verá que um bucket chamado raw já foi criado automaticamente pela configuração inicial.

4. Clique no bucket raw para abri-lo.

5. Para enviar os arquivos, clique no botão Upload no canto superior direito e selecione os arquivos CSV que deseja processar.

6. Após o upload, os arquivos estarão disponíveis no bucket raw, e o pipeline ETL irá extraí-los de lá em sua próxima execução.


## 6\. Instalação e Configuração do Data Warehouse

O Data Warehouse do projeto é o **ClickHouse**. Sua instalação, configuração inicial e a criação das estruturas de dados (schemas `staging` e `dw`) são totalmente automatizadas pelo arquivo `docker-compose.yml` e scripts de inicialização.

O serviço do ClickHouse estará disponível para consulta assim que os contêineres forem iniciados. As credenciais e o endereço para conexão são:

  - **Endpoint HTTP**: `http://localhost:28123`
  - **Host (para conexões nativas)**: `localhost`
  - **Porta Nativa**: `9000` (porta padrão do ClickHouse, verifique o arquivo `docker-compose.yml` para confirmar a porta exposta)
- **Banco de Dados**: `pipeline_db`

- **Usuário**: `pipeline_user`

- **Senha**: `pipeline_pass`

## 7\. Ajuste dos Relatórios para Apontar para o Data Warehouse

Os relatórios do projeto são desenvolvidos em Power BI. Para que eles exibam os dados do ambiente recém-implantado, é preciso ajustar a fonte de dados.

1.  Abra o arquivo do relatório (`.pbix`) no Power BI Desktop.
2.  Na aba "Página Inicial", clique em **Transformar dados** para abrir o Editor do Power Query.
3.  Dentro do editor, clique em **Configurações da fonte de dados**.
4.  Na lista de fontes de dados, selecione a conexão existente com o banco de dados ClickHouse e clique em **Alterar Fonte...**.
5.  No campo **Servidor**, atualize o endereço para o host onde o Docker está sendo executado (por exemplo, `localhost` se estiver na mesma máquina). No campo **Porta**, insira a porta de conexão nativa do ClickHouse (geralmente `9000`).
6.  Clique em **OK** para salvar a alteração. Pode ser necessário fornecer credenciais, caso tenham sido configuradas.
7.  Feche a janela de configurações e, no Editor do Power Query, clique em **Fechar e Aplicar**.
8.  O Power BI solicitará a atualização dos dados. Permita a atualização para carregar as informações do seu Data Warehouse local nos relatórios.

## 8\. Como Criar Agendamentos do ETL

O agendamento das execuções do pipeline ETL é gerenciado através da interface do orquestrador Prefect.

1.  Acesse a interface do Prefect em `http://localhost:24200`.
2.  No menu lateral, navegue até a seção de **Deployments**.
3.  Localize o deployment referente ao fluxo principal do ETL do projeto Viland.
4.  Selecione o deployment para ver seus detalhes e, a partir daí, você pode criar uma nova execução (`Run`) manualmente ou definir um agendamento (`Schedule`).
5.  Ao configurar o agendamento, você poderá definir a frequência de execução utilizando uma sintaxe de CRON ou intervalos pré-definidos (ex: a cada 24 horas). Salve as alterações para que o agendamento entre em vigor.