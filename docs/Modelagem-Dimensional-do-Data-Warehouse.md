# Tabelas De Fato

## FatoInscricao:

**Descrição**:

&emsp;&emsp;Essa tabela armazena os registros de inscrições do Desafio de Máxima Produtividade. Cada linha representa uma inscrição única em uma determinada safra, vinculada a várias dimensões de apoio.

**Granularidade**:

&emsp;&emsp;Um registro por inscrição.

**Medidas**:

`Produtividade_Final_sc_ha`: produção final em sacas por hectare.

`Custo_Producao_Reais_ha`: custo médio de produção por hectare em reais.

`Valor_Medio_Venda`: valor médio de venda da saca em reais.

`Receita_Estimada_Reais_ha` (opcional, derivada): cálculo estimado de receita por hectare. 
(`Produtividade_Final_sc_ha` * `Valor_Medio_Venda`).

**Chaves de referência (SKs e FKs)**:

`Inscricao` (PK da fato)

`Safra`: FK para `DimSafra`

`DataInscricaoID`: FK para `DimTempo`

`DataUltEdicaoID`: FK para `DimTempo`

`DataSemeaduraID`: FK para `DimTempo`

`LocalidadeID`: FK para `DimLocalidade`

`CategoriaID`: FK para `DimCategoriaInscricao`

`ProdutorID`: FK para `DimProdutor`

`ConsultorID`: FK para `DimConsultor`

`AutorID`: FK para `DimAutor`

`AreaManejoID`: FK para `DimAreaManejo`

`StatusAuditoriaID`: FK para `DimStatusAuditoria`


**Data Mapping**

| Campo Fonte                   | Tabela Origem        | Campo DW                        | Tabela DW             | Transformação                                                                 |
|-------------------------------|----------------------|---------------------------------|-----------------------|-------------------------------------------------------------------------------|
| inscricao_id                  | geral.xlsx           | Inscricao                       | FatoInscricao         | Copiado diretamente (natural key)                                             |
| safra                         | geral.xlsx           | Safra                           | DimSafra              | Padronização “AAAA/AA”, separação em Ano_Inicio e Ano_Fim                     |
| data_inscricao                | geral.xlsx           | DataInscricaoID                 | FatoInscricao / DimTempo | Conversão p/ `date`, vínculo com surrogate key em DimTempo                  |
| data_ultima_edicao            | geral.xlsx           | DataUltEdicaoID                 | FatoInscricao / DimTempo | Conversão p/ `date`, vínculo com surrogate key em DimTempo                  |
| data_semeadura                | geral.xlsx           | DataSemeaduraID                 | FatoInscricao / DimTempo | Conversão p/ `date`, vínculo com surrogate key em DimTempo                  |
| uf                            | geral.xlsx           | Estadual                        | DimLocalidade         | Normalização de siglas UF (valores inválidos tratados via dicionário)         |
| regiao                        | geral.xlsx           | Regional                        | DimLocalidade         | Normalização de texto / dicionário de regiões                                 |
| municipio                     | geral.xlsx           | Municipal                       | DimLocalidade         | Limpeza de acentuação e casing                                                 |
| categoria                     | geral.xlsx           | Categoria                       | DimCategoriaInscricao | Normalização via dicionário                                                    |
| produtor_id                   | cadastro_produtor.db | ProdutorID                      | DimProdutor           | Surrogate key gerado; hash PII para dados sensíveis                           |
| consultor_id                  | cadastro_consultor.db| ConsultorID                     | DimConsultor          | Surrogate key gerado; hash PII para dados sensíveis                           |
| autor_id                      | cadastro_autor.db    | AutorID                         | DimAutor              | Surrogate key gerado; hash PII opcional                                       |
| area_inscrita                 | geral.xlsx           | Area_Inscrita_ha                | DimAreaManejo         | Conversão para `numeric(12,4)`                                                |
| sistema_plantio               | geral.xlsx           | Sistema_Plantio                 | DimAreaManejo         | Padronização textual (ex: “direto”, “Plantio Direto”)                        |
| irrigacao_tipo                | geral.xlsx           | Tipo_Irrigacao                  | DimAreaManejo         | Padronização textual                                                          |
| pratica_conservacao           | geral.xlsx           | Pratica_Conservacao             | DimAreaManejo         | Dicionário de mapeamento                                                      |
| situacao_inscricao            | geral.xlsx           | Situacao_Inscricao              | DimStatusAuditoria    | Padronização de valores, categorização controlada                             |
| produtividade_final_sc_ha     | geral.xlsx           | Produtividade_Final_sc_ha       | FatoInscricao         | Conversão para `numeric(12,4)`                                                |
| custo_producao_reais_ha       | geral.xlsx           | Custo_Producao_Reais_ha         | FatoInscricao         | Conversão para `numeric(12,2)`                                                |
| valor_medio_venda             | geral.xlsx           | Valor_Medio_Venda               | FatoInscricao         | Conversão para `numeric(12,2)`                                                |
| receita_estimadareais_ha (calc)| derivado            | Receita_Estimada_Reais_ha       | FatoInscricao         | Cálculo = Produtividade_Final_sc_ha * Valor_Medio_Venda                       |

<div align="center">
  <sub>Fato 1 </sub>
  <img src="../images/fatos/1.svg" alt="fato 1" width="100%">
  <sup>Fonte: Elaborado pelos autores</sup>
</div>

## FatoGleba

**Descrição**:

&emsp;&emsp;Tabela fato com 1 linha por Inscrição por Safra, trazendo atributos históricos da gleba, métricas de produtividade/custos e dimensões de apoio (safra, produtor, consultor, propriedade, manejo, sanidade, status de auditoria etc.). Além disso, inclui ainda histórico de pragas, doenças, plantas e controles aplicados, com opção de granularidade via tabelas de ponte .

**Granularidade**:

&emsp;&emsp;Uma linha por Inscrição por Safra. Cada linha representa o conjunto de atributos e métricas referentes àquela gleba em determinado ciclo produtivo.

**Medidas**:

`Produtividade_Final_sc_ha`: produtividade em sacas por hectare.

`Custo_Producao_Reais_ha`: custo de produção em R$/ha.

**Chave de referência**:

`Inscricao` (PK da fato)

`Safra`: FK para `DimSafra`.

`DataInscricaoID`: FK para `DimTempo`.

`DataUltEdicaoID`: FK para `DimTempo`.

`LocalidadeID`: FK para `DimLocalidade`.

`CategoriaID`: FK para `DimCategoriaInscricao`.

`ProdutorID`: FK para `DimProdutor`.

`ConsultorID`: FK para `DimConsultor`.

`PropriedadeID`: FK para `DimPropriedade`.

`SafrinhaID`: FK para `DimSafrinha`.

`SoloManejoID`: FK para `DimSoloManejo`.

`NematoideID`: FK para `DimNematoide`.

`ManejoSanitarioID`: FK para `DimManejoSanitario`.

`StatusAuditoriaID`: FK para `DimStatusAuditoria`.

**Data Mapping**

