# Viland

# Inteli - Instituto de Tecnologia e Liderança

<p align="center">
<a href= "https://www.inteli.edu.br/"><img src="https://github.com/user-attachments/assets/0a03be85-0872-4412-a6ae-ddfc53359b86" alt="Inteli - Instituto de Tecnologia e Liderança" border="0" width=40% height=40%></a>
</p>
<br>

# BigData

## 📋 Sumário

- [👥 Grupo Viland](#-grupo-jenkins)
- [👨‍🎓 Integrantes](#-integrantes)
- [👩‍🏫 Professores](#-professores)
- [📜 Descrição](#-descrição)
- [📁 Estrutura de Pastas](#-estrutura-de-pastas)
- [⚙️ Instalação e Execução](#-instalação-e-execução)
- [📚 Documentação](#-documentação)
- [🔗 Repositórios de Desenvolvimento](#-repositórios-de-desenvolvimento)
- [🗃 Histórico de Lançamentos](#-histórico-de-lançamentos)
- [📋 Licença](#-licença)

---

## 👥 Grupo Viland

## 👨‍🎓 Integrantes:

- <a href="https://www.linkedin.com/in/breno-santana7/">Breno Lima</a>
- <a href="">Davi Arantes</a>
- <a href="">Kaleb isaias</a>
- <a href="">Luigi Otávio</a>
- <a href="">Leandro Santos</a>
- <a href="">Maurício Felicissimo</a>

## 👩‍🏫 Professores:

### Orientador(a)

- Hermano Peixoto

### Instrutores

- Filipe Gonçalves
- Hermano Peixoto
- Afonso Cesar
- Geraldo Magela
- Francisco Escobar

## 📜 Descrição

&emsp;&emsp;O projeto **Viland** tem como objetivo centralizar, organizar e disponibilizar de forma visual e estratégica os dados provenientes do Desafio Nacional de Máxima Produtividade de Soja, por meio do desenvolvimento de um Data Warehouse e de dashboards interativos no Power BI.

&emsp;&emsp;A iniciativa busca oferecer tomada de decisão baseada em dados aos membros do comitê, garantindo padronização, qualidade e agilidade na análise das informações, reduzindo esforços manuais e aumentando a precisão nas conclusões apresentadas. Com isso, o CESB poderá aprimorar suas estratégias, reconhecer de forma mais assertiva os produtores de destaque e disseminar práticas agrícolas sustentáveis.

### 🎯 Objetivos Principais:

- Reduzir o tempo entre a coleta de dados e a disponibilização de análises para ≤ 48 horas.

- Garantir 100% de padronização e consistência nos dados do Desafio Nacional.

- Disponibilizar dashboards no Power BI que permitam análises interativas e filtragem avançada.

- Reduzir erros manuais no tratamento de dados em pelo menos 80%.

- Garantir rastreabilidade completa das informações desde a origem até os relatórios finais.

## 📁 Estrutura de Pastas

```
2025-1B-T09-ES10-G03/
├── docs/                       # Documentação completa do projeto
│     # Documentacao
├── src/                        # Código fonte da aplicação
│     # Codigo
└── README.md                   # Este arquivo
```

## ⚙️ Instalação e Execução

O projeto utiliza **Docker** e **Docker Compose** para subir todos os serviços necessários (MinIO, ClickHouse, Prefect, Worker, Prometheus e Grafana).

### 1. Pré-requisitos

* [Docker](https://docs.docker.com/get-docker/)
* [Docker Compose](https://docs.docker.com/compose/install/)

### 2. Clonar o repositório

```bash
git clone https://github.com/Inteli-College/2025-2A-T09-ES11-G03.git
cd 2025-2A-T09-ES11-G03
```

### 3. Subir os containers

```bash
docker-compose up --build -d
```

### 4. Acessar os serviços

Após a execução, os serviços estarão disponíveis nos seguintes endereços:

* **Prefect UI** → [http://localhost:24200](http://localhost:24200)
* **MinIO Console** → [http://localhost:29001](http://localhost:29001)

  * Usuário: `minioadmin`
  * Senha: `minioadmin123`
* **ClickHouse HTTP** → [http://localhost:28123](http://localhost:28123)
* **Grafana** → [http://localhost:3000](http://localhost:3000)

  * Usuário: `admin`
  * Senha: `admin`
* **Prometheus** → [http://localhost:9090](http://localhost:9090)

### 5. Logs do Worker

Para acompanhar a execução do pipeline (serviço `pipeline-worker`):

```bash
docker logs -f pipeline-worker
```

### 6. Encerrar os containers

```bash
docker-compose down
```

## 📚 Documentação Completa

Toda a documentação detalhada está na pasta [`docs/`](./docs/).  
Abaixo o índice com os principais arquivos:

- [Contextualização e Especificação de Requisitos do Projeto](./docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md)
- [Especificação dos Dashboards em Power BI](./docs/Especificação-dos-Dashboards-em-Power-BI.md)
- [Gestão Evolutiva - Sprint 1](./docs/Gestão-Evolutiva-do-Projeto-Sprint-1.md)
- [Gestão Evolutiva - Sprint 2](./docs/Gestão-Evolutiva-do-Projeto-Sprint-2.md)
- [Gestão Evolutiva - Sprint 3](./docs/Gestão-Evolutiva-do-Projeto-Sprint-3.md)
- [Gestão Evolutiva - Sprint 4](./docs/Gestão-Evolutiva-do-Projeto-Sprint-4.md)
- [Governança de Dados](./docs/Governança-de-Dados-do-Projeto.md)
- [Integração Individual](./docs/Integracao_Individual.md)
- [Modelagem Dimensional do Data Warehouse](./docs/Modelagem-Dimensional-do-Data-Warehouse.md)
- [Pipeline CI](./docs/Pipeline-CI.md)
- [Pipeline ETL](./docs/Pipeline-ETL.md)
- [Atividades da Sprint 4](./docs/Sprint4-Atividades.md)

## 🔗 Repositórios de Desenvolvimento

- **🏠 [Repositório Principal](https://github.com/Inteli-College/2025-1B-T09-ES11-G03)** - Código fonte e documentação

## 🗃 Histórico de Lançamentos

### 📦 **[Acesse todas as releases no GitHub](https://github.com/Inteli-College/2025-1B-T09-ES10-G03/releases)**

Para baixar e instalar uma versão específica:

1. **Acesse a página de releases**: [GitHub Releases](https://github.com/Inteli-College/2025-1B-T09-ES10-G03/releases)
2. **Escolha a versão desejada** na lista de releases
3. **Baixe os assets** (Source code zip/tar.gz ou binários específicos)
4. **Siga as instruções** de instalação disponíveis em cada release

## 📋 Licença

Viland by <a href="https://www.linkedin.com/in/breno-santana7/">Breno Lima</a>, <a href="">Davi Arantes</a>, <a href="">Kaleb Isaias</a>, <a href="">Leandro Santos</a>, <a href="">Luigi Otávio</a>, <a href="">Maurício Felicissimo</a> Licensed under <a href="" target="_blank" rel="license noopener noreferrer" style="display:inline-block;">Attribution 4.0 International<img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/cc.svg?ref=chooser-v1"><img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/by.svg?ref=chooser-v1"></a></p>
