# Cenário Organizacional e de Governança

## 1.1 Visão Geral do Parceiro e do Projeto

&emsp;&emsp;O **Comitê Estratégico Soja Brasil (CESB)**, sediado em Sorocaba – SP, é uma instituição sem fins lucrativos dedicada a promover o aumento da produtividade da soja com sustentabilidade e rentabilidade por unidade de área. Fundado com o propósito de fomentar práticas inovadoras na sojicultura, o CESB atua como referência nacional na disseminação de conhecimento e na valorização de produtores e consultores agrícolas.

&emsp;&emsp;Entre suas principais iniciativas, destaca-se o Desafio Nacional de Máxima Produtividade de Soja, que reconhece os produtores de maior desempenho no país e compartilha suas estratégias de manejo. Essa iniciativa impulsiona a diversificação da produção, o desenvolvimento tecnológico e a adoção de boas práticas agrícolas.

### Contexto do Negócio e da Indústria
&emsp;&emsp;O setor de produção de soja no Brasil é altamente competitivo e enfrenta desafios constantes, como variações climáticas, flutuações de mercado, necessidade de preservação ambiental e demanda crescente por eficiência produtiva. Ao mesmo tempo, surgem oportunidades por meio de inovações tecnológicas, como a análise de dados para otimização de processos agrícolas. Nesse cenário, a capacidade de coletar, consolidar e analisar informações de forma ágil e precisa se torna um diferencial competitivo para produtores, consultores e organizações do setor.

### Objetivos do Projeto

O projeto foi concebido para:

- Centralizar em um Data Warehouse todos os dados provenientes dos participantes do Desafio Nacional de Máxima Produtividade de Soja.

- Padronizar e consolidar as informações, garantindo consistência e qualidade dos dados.

- Disponibilizar dashboards e relatórios interativos no Power BI para apoiar análises estratégicas.

- Otimizar a tomada de decisão dos membros do comitê com base em evidências concretas.

## 1.2 Alinhamento Estratégico

&emsp;&emsp;O projeto de Data Warehouse e Visualização de Dados com Power BI para o Comitê Estratégico Soja Brasil (CESB) está alinhado diretamente à missão da instituição de fomentar a produtividade sustentável da soja no Brasil, oferecendo suporte estratégico para decisões baseadas em dados concretos e atualizados. Ao centralizar e organizar as informações obtidas no Desafio Nacional de Máxima Produtividade de Soja, o projeto contribui para otimizar o ciclo de análise e disseminação de boas práticas agrícolas, fortalecendo o posicionamento do CESB como referência no setor.

### 1.2.1 Fluxo de valor da Organização 

<img src="../images/fluxo_de_valor.png" />

&emsp;&emsp;O Data Warehouse se insere na etapa de Organização e Consolidação, integrando dados dispersos e permitindo análises mais rápidas e confiáveis, além de alimentar diretamente a fase de Análise Técnica por meio de relatórios e dashboards no Power BI.

### Entregas de Valor Aprimoradas:

- Maior confiabilidade e consistência dos dados coletados.

- Redução do tempo entre a coleta e a geração de insights.

- Apoio à formulação de políticas e práticas agrícolas baseadas em evidências.

- Melhoria da comunicação dos resultados para produtores e consultores.

&emsp;&emsp;O projeto desenvolvido em parceria com a CESB, busca auxilia-la em sua missão, com o desenvolvimento de um Data Warehouse que centralize os dados obtidos dos participantes do desafio, possibilitando a visualização e análise desses dados de forma que os membros do comitê possam ter tomar decisões com eficiência e expertise.

## 1.2.2 Análise dos Stakeholders

&emsp;&emsp;A análise dos principais stakeholders foi realizada considerando nível de interesse e nível de poder sobre o projeto.

### Matriz de Poder x Interesse:

