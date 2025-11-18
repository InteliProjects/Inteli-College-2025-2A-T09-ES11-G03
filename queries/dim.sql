-- Dimensao: dim_safra
CREATE OR REPLACE VIEW dim_safra AS
SELECT DISTINCT
    JSONExtractString(value, 'Safra') AS safra,
    toInt32(substring(JSONExtractString(value, 'Safra'), 1, 4)) AS ano_inicio,
    toInt32(substring(JSONExtractString(value, 'Safra'), 6, 4)) AS ano_fim,
    JSONExtractString(value, 'Safra') AS descricao
FROM pipeline_db.processed_data
WHERE JSONExtractString(value, 'Safra') != '';

-- Dimensao: dim_tempo
CREATE OR REPLACE VIEW dim_tempo AS
SELECT
    toDate(d.data) AS data,
    toYear(toDate(d.data)) AS ano,
    toMonth(toDate(d.data)) AS mes,
    toDayOfMonth(toDate(d.data)) AS dia,
    toQuarter(toDate(d.data)) AS trimestre
FROM
(
    SELECT DISTINCT JSONExtractString(value, 'Data_Inscricao') AS data FROM pipeline_db.processed_data WHERE toDateOrNull(JSONExtractString(value, 'Data_Inscricao')) IS NOT NULL
    UNION DISTINCT
    SELECT DISTINCT JSONExtractString(value, 'Data_Ultima_Edicao') AS data FROM pipeline_db.processed_data WHERE toDateOrNull(JSONExtractString(value, 'Data_Ultima_Edicao')) IS NOT NULL
    UNION DISTINCT
    SELECT DISTINCT JSONExtractString(value, 'Data_Semeadura') AS data FROM pipeline_db.processed_data WHERE toDateOrNull(JSONExtractString(value, 'Data_Semeadura')) IS NOT NULL
) AS d;

-- Dimensao: dim_localidade
CREATE OR REPLACE VIEW dim_localidade AS
SELECT DISTINCT
    row_number() OVER () AS localidade_id,
    JSONExtractBool(value, 'Nacional') AS nacional,
    JSONExtractString(value, 'Regional') AS regional,
    JSONExtractString(value, 'Estadual') AS estadual,
    JSONExtractString(value, 'Municipal') AS municipal
FROM pipeline_db.processed_data;

-- Dimensao: dim_categoria_inscricao
CREATE OR REPLACE VIEW dim_categoria_inscricao AS
SELECT DISTINCT
    row_number() OVER () AS categoria_id,
    JSONExtractString(value, 'Categoria') AS categoria,
    JSONExtractString(value, 'Titulo') AS titulo,
    JSONExtractString(value, 'Patrocinador') AS patrocinador
FROM pipeline_db.processed_data;

-- Dimensao: dim_produtor
CREATE OR REPLACE VIEW dim_produtor AS
SELECT DISTINCT
    row_number() OVER () AS produtor_id,
    JSONExtractString(value, 'Id_Produtor') AS id_produtor,
    -- CORREÇÃO: Convertendo o hash binário para string hexadecimal legível
    lower(hex(MD5(JSONExtractString(value, 'Nome_Produtor')))) AS hash_pii,
    JSONExtractString(value, 'Nome_Produtor') != '' AS valid_pii
FROM pipeline_db.processed_data;

-- Dimensao: dim_consultor
CREATE OR REPLACE VIEW dim_consultor AS
SELECT DISTINCT
    row_number() OVER () AS consultor_id,
    JSONExtractString(value, 'Id_Consultor') AS id_consultor,
    -- CORREÇÃO: Convertendo o hash binário para string hexadecimal legível
    lower(hex(MD5(JSONExtractString(value, 'Nome_Consultor')))) AS hash_pii,
    JSONExtractString(value, 'Nome_Consultor') != '' AS valid_pii
FROM pipeline_db.processed_data;