| Campo Fonte                     | Tabela Origem   | Campo DW                     | Tabela DW             | Transformação / Observação                                   |
|---------------------------------|-----------------|------------------------------|-----------------------|-------------------------------------------------------------|
| Inscricao                       | Geral           | Inscricao                    | FatoHistoricoGleba    | Nenhuma (chave natural)                                     |
| Safra                           | Geral           | Safra                        | DimSafra              | Padronização; derivar Ano_Inicio, Ano_Fim                   |
| Data_Inscricao                  | Geral           | DataInscricaoID              | DimTempo              | Conversão para datetime; join FK                           |
| Data_Ultima_Edicao              | Geral           | DataUltEdicaoID              | DimTempo              | Conversão para datetime; join FK                           |
| Nacional/Regional/Estadual/Municipal | Geral     | LocalidadeID                 | DimLocalidade         | Normalização de UF e regiões; join FK                       |
| Categoria                       | Geral           | CategoriaID                  | DimCategoriaInscricao | Normalização de categorias; join FK                         |
| Titulo                          | Geral           | Titulo                       | DimCategoriaInscricao | Limpeza de espaços e casing                                 |
| Patrocinador                    | Geral           | Patrocinador                 | DimCategoriaInscricao | Normalização de texto                                       |
| Id_Produtor                     | Geral           | Id_Produtor                  | DimProdutor           | HashPII, ValidPII; SCD2                                     |
| Id_Consultor                    | Geral           | Id_Consultor                 | DimConsultor          | HashPII, ValidPII; SCD2                                     |
| Nome_Propriedade                | Geral           | Nome_Propriedade             | DimPropriedade        | Deduplicação e normalização                                 |
| Registro_CAR_Proprieade         | Geral           | Registro_CAR_Proprieade      | DimPropriedade        | Padronização de formato                                     |
| Gleba_Inscrita                  | Geral           | Gleba_Inscrita               | DimPropriedade        | Texto normalizado                                           |
| Cidade_Propriedade              | Geral           | Cidade_Propriedade           | DimLocalidade         | Normalização e join FK                                      |
| UF_Propriedade                  | Geral           | Estadual (UF)                | DimLocalidade         | Padronização de UF                                          |
| Regiao_Propriedade              | Geral           | Regiao_Propriedade           | DimLocalidade         | Normalização                                                |
| HISTORICO_GLEBA                 | Geral           | HistoricoGleba_Hash          | FatoHistoricoGleba    | Hash do texto (não armazenar conteúdo integral)              |
| Ano_Semeadura_Safrinha          | Safrinha        | Ano_Semeadura_Safrinha       | DimSafrinha           | Conversão para inteiro                                      |
| Safrinha                        | Safrinha        | Safrinha                     | DimSafrinha           | Mapeamento para domínio fixo (PRIMEIRA/SEGUNDA/TERCEIRA)    |
| Cultura_Safrinha                | Safrinha        | Cultura_Safrinha             | DimSafrinha           | Normalização de valores (SOJA/TRIGO/...)                    |
| Revolvimento_Solo               | Solo            | Revolvimento_Realizado/Ano   | DimSoloManejo         | Se ano ⇒ Realizado=true + Ano_Revolvimento; se NAO ⇒ false  |
| Implemento_Utilizado            | Solo            | Implemento_Utilizado         | DimSoloManejo         | Normalização de catálogo                                    |
| Profundidade_Atingida           | Solo            | Profundidade_Atingida_cm     | DimSoloManejo         | Conversão numérica p/ cm                                    |
| Houve_Nematoide                 | Sanidade        | Houve_Nematoide              | DimNematoide          | Boolean (Sim/Não/NULL)                                      |
| Tipo_de_Nematoide               | Sanidade        | Tipo_de_Nematoide            | DimNematoide          | Categorização                                               |
| Manejos_Utilizados              | Sanidade        | Manejos_Utilizados           | DimManejoSanitario    | Texto padronizado; split opcional em bridge                 |
| Principais_Doencas              | Sanidade        | DoencaID                     | BridgeGlebaDoenca     | Quebra multi-valor, normalização e deduplicação             |
| Tipos_de_Controle_Principais_Doencas | Sanidade | ControleDoencaID             | BridgeGlebaControleDoenca | Quebra multi-valor, normalização e deduplicação       |
| Principais_Plantas_Daninhas     | Sanidade        | PlantaDaninhaID              | BridgeGlebaPlantaDaninha | Idem acima                                               |
| Tipos_de_Controle_Principais_Plantas_Daninhas | Sanidade | ControleDaninhasID | BridgeGlebaControleDaninhas | Idem acima                                           |
| Principais_Pragas               | Sanidade        | PragaID                      | BridgeGlebaPraga      | Idem acima                                                 |
| Tipos_de_Controle_Principais_Pragas | Sanidade    | ControlePragasID             | BridgeGlebaControlePragas | Idem acima                                           |
| Custo_Producao_Reais_ha         | Métricas        | Custo_Producao_Reais_ha      | FatoHistoricoGleba    | Conversão numérica                                          |
| Produtividade_Final_sc_ha        | Métricas        | Produtividade_Final_sc_ha    | FatoHistoricoGleba    | Conversão numérica                                          |
| Situacao_Inscricao              | Status          | Situacao_Inscricao           | DimStatusAuditoria    | Normalização                                                |
| Auditoria_Realizada             | Status          | Auditoria_Realizada          | DimStatusAuditoria    | Boolean                                                     |
| Classificado                    | Status          | Classificado                 | DimStatusAuditoria    | Boolean                                                     |
| Status_Classificacao            | Status          | Status_Classificacao         | DimStatusAuditoria    | Normalização                                                |
| PRODUTIVDD (Campeoes)           | Campeoes        | ProdutividadeCampeao_sc_ha   | DimCampeoes           | Opcional; usado p/ validação                                |

<div align="center">
  <sub>Fato 2 </sub>
  <img src="../images/fatos/2.svg" alt="fato 2" width="100%">
  <sup>Fonte: Elaborado pelos autores</sup>
</div>

## FatoCorrecaoSoloGessagem:

**Descrição**:

&emsp;&emsp;Tabela fato que consolida informações de correção do solo (calagem), gessagem e análises de solo associadas a cada inscrição por safra. O grão da fato é 1 linha por inscrição/safra, com as métricas de produtividade, custo e o status de auditoria/classificação.

**Granularidade**:

&emsp;&emsp;Uma linha por Inscrição por Safra. Cada linha corresponde ao estado de correção e gessagem de uma gleba inscrita.

**Medidas**:

`Produtividade_Final_sc_ha` (quantitativa, contínua)

`Custo_Producao_Reais_ha`(Opcional derivada) 

`Indice_Calagem_kg_sc` = `Dose_Calcario_t_ha` * 1000 / `Produtividade_Final_sc_ha`

**Chaves de Referência**:

`Inscricao` (PK da fato)

`Safra`: FK para `DimSafra`

`DataInscricaoID`, `DataUltEdicaoID`: FK para `DimTempo`

`LocalidadeID`: FK para `DimLocalidade`

`CategoriaID`: FK para `DimCategoriaInscricao`

`ProdutorID`: FK para `DimProdutor`

`ConsultorID`: FK para `DimConsultor`

`StatusAuditoriaID`: FK para `DimStatusAuditoria`

`CorrecaoCalcarioID`: FK para `DimCorrecaoCalcario`

`GessagemID`: FK para `DimGessagem`

`BridgeAnaliseSolo`: FK para `DimAnaliseSolo`                                   

**Data Mapping**:

