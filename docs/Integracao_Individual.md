# Integração Individual

## Identificação da Branch

- **Nome da branch criada:** `feat/pytest-record`

## Descrição do Pipeline no GitHub Actions

Foi configurado um workflow de integração contínua (CI) no GitHub Actions com as seguintes etapas:

- **Verificação de qualidade de código:** Utilização do Flake8 para garantir o padrão e qualidade do código Python.
- **Verificação de vulnerabilidades:** Uso do pip-audit para identificar possíveis vulnerabilidades nas dependências do projeto.
- **Cache de dependências pip:** Implementação de cache para acelerar as instalações de dependências entre execuções do pipeline.
- **Execução de testes:** Utilização do pytest e pytest-cov para rodar os testes automatizados e gerar relatório de cobertura de código.
- **Uso de feature flag:** A variável de ambiente `ENABLE_IMPLANTACAO_2016_2024` é utilizada nos testes para habilitar/desabilitar funcionalidades específicas.
- **Testes de integração com Docker:** Execução de containers Docker para serviços de dependência (MinIO e ClickHouse) durante os testes de integração.

## Dependabot

O Dependabot foi habilitado para monitorar e sugerir atualizações de dependências automaticamente.

**Conteúdo do arquivo `.github/dependabot.yml`:**

```yaml
version: 2
updates:
  - package-ecosystem: "pip"
    directory: "/src"
    schedule:
      interval: "weekly"
```

## Branch Protection

A branch `main` foi configurada com branch protection rules, exigindo que o pipeline de CI seja aprovado antes de qualquer merge. Isso garante que apenas código validado e testado seja integrado ao branch principal.

## Validação do Pipeline

Para rodar o pipeline na sua branch, basta realizar um push:

```sh
git push origin feat/pytest-record
```

O workflow será executado automaticamente no GitHub Actions.

## Evidências

Inclua nesta seção prints de tela ou links para execuções do workflow no GitHub Actions, comprovando a execução e sucesso do pipeline.

## Passo a passo resumido

1. Criar a branch `feature/nome-aluno`.
2. Adicionar e configurar o workflow de CI em `.github/workflows`.
3. Ativar o Dependabot.
4. Ativar branch protection na branch `main`.
5. Validar o pipeline antes de abrir o Pull Request.