| Stakeholder                      | Papel no Projeto                                       | Interesse | Poder | Expectativas Principais                                                    | Possíveis Resistências                           |
|-----------------------------------|--------------------------------------------------------|-----------|-------|-----------------------------------------------------------------------------|--------------------------------------------------|
| Diretoria do CESB                 | Tomadores de decisão estratégicos                     | Alto      | Alto  | Obter relatórios e insights para guiar o planejamento anual                | Resistência à mudança de fluxos já estabelecidos |
| Equipe Técnica e Consultores      | Análise agronômica e interpretação dos dados           | Alto      | Médio | Acesso rápido a dados e indicadores de produtividade                       | Adaptação a novas ferramentas                    |
| Produtores Participantes          | Fornecimento de dados e aplicação de boas práticas     | Médio     | Baixo | Receber feedback claro e comparativo sobre seus resultados                 | Preocupação com privacidade e uso dos dados       |
| Parceiros e Patrocinadores        | Apoio institucional e financeiro                       | Médio     | Médio | Evidências do impacto positivo do programa para fortalecimento da marca     | Solicitação de métricas específicas               |
| Equipe de TI / Analistas de Dados | Implementação e manutenção da solução tecnológica      | Alto      | Médio | Plataforma estável, segura e escalável                                     | Sobrecarga de demandas técnicas                   |

## 1.2.3 Processos Organizacionais Impactados e Objetivos Estratégicos

**Processos Impactados:**

- Coleta e consolidação de dados provenientes dos participantes.

- Análise técnica e geração de relatórios para embasar decisões.

- Comunicação e disseminação de resultados para o setor agrícola.

- Gestão de indicadores de desempenho do programa.

**Objetivos e Metas Estratégicas Alinhadas:**

- Aumento da produtividade de soja por unidade de área.

- Sustentabilidade e rentabilidade na produção agrícola.

- Inovação tecnológica aplicada à gestão de dados e processos.

- Transparência e confiabilidade na comunicação de resultados.

- Eficiência na tomada de decisão com base em dados atualizados.

## 1.3 Governança de Dados

&emsp;&emsp;A atual estrutura de governança de dados do CESB apresenta um nível de maturidade incipiente. Não há um comitê formal de governança de dados, nem papéis formalmente atribuídos de Data Owner e Data Steward, responsáveis por assegurar a qualidade, integridade e segurança das informações. Tampouco existem políticas institucionais consolidadas que norteiem o ciclo de vida dos dados, desde a coleta até o descarte.

&emsp;&emsp;O tratamento de dados pessoais e sensíveis segue, de maneira pontual, exigências básicas da LGPD, sendo realizado manualmente, sem processos automatizados de auditoria ou validação contínua. Essa abordagem, embora atenda minimamente a aspectos legais, não garante consistência nem escalabilidade no uso das informações.

&emsp;&emsp;Do ponto de vista técnico, as práticas atuais se limitam à realização de cópias de segurança simples, sem mecanismos robustos de controle de acesso, criptografia abrangente, monitoramento ou rastreabilidade de operações. Não existem métricas estabelecidas para avaliar a qualidade dos dados, nem processos estruturados para identificar e corrigir inconsistências. A ausência de ferramentas ou políticas de versionamento e auditoria dificulta a visibilidade sobre quem acessa, altera ou utiliza os dados, aumentando a exposição a riscos de perda, manipulação indevida ou uso não autorizado.

&emsp;&emsp;No contexto organizacional, essa carência de governança impacta diretamente a confiabilidade das análises e decisões estratégicas. Sem processos claros de padronização, controle de integridade e monitoramento contínuo, a instituição fica dependente de esforços manuais, reduzindo a agilidade na exploração de informações e elevando a probabilidade de erros. Iniciativas mais avançadas, como o desenvolvimento de modelos analíticos ou a integração com sistemas externos, tornam-se limitadas pela fragilidade da base de dados.

&emsp;&emsp;Assim, a implantação de práticas formais de governança é essencial, incluindo:

- Definição de papéis e responsabilidades formais (Data Owner, Data Steward).

- Estruturação de um comitê de governança de dados.

- Criação de políticas de segurança, qualidade e versionamento de dados.

- Adoção de ferramentas de catalogação e rastreabilidade.

- Mecanismos de conformidade automatizada com a LGPD.

&emsp;&emsp;Essas medidas garantirão maior confiabilidade, eficiência e sustentabilidade na gestão das informações estratégicas do CESB.


## 2. Requisitos Funcionais (RFs)

**RF01 — Sanitização de dados**

> Como **coordenador técnico do CESB**, eu quero **identificar e corrigir automaticamente inconsistências nos dados de manejo** para **garantir a confiabilidade das informações utilizadas nas análises**.
> *Teste associado:*