| Campo Fonte                     | Tabela Origem   | Campo DW                     | Tabela DW                 | Transformação / Observação                          |
|---------------------------------|-----------------|------------------------------|---------------------------|----------------------------------------------------|
| Inscricao                       | Principal       | Inscricao                    | FatoCorrecaoSoloGessagem  | Nenhuma (chave natural)                            |
| Safra                           | Principal       | Safra                        | DimSafra                  | Padronizar formato (ex.: 2019/20)                  |
| Data_Inscricao                  | Principal       | DataInscricaoID              | DimTempo                  | Conversão p/ datetime + join FK                    |
| Data_Ultima_Edicao              | Principal       | DataUltEdicaoID              | DimTempo                  | Conversão p/ datetime + join FK                    |
| Nacional/Regional/UF/Municipio  | Principal       | LocalidadeID                 | DimLocalidade             | Normalização de domínios                           |
| Categoria                       | Principal       | CategoriaID                  | DimCategoriaInscricao     | Normalização de domínio                            |
| Titulo                          | Principal       | Titulo                       | DimCategoriaInscricao     | Limpeza de espaços/casing                          |
| Patrocinador                    | Principal       | Patrocinador                 | DimCategoriaInscricao     | Normalização                                       |
| Id_Produtor                     | Principal       | Id_Produtor                  | DimProdutor               | HashPII, SCD2                                      |
| Id_Consultor                    | Principal       | Id_Consultor                 | DimConsultor              | HashPII, SCD2                                      |
| Dose_Calcario_t_ha              | Correção Solo   | Dose_Calcario_t_ha           | DimCorrecaoCalcario       | Conversão numérica (ton/ha)                        |
| PRNT_%                          | Correção Solo   | PRNT_percent                 | DimCorrecaoCalcario       | Conversão p/ % válido (0–100)                      |
| Tipo_Calcario                   | Correção Solo   | Tipo_Calcario                | DimCorrecaoCalcario       | Normalizar domínio (Calcítico/Dolomítico/Misto)    |
| Metodo_Aplicacao_Calcario       | Correção Solo   | Metodo_Aplicacao_Calcario    | DimCorrecaoCalcario       | Normalização de valores                            |
| Data_Aplic_Calcario             | Correção Solo   | DataAplicCalcarioID          | DimTempo                  | Conversão p/ datetime                              |
| Profundidade_Incorporacao_cm    | Correção Solo   | Profundidade_Incorporacao_cm | DimCorrecaoCalcario       | Conversão numérica (cm)                            |
| Dose_Gesso_t_ha                 | Gessagem        | Dose_Gesso_t_ha              | DimGessagem               | Conversão numérica (ton/ha)                        |
| Fonte_Gesso                     | Gessagem        | Fonte_Gesso                  | DimGessagem               | Normalização                                       |
| Metodo_Aplicacao_Gesso          | Gessagem        | Metodo_Aplicacao_Gesso       | DimGessagem               | Normalização                                       |
| Data_Aplic_Gesso                | Gessagem        | DataAplicGessoID             | DimTempo                  | Conversão p/ datetime                              |
| Camada_0_20, pH, P, K, Ca, Mg…  | Análises Solo   | AnaliseSoloID                | DimAnaliseSolo + Bridge   | Unpivot camadas; múltiplas linhas N:N              |
| Produtividade_Final_sc_ha       | Principal       | Produtividade_Final_sc_ha    | FatoCorrecaoSoloGessagem  | Conversão numérica                                 |
| Custo_Producao_Reais_ha         | Principal       | Custo_Producao_Reais_ha      | FatoCorrecaoSoloGessagem  | Conversão numérica                                 |
| Situacao_Inscricao              | Status          | Situacao_Inscricao           | DimStatusAuditoria        | Normalização                                       |
| Auditoria_Realizada             | Status          | Auditoria_Realizada          | DimStatusAuditoria        | Boolean (Sim/Não)                                  |
| Classificado                    | Status          | Classificado                 | DimStatusAuditoria        | Boolean (Sim/Não)                                  |
| Status_Classificacao            | Status          | Status_Classificacao         | DimStatusAuditoria        | Normalização    

<div align="center">
  <sub>Fato 3 </sub>
  <img src="../images/fatos/3.svg" alt="fato 3" width="100%">
  <sup>Fonte: Elaborado pelos autores</sup>
</div>

## FatoAdubacao

**Descrição**: 

&emsp;&emsp;Essa tabela fato consolida as informações sobre o plano de adubação para cada inscrição por safra. Ela agrega as quantidades totais de nutrientes aplicados, os custos associados e as métricas de produtividade, permitindo análises sobre o impacto da fertilização nos resultados agronômicos e financeiros. O detalhamento de cada aplicação é modelado através de tabelas ponte.

**Granularidade**: 

&emsp;&emsp;Um registro por inscrição em determinada safra.

**Medidas**:

`N_total_kg_ha`: Nitrogênio total aplicado (kg/ha).

`P2O5_total_kg_ha`: Fósforo total (P₂O₅) aplicado (kg/ha).

`K2O_total_kg_ha`: Potássio total (K₂O) aplicado (kg/ha).

`S_total_kg_ha`: Enxofre total aplicado (kg/ha).

`CaO_total_kg_ha`: Cálcio total (CaO) aplicado (kg/ha).

`MgO_total_kg_ha`: Magnésio total (MgO) aplicado (kg/ha).

`B_total_g_ha`: Boro total aplicado (g/ha).

`Zn_total_g_ha`: Zinco total aplicado (g/ha).

`Custo_Adubacao_Reais_ha`: Custo total da adubação por hectare (em reais).

`Produtividade_Final_sc_ha`: Produtividade final em sacas por hectare (replicada para análise).

`Custo_Producao_Reais_ha`: Custo total de produção por hectare (replicada para análise).

**Chaves de referência (SKs e FKs)**:

`Inscricao` (PK da fato)

`Safra`: FK para `DimSafra`

`DataInscricaoID`: FK para `DimTempo`

`DataUltEdicaoID`: FK para `DimTempo`

`DataSemeaduraID`: FK para `DimTempo`

`LocalidadeID`: FK para `DimLocalidade`

`CategoriaID`: FK para `DimCategoriaInscricao`

`ProdutorID`: FK para `DimProdutor`

`ConsultorID`: FK para `DimConsultor`

`StatusAuditoriaID`: FK para `DimStatusAuditoria`

`PlanoAdubacaoID`: FK para `DimPlanoAdubacao`

`IrrigacaoID`: FK para `DimIrrigacao`

**Campos de auditoria**:

`BD_Origem`: Identifica a base de origem dos dados (ex: planilha).

`created_at` / `updated_at`: Metadados de auditoria de criação e atualização do registro.

**Data Mapping**

| Campo Fonte | Tabela Origem | Campo DW | Tabela DW | Transformação / Observação |
|---|---|---|---|---|
| `inscricao_id` | geral.xlsx | `Inscricao` | FatoAdubacao | Copiado diretamente (natural key) |
| `safra` | geral.xlsx | `Safra` | DimSafra | Padronizar `AAAA/AA` e vincular SK |
| `produtor_id` | cadastro_produtor.db | `ProdutorID` | DimProdutor | Gerar SK; HashPII; SCD2 |
| `consultor_id` | cadastro_consultor.db | `ConsultorID` | DimConsultor | Gerar SK; HashPII; SCD2 |
| `tipo_adubacao`, `parcelamento` | adubacao.xlsx | `PlanoAdubacaoID` | DimPlanoAdubacao | Lookup na dimensão e vínculo via SK |
| `irrigacao`, `metodo_irrigacao` | geral.xlsx | `IrrigacaoID` | DimIrrigacao | Lookup na dimensão e vínculo via SK |
| `N_total_kg_ha` | adubacao_aplic.xlsx | `N_total_kg_ha` | FatoAdubacao | Agregação (soma) das aplicações |
| `P2O5_total_kg_ha` | adubacao_aplic.xlsx | `P2O5_total_kg_ha` | FatoAdubacao | Agregação (soma) das aplicações |
| `K2O_total_kg_ha` | adubacao_aplic.xlsx | `K2O_total_kg_ha` | FatoAdubacao | Agregação (soma) das aplicações |
| `custo_adubacao_reais_ha` | custos.xlsx | `Custo_Adubacao_Reais_ha` | FatoAdubacao | Conversão para `numeric(12,2)` |
| `produtividade_final_sc_ha` | geral.xlsx | `Produtividade_Final_sc_ha` | FatoAdubacao | `numeric(12,4)`; replicada para análise |
| `origem_dados` | metadata.xlsx | `BD_Origem` | FatoAdubacao | Registro do sistema/planilha de origem |
| `created_at` / `updated_at` | sistema ETL | `created_at` / `updated_at` | FatoAdubacao | Carimbos gerados pelo ETL |

<div align="center">
  <sub>Fato 4 </sub>
  <img src="../images/fatos/4.svg" alt="fato 4" width="100%">
  <sup>Fonte: Elaborado pelos autores</sup>
</div>

## FatoAgroquimicos:

**Descrição**:

&emsp;&emsp;Tabela fato que consolida o **uso de agroquímicos por inscrição e safra** no Desafio de Máxima Produtividade. A linha agrega as aplicações realizadas ao longo do ciclo, permitindo análises comparativas de **intensidade de uso, custo e resultado agronômico**. Quando necessário detalhar aplicações específicas (produto, alvo, técnica), recomenda-se o uso de uma **bridge de aplicações** (ver nota ao fim).

**Granularidade**:

&emsp;&emsp;**1 registro por Inscrição por Safra**, com métricas agregadas das aplicações.

**Medidas**:

`QtdeAplicacoes`: total de aplicações no ciclo.

`AItotalgha`: soma do ingrediente ativo aplicado (g/ha).

`CustoAgroReaisha`: custo de agroquímicos (R\$/ha).

