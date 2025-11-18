CREATE OR REPLACE VIEW fato_implantacao_agricola AS
SELECT
    -- Chave Primária da Fato
    JSONExtractString(pd.value, 'Inscricao') AS inscricao,
    JSONExtractString(pd.value, 'Safra') AS safra,

    -- Chaves Estrangeiras (Foreign Keys) para as Dimensões
    ds.safra AS safra_fk,
    di.implantacao_id AS implantacao_id_fk,
    dpe.populacaoespacamento_id AS populacao_espacamento_id_fk,
    dsc.sementecultivar_id AS semente_cultivar_id_fk,
    dl.localidade_id AS localidade_id_fk,
    dci.categoria_id AS categoria_inscricao_id_fk,
    dp.produtor_id AS produtor_id_fk,
    dc.consultor_id AS consultor_id_fk,
    dsa.status_auditoria_id AS status_auditoria_id_fk,
    dprop.propriedade_id AS propriedade_id_fk,
    dt_insc.data AS data_inscricao_fk,
    dt_edit.data AS data_ultima_edicao_fk,

    -- Métricas (FATOS)
    toFloat64OrZero(JSONExtractString(pd.value, 'Produtividade_Final_sc_ha')) AS produtividade_final_sc_ha,
    toFloat64OrZero(JSONExtractString(pd.value, 'Custo_Producao_Reais_ha')) AS custo_producao_reais_ha,

    -- Metadados
    JSONExtractString(pd.value, 'BD_Origem') AS bd_origem,
    now() AS created_at,
    now() AS updated_at

FROM pipeline_db.processed_data AS pd
-- JOINs para buscar as chaves estrangeiras (IDs) das dimensões
LEFT JOIN dim_safra AS ds ON ds.safra = JSONExtractString(pd.value, 'Safra')
LEFT JOIN dim_implantacao AS di ON
    di.arranjo_espacial = JSONExtractString(pd.value, 'Arranjo_Espacial') AND
    di.sistema_distribuicao = JSONExtractString(pd.value, 'Sistema_Distribuicao') AND
    di.profundidade_semeio_cm = toFloat64OrZero(JSONExtractString(pd.value, 'Profundidade_Semeadura')) AND
    di.velocidade_semeadora_km_h = toFloat64OrZero(JSONExtractString(pd.value, 'Velocidade_Semeadura_km_ha')) AND
    di.abertura_de_sulco = JSONExtractString(pd.value, 'Abertura_de_Sulco') AND
    di.profundidade_fertilizante_cm = toFloat64OrZero(JSONExtractString(pd.value, 'Profundidade_Fertilizante')) AND
    di.data_semeadura = toDateOrNull(JSONExtractString(pd.value, 'Data_Semeadura'))
LEFT JOIN dim_populacao_espacamento AS dpe ON
    dpe.populacao_alvo_plantas_ha = toInt32OrZero(JSONExtractString(pd.value, 'Populacao_Almejadas_plantas_ha')) AND
    dpe.espacamento_linhas_cm = toFloat64OrZero(JSONExtractString(pd.value, 'Espacamento_Entre_Linhas_cm')) AND
    dpe.quantidade_sementes_kg_ha = toFloat64OrZero(JSONExtractString(pd.value, 'Quantidade_Sementes_kg_ha'))
LEFT JOIN dim_semente_cultivar AS dsc ON
    dsc.fabricante_cultivar = JSONExtractString(pd.value, 'Fabricante_Cultivar') AND
    dsc.cultivar = JSONExtractString(pd.value, 'Cultivar') AND
    dsc.tamanho_semente = JSONExtractString(pd.value, 'Tamanho_Semente')
LEFT JOIN dim_localidade AS dl ON
    dl.nacional = JSONExtractBool(pd.value, 'Nacional') AND
    dl.regional = JSONExtractString(pd.value, 'Regional') AND
    dl.estadual = JSONExtractString(pd.value, 'Estadual') AND
    dl.municipal = JSONExtractString(pd.value, 'Municipal')
LEFT JOIN dim_categoria_inscricao AS dci ON
    dci.categoria = JSONExtractString(pd.value, 'Categoria') AND
    dci.titulo = JSONExtractString(pd.value, 'Titulo') AND
    dci.patrocinador = JSONExtractString(pd.value, 'Patrocinador')
LEFT JOIN dim_produtor AS dp ON dp.id_produtor = JSONExtractString(pd.value, 'Id_Produtor')
LEFT JOIN dim_consultor AS dc ON dc.id_consultor = JSONExtractString(pd.value, 'Id_Consultor')
LEFT JOIN dim_status_auditoria AS dsa ON
    dsa.situacao_inscricao = JSONExtractString(pd.value, 'Situacao_Inscricao') AND
    dsa.auditoria_realizada = JSONExtractBool(pd.value, 'Auditoria_Realizada') AND
    dsa.classificado = JSONExtractBool(pd.value, 'Classificado') AND
    dsa.status_classificacao = JSONExtractString(pd.value, 'Status_Classificacao')
LEFT JOIN dim_propriedade AS dprop ON
    dprop.nome_propriedade = JSONExtractString(pd.value, 'Nome_Propriedade') AND
    dprop.registro_car = JSONExtractString(pd.value, 'Registro_CAR') AND
    dprop.cidade_propriedade = JSONExtractString(pd.value, 'Cidade_Propriedade') AND
    dprop.uf_propriedade = JSONExtractString(pd.value, 'UF_Propriedade')
LEFT JOIN dim_tempo AS dt_insc ON dt_insc.data = toDateOrNull(JSONExtractString(pd.value, 'Data_Inscricao'))
LEFT JOIN dim_tempo AS dt_edit ON dt_edit.data = toDateOrNull(JSONExtractString(pd.value, 'Data_Ultima_Edicao'))

-- Filtro para esta fato específica
WHERE pd.source_file LIKE '%Implantacao%';