-- Dimensao: dim_status_auditoria
CREATE OR REPLACE VIEW dim_status_auditoria AS
SELECT DISTINCT
    row_number() OVER () AS status_auditoria_id,
    JSONExtractString(value, 'Situacao_Inscricao') AS situacao_inscricao,
    JSONExtractBool(value, 'Auditoria_Realizada') AS auditoria_realizada,
    JSONExtractBool(value, 'Classificado') AS classificado,
    JSONExtractString(value, 'Status_Classificacao') AS status_classificacao
FROM pipeline_db.processed_data;

-- Dimensao: dim_propriedade
CREATE OR REPLACE VIEW dim_propriedade AS
SELECT DISTINCT
    row_number() OVER () AS propriedade_id,
    JSONExtractString(value, 'Nome_Propriedade') AS nome_propriedade,
    JSONExtractString(value, 'Registro_CAR') AS registro_car,
    toFloat64OrZero(JSONExtractString(value, 'Gleba_Inscrita')) AS gleba_inscrita,
    JSONExtractString(value, 'Cidade_Propriedade') AS cidade_propriedade,
    JSONExtractString(value, 'UF_Propriedade') AS uf_propriedade,
    JSONExtractString(value, 'Regiao_Propriedade') AS regiao_propriedade
FROM pipeline_db.processed_data;

-- Dimensao: dim_implantacao
CREATE OR REPLACE VIEW dim_implantacao AS
SELECT DISTINCT
    row_number() OVER () AS implantacao_id,
    JSONExtractString(value, 'Arranjo_Espacial') AS arranjo_espacial,
    JSONExtractString(value, 'Sistema_Distribuicao') AS sistema_distribuicao,
    toFloat64OrZero(JSONExtractString(value, 'Profundidade_Semeadura')) AS profundidade_semeio_cm,
    toFloat64OrZero(JSONExtractString(value, 'Velocidade_Semeadura_km_ha')) AS velocidade_semeadora_km_h,
    JSONExtractString(value, 'Abertura_de_Sulco') AS abertura_de_sulco,
    toFloat64OrZero(JSONExtractString(value, 'Profundidade_Fertilizante')) AS profundidade_fertilizante_cm,
    toDateOrNull(JSONExtractString(value, 'Data_Semeadura')) AS data_semeadura
FROM pipeline_db.processed_data;

-- Dimensao: dim_semente_cultivar
CREATE OR REPLACE VIEW dim_semente_cultivar AS
SELECT DISTINCT
    row_number() OVER () AS sementecultivar_id,
    JSONExtractString(value, 'Fabricante_Cultivar') AS fabricante_cultivar,
    JSONExtractString(value, 'Cultivar') AS cultivar,
    JSONExtractString(value, 'Tamanho_Semente') AS tamanho_semente,
    toFloat64OrZero(JSONExtractString(value, 'Vigor_Semente')) AS vigor_percent,
    toFloat64OrZero(JSONExtractString(value, 'Germinacao_Semente')) AS germinacao_percent,
    JSONExtractBool(value, 'Utilizou_Refugio') AS utilizou_refugio,
    JSONExtractString(value, 'Fabricante_Cultivar_Refugio') AS fabricante_cultivar_refugio,
    JSONExtractString(value, 'Cultivar_Refugio') AS cultivar_refugio
FROM pipeline_db.processed_data;

-- Dimensao: dim_populacao_espacamento
CREATE OR REPLACE VIEW dim_populacao_espacamento AS
SELECT DISTINCT
    row_number() OVER () AS populacaoespacamento_id,
    toInt32OrZero(JSONExtractString(value, 'Populacao_Almejadas_plantas_ha')) AS populacao_alvo_plantas_ha,
    toFloat64OrZero(JSONExtractString(value, 'Espacamento_Entre_Linhas_cm')) AS espacamento_linhas_cm,
    toFloat64OrZero(JSONExtractString(value, 'Quantidade_Sementes_kg_ha')) AS quantidade_sementes_kg_ha
FROM pipeline_db.processed_data;