`QtdeAplicHerbicida`: número de aplicações de herbicidas.

`QtdeAplicFungicida`: número de aplicações de fungicidas.

`QtdeAplicInseticida`: número de aplicações de inseticidas.

`QtdeAplicBiologico`: número de aplicações de biológicos.

`ProdutividadeFinalscha`: produtividade final (sc/ha) *(para análise conjunta)*.
`CustoProducaoReaisha`: custo total de produção (R\$/ha) *(para análise conjunta)*.

**Chaves de referência**

`Inscricao` (PK da fato)

`Safra`: FK para `DimSafra`

`DataInscricaoID`, `DataUltEdicaoID`: FK para `DimTempo`

`LocalidadeID`: FK para `DimLocalidade`

`CategoriaID`: FK para `DimCategoriaInscricao`

`ProdutorID`: FK para `DimProdutor`

`ConsultorID`: FK para `DimConsultor`

`StatusAuditoriaID`: FK para `DimStatusAuditoria`

> **Nota (detalhamento opcional)**: quando o parceiro solicitar nível de **aplicação** (produto, alvo, técnica, clima, estádio), criar a `BridgeAgroAplicacao` com FKs para `DimProdutoAgroquimico`, `DimAlvoBiologico`, `DimTecnicaAplicacao`, `DimClimaAplicacao` e `DimEstadioFenologico`. A fato permanece agregada por inscrição/safra.

**Campos adicionais**

`BDOrigem`: identificação da base/planilha de origem.

`createdat` / `updatedat`: metadados de auditoria (gerados no ETL).

**Data Mapping**

| Campo Fonte                  | Tabela Origem          | Campo DW                     | Tabela DW                   | Transformação / Regra                                    |
| ---------------------------- | ---------------------- | ---------------------------- | --------------------------- | -------------------------------------------------------- |
| inscricaoid                | geral.xlsx             | Inscricao                    | FatoAgroquimicos            | Copiado (chave natural).                                 |
| safra                        | geral.xlsx             | Safra                        | DimSafra                    | Padronizar “AAAA/AA”; derivar AnoInicio/AnoFim.      |
| datainscricao              | geral.xlsx             | DataInscricaoID              | FatoAgroquimicos / DimTempo | `to_date`; join por SK em `DimTempo`.                    |
| dataultimaedicao         | geral.xlsx             | DataUltEdicaoID              | FatoAgroquimicos / DimTempo | `to_date`; join por SK em `DimTempo`.                    |
| uf / regiao / municipio      | geral.xlsx             | LocalidadeID                 | DimLocalidade               | Normalização de UF/Região/Município (casing/acentuação). |
| categoria                    | geral.xlsx             | CategoriaID                  | DimCategoriaInscricao       | Dicionário controlado.                                   |
| produtorid                 | cadastroprodutor.db  | ProdutorID                   | DimProdutor                 | Gerar SK; PII → hash; SCD2.                              |
| consultorid                | cadastroconsultor.db | ConsultorID                  | DimConsultor                | Gerar SK; PII → hash; SCD2.                              |
| situacaoinscricao          | geral.xlsx             | StatusAuditoriaID            | DimStatusAuditoria          | Padronização de domínio.                                 |
| qtdeaplicacoes             | geral.xlsx             | QtdeAplicacoes             | FatoAgroquimicos            | `int`.                                                   |
| aitotalgha             | geral.xlsx             | AItotalgha             | FatoAgroquimicos            | `numeric(12,2)`; tratar nulos/negativos.                 |
| custoagroreaisha       | geral.xlsx             | CustoAgroReaisha       | FatoAgroquimicos            | `numeric(12,2)`; validar faixa (>0).                     |
| qtdeaplicherbicida       | geral.xlsx             | QtdeAplicHerbicida       | FatoAgroquimicos            | `int` (≥0).                                              |
| qtdeaplicfungicida       | geral.xlsx             | QtdeAplicFungicida       | FatoAgroquimicos            | `int` (≥0).                                              |
| qtdeaplicinseticida      | geral.xlsx             | QtdeAplicInseticida      | FatoAgroquimicos            | `int` (≥0).                                              |
| qtdeaplicbiologico       | geral.xlsx             | QtdeAplicBiologico       | FatoAgroquimicos            | `int` (≥0).                                              |
| produtividadefinalscha | geral.xlsx             | ProdutividadeFinalscha | FatoAgroquimicos            | `numeric(12,4)`; padronizar unidade (sc/ha).             |
| custoproducaoreaisha   | geral.xlsx             | CustoProducaoReaisha   | FatoAgroquimicos            | `numeric(12,2)`; consistência com custos do projeto.     |
| origemdados                | metadata.xlsx          | BDOrigem                   | FatoAgroquimicos            | Sinalizar fonte (planilha/sistema).                      |
| createdat / updatedat    | sistema ingestão       | createdat / updatedat    | FatoAgroquimicos            | Carimbos gerados pelo ETL.                               |

<div align="center">
  <sub>Fato 5 </sub>
  <img src="../images/fatos/5.svg" alt="fato 5" width="100%">
  <sup>Fonte: Elaborado pelos autores</sup>
</div>

## FatoImplantacaoAgricola

**Descrição**:

&emsp;&emsp;Tabela fato que registra as decisões e características da implantação agrícola (semeadura, cultivar, população/espacamento, irrigação e insumos associados) para cada inscrição participante do Desafio por safra. Serve para analisar impactos de práticas de implantação sobre produtividade e custo.

**Granularidade**:

&emsp;&emsp;Uma linha por Inscrição + Safra (mesmo grão já aplicado em outras fatos do DW).

**Medidas**:

`Produtividade_Final_sc_ha` — produtividade final em sacas por hectare `(numeric(12,4)`;

`Custo_Producao_Reais_ha` — custo de produção por hectare em reais `(numeric(12,2)`.

**Chaves de referência (SKs e FKs)**:

`Inscricao` (PK da fato)

`Safra`: FK para `DimSafra`

`DataInscricaoID`, `DataUltEdicaoID`: FK para `DimTempo`

`LocalidadeID`: FK para `DimLocalidade`

`CategoriaID`: FK para `DimCategoriaInscricao`

`PropriedadeID`: FK para `DimPropriedadeGleba` 

`ProdutorID`: FK para `DimProdutor`

`ConsultorID`: FK para `DimConsultor`

`StatusAuditoriaID`: FK para `DimStatusAuditoria`

`ImplantacaoID`: FK para `DimImplantacao`

`SementeCultivarID`: FK para `DimSementeCultivar`

`PopulacaoEspacamentoID`: FK para `DimPopulacaoEspacamento`

`IrrigacaoID`: FK para `DimIrrigacao`

**Bridges associados**:

`BridgeFatoTratSemente`: relação N:N com `DimTratamentoSemente` (tratamentos aplicados à semente).

`BridgeFatoFertilizante`: relação N:N com `DimFertilizante` (fertilizantes aplicados, dose e local).

**Campos de auditoria**:

`BD_Origem`: identifica a base de origem dos dados (ex: planilha).

`created_at` / `updated_at`: metadados de auditoria de criação e atualização do registro.

**Data Mapping**

