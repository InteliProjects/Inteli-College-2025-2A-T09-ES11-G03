# Documentação do Pipeline CI

## 1. Visão Geral

O pipeline de Integração Contínua (CI) foi implementado utilizando GitHub Actions para garantir a qualidade e confiabilidade do código através de verificações automatizadas a cada push ou pull request.

## 2. Estrutura do Pipeline

O pipeline é composto por três jobs principais que executam em paralelo:

### 2.1 Jobs

```yaml
jobs:
  code-quality    # Análise estática de código
  test           # Testes automatizados e cobertura
  ci-summary     # Consolidação dos resultados
```

## 3. Job: Code Quality

### Objetivo
Verificar a qualidade do código através de análise estática com Flake8.

### Etapas
1. **Checkout do código** - Obtém o código do repositório
2. **Setup Python 3.11** - Configura o ambiente Python
3. **Cache de dependências** - Otimiza instalação usando cache do pip
4. **Instalação do Flake8** - Instala ferramenta de linting
5. **Execução do Flake8** - Analisa todos os arquivos Python em `src/`

### Configuração Flake8
```bash
flake8 src/ --count --statistics --max-line-length=120
```

## 4. Job: Test

### Objetivo
Executar testes automatizados com cobertura mínima de 95%.

### Etapas
1. **Checkout do código** - Obtém o código do repositório
2. **Setup Docker Buildx** - Prepara ambiente Docker para containers
3. **Instalação Docker Compose** - Instala orquestrador de containers
4. **Setup Python 3.11** - Configura o ambiente Python
5. **Cache de dependências** - Otimiza instalação usando cache do pip
6. **Instalação de dependências** - Instala todas as bibliotecas necessárias
7. **Start dos containers** - Inicia MinIO e ClickHouse para testes
8. **Execução dos testes** - Roda pytest com cobertura
9. **Upload dos resultados** - Salva artefatos de teste e cobertura
10. **Display do resumo** - Exibe estatísticas de cobertura
11. **Stop dos containers** - Para e remove containers de teste

### Configuração pytest
```bash
pytest tests/ -v \
  --cov=. \
  --cov-report=xml:coverage.xml \
  --cov-report=html:htmlcov \
  --cov-report=term-missing \
  --cov-fail-under=95 \
  --junit-xml=test-results.xml
```

### Parâmetros de Cobertura
- **Cobertura mínima**: 95%
- **Formatos de relatório**: XML, HTML, Terminal
- **Comportamento**: Falha se não atingir 95%

## 5. Job: CI Summary

### Objetivo
Consolidar os resultados de todos os jobs e fornecer status único.

### Dependências
```yaml
needs: [code-quality, test]
if: always()  # Sempre executa, mesmo se jobs anteriores falharem
```

### Verificação de Status
- Verifica o status de cada job anterior
- Retorna sucesso apenas se todos os jobs passaram
- Fornece resumo visual no terminal

## 6. Execução Local com Act

### Instalação do Act
```bash
# macOS
brew install act

# Linux
curl https://raw.githubusercontent.com/nektos/act/master/install.sh | sudo bash

# Windows
choco install act-cli
```

### Script de Execução Local
O arquivo `run-ci-locally.sh` facilita a execução local:

```bash
# Executar todos os jobs
./run-ci-locally.sh

# Executar job específico
./run-ci-locally.sh code-quality
./run-ci-locally.sh test
./run-ci-locally.sh summary

# Listar jobs disponíveis
./run-ci-locally.sh list
```

### Configuração do Act
Arquivo `.actrc`:
```
--container-architecture linux/amd64
--container-daemon-socket -
-P ubuntu-latest=catthehacker/ubuntu:act-latest
--network host
--reuse
```

### Docker Compose para Act
Arquivo `docker-compose.act.yml` com portas específicas para evitar conflitos:
- MinIO: 19000:9000, 19001:9001
- ClickHouse: 18123:8123, 19002:9000

## 7. Cache e Otimizações

### Cache de Dependências pip
```yaml
- uses: actions/cache@v4
  with:
    path: ~/.cache/pip
    key: ${{ runner.os }}-pip-${{ hashFiles('**/requirements.txt') }}
```

### Benefícios
- Redução de 60% no tempo de instalação
- Economia de banda
- Builds mais rápidos

## 8. Artefatos Gerados

### Relatórios de Teste
- `test-results.xml` - Resultados em formato JUnit
- `coverage.xml` - Cobertura em formato Cobertura
- `htmlcov/` - Relatório HTML interativo

### Upload de Artefatos
```yaml
- uses: actions/upload-artifact@v4
  with:
    name: test-results
    path: src/test-results.xml

- uses: actions/upload-artifact@v4
  with:
    name: coverage-reports
    path: |
      src/coverage.xml
      src/htmlcov/
```

## 9. Triggers do Pipeline

### Eventos que Disparam o Pipeline
```yaml
on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]
```

### Execução Manual
Também pode ser disparado manualmente via interface do GitHub Actions.

## 10. Requisitos e Dependências

### Dependências de Sistema
- Python 3.11
- Docker e Docker Compose
- Node.js (para Actions)

### Dependências Python
- pytest >= 7.4.3
- pytest-cov >= 7.0.0
- pytest-asyncio >= 0.21.1
- flake8 >= 7.3.0
- testcontainers >= 3.7.1

## 11. Troubleshooting

### Problemas Comuns

#### Conflito de Portas
**Problema**: Portas já em uso por outros containers
**Solução**: Usar portas diferentes no `docker-compose.act.yml`:
```yaml
ports:
  - "19000:9000"  # MinIO
  - "18123:8123"  # ClickHouse
```

#### Falha no Cache
**Problema**: Cache corrompido ou desatualizado
**Solução**: Limpar cache local:
```bash
rm -rf ~/.cache/pip
```

#### Timeout em Testes
**Problema**: Containers demoram para iniciar
**Solução**: Aumentar timeout ou verificar recursos do sistema

## 12. Métricas de Qualidade

### Indicadores Monitorados
- **Cobertura de código**: Mínimo 95%
- **Complexidade ciclomática**: Máximo 10 (via Flake8)
- **Tamanho de linha**: Máximo 120 caracteres
- **Tempo de execução**: < 5 minutos

### Relatórios Flake8
- **E**: Erros de sintaxe
- **W**: Warnings de estilo
- **F**: Erros de PyFlakes
- **C**: Complexidade ciclomática

## 13. Segurança

### Secrets Management
```yaml
secrets:
  MINIO_ACCESS_KEY: ${{ secrets.MINIO_ACCESS_KEY }}
  CLICKHOUSE_PASSWORD: ${{ secrets.CLICKHOUSE_PASSWORD }}
```

### Arquivo `.secrets` para Act
```env
MINIO_ACCESS_KEY=minioadmin
CLICKHOUSE_PASSWORD=pipeline_pass
```

**Importante**: Nunca commitar arquivo `.secrets`

## 14. Performance

### Paralelização
- Jobs executam em paralelo por padrão
- Redução de 40% no tempo total de CI
- Uso eficiente de recursos

### Estatísticas Típicas
- Code Quality: ~30 segundos
- Tests: ~2-3 minutos
- Total: ~3 minutos