* **Pré-condição:** Base de dados carregada no sistema.
* **Procedimento:** Executar rotina de sanitização sobre conjunto de dados contendo entradas inconsistentes (ex: unidades erradas, nomes divergentes de produtos).
* **Resultado esperado:** Dados inconsistentes identificados e corrigidos ou sinalizados para revisão.
* **Pós-condição:** Base de dados atualizada com dados limpos.

**RF02 — Padronização de campos de texto**

> Como **analista de dados do CESB**, eu quero **padronizar automaticamente campos de texto de preenchimento livre** para **reduzir erros de categorização e melhorar a análise estatística**.
> *Teste associado:*

* **Pré-condição:** Dados com campos de texto contendo variações de nomes de produtos e maquinário.
* **Procedimento:** Rodar rotina de padronização.
* **Resultado esperado:** Campos de texto convertidos para nomenclatura padronizada.
* **Pós-condição:** Banco de dados padronizado.

**RF03 — Visualização interativa**

> Como **diretor executivo do CESB**, eu quero **visualizar as informações de manejo em dashboards dinâmicos** para **extrair insights rapidamente e apoiar decisões estratégicas**.
> *Teste associado:*

* **Pré-condição:** Base de dados limpa e carregada.
* **Procedimento:** Abrir dashboard e aplicar filtros por safra, região e tipo de manejo.
* **Resultado esperado:** Visualização dos dados atualizada dinamicamente conforme filtros aplicados.
* **Pós-condição:** Usuário com acesso a insights visuais.

**RF04 — Filtros avançados e segmentação**

> Como **consultor técnico parceiro do CESB**, eu quero **filtrar dados por região, safra e prática de manejo** para **identificar padrões específicos que possam ser replicados**.
> *Teste associado:*

* **Pré-condição:** Dashboard ativo com dados carregados.
* **Procedimento:** Selecionar filtros combinados.
* **Resultado esperado:** Exibição apenas dos registros que atendem aos filtros.
* **Pós-condição:** Conjunto de dados filtrado para análise.

## 3. Requisitos Não Funcionais (RNFs)

**RNF01 — Desempenho**

> Como **usuário do sistema**, eu quero **que as consultas e carregamento dos dashboards ocorram em até 3 segundos** para **agilizar a tomada de decisão**.
> *Atributo ISO 25010:* Eficiência de desempenho.
> *Teste associado:* Medir tempo de resposta após aplicação de filtros.

**RNF02 — Segurança**

> Como **gestor de dados do CESB**, eu quero **que todos os dados pessoais estejam criptografados em repouso e em trânsito** para **garantir a conformidade com a LGPD e proteger informações sensíveis**.
> *Atributo ISO 25010:* Segurança.
> *Teste associado:* Verificar criptografia de dados armazenados e transmitidos.

**RNF03 — Usabilidade**

> Como **usuário final**, eu quero **que a interface do dashboard seja intuitiva e responsiva** para **navegar e interpretar dados sem necessidade de treinamento extenso**.
> *Atributo ISO 25010:* Usabilidade.
> *Teste associado:* Realizar testes de usabilidade com usuários representativos.

**RNF04 — Confiabilidade**

> Como **diretor executivo**, eu quero **garantir que o sistema tenha disponibilidade mínima de 99% durante o período de safra** para **não comprometer o acesso aos dados em períodos críticos**.
> *Atributo ISO 25010:* Confiabilidade.
> *Teste associado:* Monitorar uptime do sistema ao longo da safra.

**RNF05 — Manutenibilidade**

> Como **equipe técnica**, eu quero **que o código seja modular e documentado** para **facilitar futuras melhorias e correções**.
> *Atributo ISO 25010:* Manutenibilidade.
> *Teste associado:* Revisão de código e documentação por pares.

## 5. Tabela de Correlação RF ↔ RNF

| Requisito Funcional | RNF01 (Desempenho) | RNF02 (Segurança) | RNF03 (Usabilidade) | RNF04 (Confiabilidade) | RNF05 (Manutenibilidade) |
| ------------------- | ------------------ | ----------------- | ------------------- | ---------------------- | ------------------------ |
| RF01                | X                  | X                 |                     | X                      | X                        |
| RF02                | X                  | X                 |                     |                        | X                        |
| RF03                | X                  |                   | X                   | X                      |                          |
| RF04                | X                  |                   | X                   |                        |                          |