| Campo Fonte                      | Tabela Origem / Observação    | Campo DW                           | Tabela DW                                    | Transformação / Observação                    |
| -------------------------------- | ----------------------------- | ---------------------------------- | -------------------------------------------- | --------------------------------------------- |
| inscricaoid                    | geral.xlsx / formulário       | Inscricao                          | Fatoimplantacaoagricola                  | Copiado (natural key)                         |
| safra                            | geral.xlsx                    | Safra                              | DimSafra                                     | Padronizar `AAAA/AA` → AnoInicio/AnoFim   |
| datainscricao                  | geral.xlsx                    | DataInscricaoID                    | DimTempo                                     | Conversão para `date` → lookup SK DimTempo    |
| dataultimaedicao             | geral.xlsx                    | DataUltEdicaoID                    | DimTempo                                     | Conversão para `date`                         |
| uf / regiao / municipio          | geral.xlsx                    | LocalidadeID                       | DimLocalidade                                | Normalização / join                           |
| categoria                        | geral.xlsx                    | CategoriaID                        | DimCategoriaInscricao                        | Dicionário controlado                         |
| propriedadenome                | geral.xlsx                    | PropriedadeID                      | DimPropriedadeGleba                          | Deduplicação / join por CAR/nome normalizado  |
| produtorid                     | cadastroprodutor.db         | ProdutorID                         | DimProdutor                                  | Gerar SK; HashPII; SCD2                       |
| consultorid                    | cadastroconsultor.db        | ConsultorID                        | DimConsultor                                 | Gerar SK; HashPII; SCD2                       |
| situacaoinscricao              | geral.xlsx                    | StatusAuditoriaID                  | DimStatusAuditoria                           | Normalização de domínio                       |
| metodosemeadura                | implantacao.xlsx / geral.xlsx | ImplantacaoID (via DimImplantacao) | DimImplantacao                               | Normalizar / lookup; gerar SK                 |
| velocidadesemeadorakmh     | implantacao.xlsx              | ImplantacaoID → atributo           | DimImplantacao                               | Conversão numérica (km/h)                     |
| profundidadesemeiocm         | implantacao.xlsx              | ImplantacaoID → atributo           | DimImplantacao                               | Conversão para cm numeric                     |
| palhada                          | implantacao.xlsx              | ImplantacaoID → atributo           | DimImplantacao                               | Normalização (sim/não/unknown)                |
| arranjoespacial                | implantacao.xlsx              | ImplantacaoID → atributo           | DimImplantacao                               | Texto padronizado                             |
| profundidadefertilizantecm   | implantacao.xlsx              | ImplantacaoID → atributo           | DimImplantacao                               | Conversão numérica                            |
| fabricantecultivar             | semente.xlsx / geral.xlsx     | SementeCultivarID                  | DimSementeCultivar                           | Lookup / SK                                   |
| cultivar                         | semente.xlsx                  | SementeCultivarID → atributo       | DimSementeCultivar                           | Normalização                                  |
| tecnologia                       | semente.xlsx                  | SementeCultivarID → atributo       | DimSementeCultivar                           | Normalização                                  |
| populacaoalvoplantasha     | populacao.xlsx                | PopulacaoEspacamentoID             | DimPopulacaoEspacamento                      | Conversão integer                             |
| espacamentolinhascm          | populacao.xlsx                | PopulacaoEspacamentoID → atributo  | DimPopulacaoEspacamento                      | Conversão numérica (cm)                       |
| quantidadesementeskgha     | populacao.xlsx                | PopulacaoEspacamentoID → atributo  | DimPopulacaoEspacamento                      | Conversão numérica (kg/ha)                    |
| emergenciapercent              | populacao.xlsx                | PopulacaoEspacamentoID → atributo  | DimPopulacaoEspacamento                      | Conversão percent numeric                     |
| irrigacao                        | geral.xlsx / implantacao.xlsx | IrrigacaoID                        | DimIrrigacao                                 | Boolean (Sim/Não)                             |
| metodoirrigacao                | geral.xlsx                    | IrrigacaoID → atributo             | DimIrrigacao                                 | Texto padronizado                             |
| laminamm                       | geral.xlsx                    | IrrigacaoID → atributo             | DimIrrigacao                                 | Conversão numérica (mm)                       |
| tratamentossemente (lista)     | geral.xlsx                    | BridgeFatoTratSemente              | BridgeFatoTratSemente → DimTratamentoSemente | Split multi-valor → N\:N (unique constraint)  |
| fertilizantesaplicados (lista) | geral.xlsx                    | BridgeFatoFertilizante             | BridgeFatoFertilizante → DimFertilizante     | Split multi-valor, dosekgha, localaplic |
| produtividadefinalscha     | colheita/geral.xlsx           | ProdutividadeFinalscha       | Fatoimplantacaoagricola                  | numeric(12,4)                                 |
| custoproducaoreaisha       | custos/geral.xlsx             | CustoProducaoReaisha         | Fatoimplantacaoagricola                  | numeric(12,2)                                 |
| origemdados                    | metadata.xlsx                 | BDOrigem                         | Fatoimplantacaoagricola                  | registro de origem                            |
| createdat / updatedat        | sistema ETL                   | createdat / updatedat          | Fatoimplantacaoagricola                  | carimbos gerados pelo ETL                     |

<div align="center">
  <sub>Fato 6 </sub>
  <img src="../images/fatos/6.svg" alt="fato 6" width="100%">
  <sup>Fonte: Elaborado pelos autores</sup>
</div>

## FatoTratamentoSementes

**Descrição:**
&emsp;&emsp;Tabela fato que registra os processos de tratamento de sementes para cada inscrição do Desafio por safra, incluindo características do processo, lotes de sementes, produtos aplicados e inoculantes biológicos. Permite avaliar impactos do tratamento de sementes na produtividade e custo.

**Granularidade:**
&emsp;&emsp;Uma linha por **Inscrição + Safra** (mesmo grão das outras fatos do DW).

**Medidas:**

`Produtividade_Final_sc_ha` — produtividade final em sacas por hectare (`numeric(12,4)`);
`Custo_Producao_Reais_ha` — custo de produção por hectare (`numeric(12,2)`);
`Dose_AI_total_g_100kg` — dose total de ingrediente ativo aplicada no tratamento de sementes (`numeric(12,2)`).

**Chaves de referência (SKs e FKs):**

`Inscricao` (PK da fato)
`Safra`: FK para  `DimSafra`
`DataInscricaoID`, `DataUltEdicaoID`: FK para  `DimTempo`
`LocalidadeID`: FK para  `DimLocalidade`
`CategoriaID`: FK para  `DimCategoriaInscricao`
`ProdutorID`: FK para  `DimProdutor`
`ConsultorID`: FK para  `DimConsultor` 
`PropriedadeID`: FK para  `DimPropriedadeGleba`
`StatusAuditoriaID`: FK para  `DimStatusAuditoria`
`ProcessoTSID`: FK para  `DimProcessoTS`
`SementeLoteID`: FK para  `DimSementeLote`

**Bridges associados:**

`BridgeFatoProdutoTS`: relação N\:N com `DimProdutoAtivo` (produtos usados no tratamento de sementes, dose e unidade).
`BridgeFatoInoculanteTS`: relação N\:N com `DimInoculanteBio` (inoculantes biológicos aplicados, dose e unidade).

**Campos de auditoria**:

`BD_Origem`: identifica a base de origem dos dados (ex: planilha).

`created_at` / `updated_at`: metadados de auditoria de criação e atualização do registro.

**Data Mapping**

| Campo Fonte                  | Tabela Origem / Observação   | Campo DW                     | Tabela DW                                 | Transformação / Observação                   |
| ---------------------------- | ---------------------------- | ---------------------------- | ----------------------------------------- | -------------------------------------------- |
| inscricaoid                | geral.xlsx / formulário      | Inscricao                    | Fatotratamentosementes                | Copiado (natural key)                        |
| safra                        | geral.xlsx                   | Safra                        | DimSafra                                  | Padronizar `AAAA/AA` → AnoInicio/AnoFim  |
| datainscricao              | geral.xlsx                   | DataInscricaoID              | DimTempo                                  | Conversão para `date` → lookup SK DimTempo   |
| dataultimaedicao         | geral.xlsx                   | DataUltEdicaoID              | DimTempo                                  | Conversão para `date`                        |
| uf / regiao / municipio      | geral.xlsx                   | LocalidadeID                 | DimLocalidade                             | Normalização / join                          |
| categoria                    | geral.xlsx                   | CategoriaID                  | DimCategoriaInscricao                     | Dicionário controlado                        |
| propriedadenome            | geral.xlsx                   | PropriedadeID                | DimPropriedadeGleba                       | Deduplicação / join por CAR/nome normalizado |
| produtorid                 | cadastroprodutor.db        | ProdutorID                   | DimProdutor                               | Gerar SK; HashPII; SCD2                      |
| consultorid                | cadastroconsultor.db       | ConsultorID                  | DimConsultor                              | Gerar SK; HashPII; SCD2                      |
| situacaoinscricao          | geral.xlsx                   | StatusAuditoriaID            | DimStatusAuditoria                        | Normalização de domínio                      |
| tratamentosemente / metodo | processots.xlsx            | ProcessoTSID                 | DimProcessoTS                             | Lookup / SK                                  |
| datatratamento             | processots.xlsx            | DataTSID → atributo          | DimProcessoTS                             | Conversão para `date` → SK DimTempo          |
| lotecultivar / peneira     | sementelote.xlsx           | SementeLoteID                | DimSementeLote                            | Normalização e join                          |
| germinaçãopre / vigorpre | sementelote.xlsx           | SementeLoteID → atributo     | DimSementeLote                            | numeric(5,2)                                 |
| germinaçãopos / vigorpos | sementelote.xlsx           | SementeLoteID → atributo     | DimSementeLote                            | numeric(5,2)                                 |
| produtosativos (lista)     | geral.xlsx/processots.xlsx | BridgeFatoProdutoTS          | BridgeFatoProdutoTS → DimProdutoAtivo     | explode multi-valor → N\:N com dose/unidade  |
| inoculantes (lista)          | geral.xlsx/processots.xlsx | BridgeFatoInoculanteTS       | BridgeFatoInoculanteTS → DimInoculanteBio | explode multi-valor → N\:N com dose/unidade  |
| produtividadefinalscha | colheita/geral.xlsx          | ProdutividadeFinalscha | Fatotratamentosementes                | numeric(12,4)                                |
| custoproducaoreaisha   | custos/geral.xlsx            | CustoProducaoReaisha   | Fatotratamentosementes                | numeric(12,2)                                |
| doseaitotalg100kg    | processots.xlsx            | DoseAItotalg100kg    | Fatotratamentosementes                | numeric(12,2)                                |
| observacao                   | processots.xlsx            | Observacao                   | Fatotratamentosementes                | texto livre                                  |
| origemdados                | metadata.xlsx                | BDOrigem                   | Fatotratamentosementes                | registro de origem                           |
| createdat / updatedat    | sistema ETL                  | createdat / updatedat    | Fatotratamentosementes                | carimbos gerados pelo ETL                    |

<div align="center">
  <sub>Fato 7 </sub>
  <img src="../images/fatos/7.svg" alt="fato 7" width="100%">
  <sup>Fonte: Elaborado pelos autores</sup>
</div>

## FatoColheitaCustos

**Descrição**:

&emsp;&emsp;Essa tabela armazena as informações de custos e produtividade associados à colheita, secagem, logística, armazenagem e comercialização. Cada registro representa uma inscrição em determinada safra, detalhando tanto os valores de custos quanto os indicadores de produtividade e rentabilidade.

**Granularidade**:

&emsp;&emsp;Um registro por inscrição em determinada safra, consolidando custos e produtividade da etapa de colheita até a comercialização.

**Medidas**:

`Produtividade_Colheita_sc_ha`: produtividade observada na colheita (sacas por hectare).

`Produtividade_Corrigida13_sc_ha`: produtividade corrigida para 13% de umidade (sacas por hectare).

`Custo_Colheita_RS_ha`: custo da operação de colheita por hectare (em reais).

`Custo_Secagem_RS_ha`: custo da secagem por hectare (em reais).

`Custo_Frete_RS_ha`: custo logístico de transporte/frete por hectare (em reais).

`Custo_Armazenagem_RS_ha`: custo de armazenagem por hectare (em reais).

`Custo_Total_RS_ha`: custo total consolidado por hectare (em reais).

`Custo_Total_RS_sc`: custo total por saca colhida (em reais por saca).

`Receita_Bruta_RS_ha`: receita bruta estimada por hectare (em reais).

`Lucro_Bruto_RS_ha`: lucro bruto estimado por hectare (em reais).

`Margem_Bruta_percent`: margem bruta percentual (%).

**Chaves de referência (SKs e FKs)**:

`Inscricao` (PK da fato)

`Safra`: FK para `DimSafra`.

`DataInscricaoID`: FK para `DimTempo`.

`DataUltEdicaoID`: FK para `DimTempo`.

`LocalidadeID`: FK para `DimLocalidade`.

`CategoriaID`: FK para `DimCategoriaInscricao`.

`ProdutorID`: FK para `DimProdutor`.

`ConsultorID`: FK para `DimConsultor`.

`StatusAuditoriaID`: FK para `DimStatusAuditoria`.

`ColheitaOperacaoID`: FK para `DimColheitaOperacao`.

`SecagemID`: FK para `DimSecagem`.

`LogisticaID`: FK para `DimLogistica`.

`ArmazenagemID`: FK para `DimArmazenagem`.

`ComercializacaoID`: FK para `DimComercializacao`.

**Campos adicionais**:

`BD_Origem`: identifica a base de origem dos dados (ex.: planilha, sistema legado).
`created_at` / `updated_at`: metadados de auditoria de criação e atualização do registro.

**Data Mapping**

| Campo Fonte                        | Tabela Origem          | Campo DW                           | Tabela DW                     | Transformação                                                             |
| ---------------------------------- | ---------------------- | ---------------------------------- | ----------------------------- | ------------------------------------------------------------------------- |
| inscricao_id                      | geral.xlsx             | Inscricao                          | FatoColheitaCustos            | Copiado diretamente (natural key)                                         |
| safra                              | geral.xlsx             | Safra                              | DimSafra                      | Padronização “AAAA/AA”, separação em Ano_Inicio e Ano_Fim               |
| data_inscricao                    | geral.xlsx             | DataInscricaoID                    | FatoColheitaCustos / DimTempo | Conversão p/ `date`, vínculo com surrogate key em DimTempo                |
| data_ultima_edicao               | geral.xlsx             | DataUltEdicaoID                    | FatoColheitaCustos / DimTempo | Conversão p/ `date`, vínculo com surrogate key em DimTempo                |
| uf / regiao / municipio            | geral.xlsx             | LocalidadeID                       | DimLocalidade                 | Normalização de UF, regiões e municípios (casing/acentuação)              |
| categoria                          | geral.xlsx             | CategoriaID                        | DimCategoriaInscricao         | Normalização via dicionário                                               |
| produtor_id                       | cadastro_produtor.db  | ProdutorID                         | DimProdutor                   | Surrogate key gerado; hash PII para dados sensíveis                       |
| consultor_id                      | cadastro_consultor.db | ConsultorID                        | DimConsultor                  | Surrogate key gerado; hash PII para dados sensíveis                       |
| situacao_inscricao                | geral.xlsx             | StatusAuditoriaID                  | DimStatusAuditoria            | Padronização de valores                                                   |
| colheita_operacao                 | geral.xlsx             | ColheitaOperacaoID                 | DimColheitaOperacao           | Normalização e padronização textual                                       |
| secagem                            | geral.xlsx             | SecagemID                          | DimSecagem                    | Padronização de categorias de secagem                                     |
| logistica                          | geral.xlsx             | LogisticaID                        | DimLogistica                  | Padronização textual                                                      |
| armazenagem                        | geral.xlsx             | ArmazenagemID                      | DimArmazenagem                | Padronização textual                                                      |
| comercializacao                    | geral.xlsx             | ComercializacaoID                  | DimComercializacao            | Padronização textual                                                      |
| produtividade_colheita_sc_ha    | geral.xlsx             | Produtividade_Colheita_sc_ha    | FatoColheitaCustos            | Conversão para `numeric(12,4)`                                            |
| produtividade_corrigida13_sc_ha | geral.xlsx             | Produtividade_Corrigida13_sc_ha | FatoColheitaCustos            | Conversão para `numeric(12,4)`                                            |
| custo_colheita_rs_ha            | geral.xlsx             | Custo_Colheita_RS_ha            | FatoColheitaCustos            | Conversão para `numeric(12,2)`                                            |
| custo_secagem_rs_ha             | geral.xlsx             | Custo_Secagem_RS_ha             | FatoColheitaCustos            | Conversão para `numeric(12,2)`                                            |
| custo_frete_rs_ha               | geral.xlsx             | Custo_Frete_RS_ha               | FatoColheitaCustos            | Conversão para `numeric(12,2)`                                            |
| custo_armazenagem_rs_ha         | geral.xlsx             | Custo_Armazenagem_RS_ha         | FatoColheitaCustos            | Conversão para `numeric(12,2)`                                            |
| custo_total_rs_ha               | geral.xlsx             | Custo_Total_RS_ha               | FatoColheitaCustos            | Soma derivada dos custos por hectare                                      |
| custo_total_rs_sc               | geral.xlsx             | Custo_Total_RS_sc               | FatoColheitaCustos            | Cálculo derivado (Custo_Total_RS_ha / Produtividade_Colheita_sc_ha) |
| receita_bruta_rs_ha             | geral.xlsx             | Receita_Bruta_RS_ha             | FatoColheitaCustos            | Conversão para `numeric(12,2)`                                            |
| lucro_bruto_rs_ha               | derivado               | Lucro_Bruto_RS_ha               | FatoColheitaCustos            | Receita_Bruta_RS_ha - Custo_Total_RS_ha                             |
| margem_bruta_percent             | derivado               | Margem_Bruta_percent             | FatoColheitaCustos            | Lucro_Bruto_RS_ha / Receita_Bruta_RS_ha * 100                      |
| origem_dados                      | metadata.xlsx          | BD_Origem                         | FatoColheitaCustos            | Registro do sistema/planilha de origem                                    |
| created_at / updated_at          | sistema ingestão       | created_at / updated_at          | FatoColheitaCustos            | Gerados automaticamente pelo processo ETL                                 |

<div align="center">
  <sub>Fato 8 </sub>
  <img src="../images/fatos/8.svg" alt="fato 8" width="100%">
  <sup>Fonte: Elaborado pelos autores</sup>
</div>

# Tabelas De Dimensão 

## DimSafra
Representa a safra agrícola de referência, com período de início e fim.

**Atributos Relevantes**: 

  `Safra`, `Ano_Inicio`, `Ano_Fim`, `Descricao`.

**Hierarquias**: Ano_Inicio, Ano_Fim, Safra.

## DimTempo
Calendário conformado para padronização de datas de eventos e registros.

**Atributos Relevantes**: 
  
  `Data`, `Ano`, `Mes`, `Dia`, `Trimestre`.

**Hierarquias**: Ano, Trimestre, Mes, Dia.

## DimLocalidade
Estrutura geográfica da inscrição (nacional, regional, estadual, municipal).

**Atributos Relevantes**: 
  
  `Nacional`, `Regional`, `Estadual`, `Municipal`.

**Hierarquias**: Nacional, Regional, Estadual, Municipal.

## DimCategoriaInscricao
Classificação da inscrição por categoria, título e patrocinador.

**Atributos Relevantes**: 

  `Categoria`, `Titulo`, `Patrocinador`.

**Hierarquias**: Categoria, Titulo, Patrocinador.

## DimProdutor
Identificação do produtor responsável pela inscrição (com SCD2 e anonimização).

**Atributos Relevantes**: 

  `Id_Produtor`, `HashPII`, `ValidPII`.

**Hierarquias**: Não aplicável.

## DimConsultor
Identificação do consultor técnico associado à inscrição (com SCD2 e anonimização).

**Atributos Relevantes**: 

  `Id_Consultor`, `HashPII`, `ValidPII`.

**Hierarquias**: Não aplicável.

## DimStatusAuditoria
Estado de auditoria e classificação da inscrição no processo.

**Atributos Relevantes**: 

  `Situacao_Inscricao`, `Auditoria_Realizada`, `Classificado`, `Status_Classificacao`.

**Hierarquias**: Situacao_Inscricao, Auditoria_Realizada, Status_Classificacao.

## DimPropriedadeGleba
Identificação da propriedade agrícola e gleba inscrita.

**Atributos Relevantes**: 

  `Nome_Propriedade`, `Registro_CAR`, `Gleba_Inscrita`, `UF`, `Regiao`.

**Hierarquias**: Regiao, UF, Propriedade, Gleba.

## DimSafrinha
Informações sobre cultivos de safrinha (1ª, 2ª ou 3ª safra) associados à inscrição.

**Atributos Relevantes**: 

  `Safrinha`, `Ano_Semeadura`, `Cultura`.

**Hierarquias**: Ano_Semeadura, Safrinha, Cultura.

## DimSoloManejo
Registro de práticas de revolvimento e manejo físico do solo.

**Atributos Relevantes**: 

  `Revolvimento_Realizado`, `Ano_Revolvimento`, `Implemento_Utilizado`, `Profundidade_cm`.

**Hierarquias**: Ano_Revolvimento, Tipo_Revolvimento, Implemento_Utilizado.

## DimNematoide
Identificação da presença e tipo de nematoides na gleba.

**Atributos Relevantes**: 

  `Houve_Nematoide`, `Tipo_de_Nematoide`.

**Hierarquias**: Não aplicável.

## DimManejoSanitario
Registro das práticas de manejo sanitário adotadas na gleba.

**Atributos Relevantes**: 

  `Manejos_Utilizados`.

**Hierarquias**: Não aplicável.

## DimCorrecaoCalcario
Informações sobre a aplicação de calcário na gleba.

**Atributos Relevantes**: 
  
  `Dose_Calcario_t_ha`, `PRNT_percent`, `Tipo_Calcario`, `Metodo_Aplicacao_Calcario`, `Profundidade_Incorporacao_cm`, `DataAplicCalcarioID`.

**Hierarquias**: Tipo_Calcario, Metodo_Aplicacao_Calcario, DataAplicCalcarioID.

## DimGessagem
Informações sobre a aplicação de gesso agrícola na gleba.

**Atributos Relevantes**: 

  `Dose_Gesso_t_ha`, `Fonte_Gesso`, `Metodo_Aplicacao_Gesso`, `DataAplicGessoID`.

**Hierarquias**: Fonte_Gesso, Metodo_Aplicacao_Gesso, DataAplicGessoID.

## DimAnaliseSolo
Resultados laboratoriais das análises de solo por camada.

**Atributos Relevantes**: 

  Camada, pH, P, K, Ca, Mg, Al, H+Al, CTC, MO, V%, S.

**Hierarquias**: Camada.

## DimImplantacao

**Atributos Relevantes:**

  `ImplantacaoID` (SK), `Metodo_Semeadura`, `Velocidade_Semeadora_km_h`, `Profundidade_Semeio_cm`, `Palhada`, `Arranjo_Espacial`, `Sistema_Distribuicao`, `Abertura_de_Sulco`, `Profundidade_Fertilizante_cm`, `DataSemeaduraID` (FK → DimTempo).

**Hierarquias:** MétodoSemeadura → Implemento/Arranjo → Atributos operacionais.

## DimSementeCultivar

**Atributos Relevantes:**

  `SementeCultivarID`, `Fabricante_Cultivar`, `Cultivar`, `Tecnologia`, `Tamanho_Semente`, `Germinacao_percent`, `Vigor_percent`, `Utilizou_Refugio`, `Fabricante_Cultivar_Refugio`, `Cultivar_Refugio`, `Inoculante`, `Tratamento_Padrao`.

**Hierarquias:** Fabricante → Cultivar → Tecnologia.

## DimPopulacaoEspacamento

**Atributos Relevantes:**

  `PopulacaoEspacamentoID`, `Populacao_Alvo_plantas_ha`, `Espacamento_Linhas_cm`, `Quantidade_Sementes_kg_ha`, `Emergencia_percent`.

**Hierarquias:** Densidade → Espacamento → Emergência.

## DimIrrigacao

**Atributos Relevantes:**

  `IrrigacaoID`, `Irrigacao` (boolean), `Metodo_Irrigacao`, `Lamina_mm`.

**Hierarquias:** Método → Intensidade (laminamm).

## DimTratamentoSemente

**Atributos Relevantes:** `TratamentoSementeID`, `Nome`.

**Uso:** populada via catálogo; utilizada pela `BridgeFatoTratSemente`.

## DimFertilizante

**Atributos Relevantes:** `FertilizanteID`, `Nome`, `Tipo`.

**Uso:** populada via catálogo; utilizada pela `BridgeFatoFertilizante`.

## DimProcessoTS

**Atributos Relevantes:**

  `ProcessoTSID` (SK), `Tratamento_Semente`, `Realizou_TS`, `Local_TS`, `Metodo_Aplicacao`,
  `Volume_Calda_L_100kg`, `Tempo_Secagem_min`, `Equipamento`, `Polimero`,
  `DataTSID` (FK → DimTempo).

**Hierarquia:** Tratamento → Método → Detalhes do processo.

## DimSementeLote

**Atributos Relevantes:**

  `SementeLoteID`, `Cultivar`, `Lote`, `Peneira`,
  `Peso_1000_Sementes_g`, `Germinacao_pre_percent`, `Vigor_pre_percent`,
  `Germinacao_pos_percent`, `Vigor_pos_percent`.

**Hierarquia :** Cultivar → Lote → Peneira.

## DimProdutoAtivo

**Atributos Relevantes:**

  `ProdutoAtivoID`, `Nome_Comercial`, `Classe`, `Ingrediente_Ativo`, `Fabricante`.

**Uso:** popular via catálogo, referenciado na `BridgeFatoProdutoTS`.

## DimInoculanteBio

**Atributos Relevantes:**

  `InoculanteBioID`, `Nome`, `Tipo`, `Concentração`, `Fabricante`.

**Uso:** popular via catálogo, referenciado na `BridgeFatoInoculanteTS`.

## DimEstadioFenologico

**Atributos Relevantes**: 

  `EstadioFenologicoID`, `Estadio`, `Descricao`

**Hierarquias**: Estadio → Descricao

## DimTecnicaAplicacao

**Atributos Relevantes**: 

  `TecnicaAplicacaoID`, `Metodo_Aplicacao`, `Equipamento`, `Bico`, `Classe_Gota`, `VolumeCalda_L_ha`, `Pressao_bar`, `Velocidade_km_h`

**Hierarquias**: Método de Aplicação → Equipamento → Bico

## DimClimaAplicacao

**Atributos Relevantes**: 

  `ClimaAplicacaoID`, `Temperatura_C`, `Umidade_percent`, `Vento_km_h`

**Hierarquias**: Não aplicável (atributos independentes de contexto climático)

## DimMecanismoAcao

**Atributos Relevantes**: 

  `MecanismoAcaoID`, `Comitê`, `Codigo`, `Descricao`

**Hierarquias**: Comitê → Código → Descrição

## DimProdutoAgroquimico

**Atributos Relevantes**: 
  
  `ProdutoAgroID`, `Nome_Comercial`, `Classe`, `Ingrediente_Ativo`, `Formulacao`, `Concentracao`, `Fabricante`, `MecanismoAcaoID`

**Hierarquias**:

  * **Classificação**: química: Ingrediente_Ativo → Classe → Nome_Comercial

  * **Mecanismo de ação**: MecanismoAcaoID → Nome_Comercial

## DimAlvoBiologico

**Atributos Relevantes**: 

  `AlvoID`, `Tipo`, `Nome`

**Hierarquias**:
  * **Classificação biológica**: Tipo → Nome

## DimPlanoAdubacao

**Atributos Relevantes**:

  `PlanoAdubacaoID`, `Tipo_Adubacao`, `Possui_Plantio`, `Possui_Cobertura`, `Possui_Fertirrigacao`, `Parcelamento`.

**Hierarquias**: Tipo_Adubacao → Parcelamento.

## DimFertilizante

**Atributos Relevantes**:

  `FertilizanteID`, `Nome_Comercial`, `Tipo`, `Fabricante`, `Densidade_kg_L`.

**Hierarquias**: Fabricante → Tipo → Nome_Comercial.

## DimNutriente

**Atributos Relevantes**:

  `NutrienteID`, `Nome`, `Unidade`.

**Hierarquias**: Não aplicável.

# Bridges (N\:N)

## BridgeFatoTratSemente

**Descrição:** ponte N\:N entre `Fato_implantacao_agricola (Inscricao, Safra)` e `DimTratamentoSemente`.

**Chave única:** `(Inscricao, Safra, TratamentoSementeID)` para evitar duplicidade.

**Uso ETL:** explode de campos multi-valor para inserir linhas únicas na bridge.

## BridgeFatoFertilizante

**Descrição:** ponte N\:N entre `Fato_implantacao_agricola` e `DimFertilizante`.

**Atributos adicionais:** `Dose_kg_ha`, `Local_Aplicacao` (por item).

**Chave única:** `(Inscricao, Safra, FertilizanteID)`.

## BridgeFatoProdutoTS

**Descrição:** ponte N\:N entre `Fato_tratamento_sementes (Inscricao, Safra)` e `DimProdutoAtivo`.

**Atributos adicionais:** `Dose`, `Unidade`.

**Chave única:** `(Inscricao, Safra, ProdutoAtivoID)`.

## BridgeFatoInoculanteTS

**Descrição:** ponte N\:N entre `Fato_tratamento_sementes` e `DimInoculanteBio`.

**Atributos adicionais:** `Dose`, `Unidade`.

**Chave única:** `(Inscricao, Safra, InoculanteBioID)`.

## BridgeAplicacaoAdubo

**Descrição:** Ponte N:N que detalha cada aplicação de adubo, conectando a `FatoAdubacao` com informações sobre o momento, local e método da aplicação.

**Atributos adicionais:** `Tipo_Aplicacao`, `Local_Aplicacao`, `Metodo_Aplicacao`, `Equipamento`, `Parcela`, `Momento_Aplicacao`, `Estadio_Fenologico`, `DataAplicacaoID`.

**Chave única:** `(Inscricao, Safra, AplicacaoID)`.

## BridgeAplicacaoProduto

**Descrição:** Ponte N:N que conecta uma aplicação específica (`AplicacaoID`) aos fertilizantes (`DimFertilizante`) utilizados nela.

**Atributos adicionais:** `Dose`, `Unidade`, `Custo_Reais_ha`.

**Chave única:** `(AplicacaoID, FertilizanteID)`.

## BridgeAplicacaoNutriente

**Descrição:** Ponte N:N que detalha a quantidade de cada nutriente (`DimNutriente`) fornecida em uma aplicação específica (`AplicacaoID`). Geralmente derivada da `BridgeAplicacaoProduto`.

**Atributos adicionais:** `Quantidade`, `Unidade`.

**Chave única:** `(AplicacaoID, NutrienteID)`.

# Transformações ETL:

## Extração:
- Dados provenientes de 01-Inscricao_Cadastro_2016a2024.xlsx (inscrição, safra, datas, métricas e atributos de manejo).

## Datas:
- Converter campos de datas para date.

## Safra:
- Padronizar formato (2019/20).
- Separar em Ano_Inicio e Ano_Fim.

## Localidade (UF, Região, Município):
- Normalizar texto (remover espaços/acentuação, uniformizar casing) e Corrigir valores inválidos.

## Categorias (Plantio, Irrigação, Conservação, Situação):
- Padronização via dicionários controlados
Conversões de categóricos para booleanos quando aplicável (ex: sim/não para true/false).

## Métricas Numéricas:
- Conversão de tipos para numeric (definindo escala e precisão).
- Verificação de ranges válidos (ex: produtividade > 0, custos > 0).
Tratamento de outliers extremos.

## Joins e integrações:
- Vincular inscrição (inscricao_id) com dimensões de Produtor, Consultor, Autor.
- Relacionar safra e datas com dimensões de referência (DimSafra, DimTempo).
- Relacionar atributos de localização, categoria e manejo com suas respectivas dimensões.

## Deduplicação e Regras de Chave
- Chave natural: inscricao_id + safra.
- Surrogate keys: geradas para todas as dimensões (ex: DimProdutor, DimConsultor,).
- Deduplicação nas dimensões antes da carga (ex: mesmo produtor não pode gerar múltiplos registros se dados forem iguais).

## Padronizações gerais
- Unidades: produtividade em sc/ha, custos e receita em R$/ha (definidas como padrão).
- Datas: formato ISO (YYYY-MM-DD).
- Booleanos: representados como true/false em vez de “Sim/Não”.
- Textos categóricos: casing padronizado (capitalizado ou minúsculo, conforme dicionário).
