import pytest
import pandas as pd
from datetime import datetime
import json
from io import BytesIO
from custom_scripts.adubacao import AdubacaoProcessor  


class TestAdubacaoProcessor:
    @pytest.fixture
    def sample_file(self):
        """Cria um arquivo Excel fictício em memória para os testes"""
        df = pd.DataFrame({
            "Inscricao": [1, 2, None],
            "Id_Produtor": [10, None, 30],
            "Nome_Produtor": ["João", "Maria", None],
            "Safra": [2020, 2021, None],
            "Nome_Propriedade": ["Fazenda A", "Fazenda B", None],
            "Cidade_Propriedade": ["São Paulo", "#N/D", "Rio de Janeiro"],
            "UF_Propriedade": ["SP", "MG", None],
            "Tipo_Adubacao": ["Quimica", None, "Organica"],
            "Nitrogenio": [10, 0, 5],
            "Fosforo": [5, 0, 2],
            "Potacio": [3, 0, 1],
            "Outros_Nutrientes": ["S", "", "K"],
            "Fabricante": ["Yara", "", "Bayer"],
            "Nome_Comercial": ["Urea", "", "Biofert"],
            "Dose": [100, 0, 50],
            "Unidade": ["kg/ha", "", "kg/ha"],
            "Modo_Aplicacao": ["Solo", "", "Solo"],
            "Dias_Antes_Semeadura": [5, 0, 3],
            "Dias_Apos_Semeadura": [0, 0, 1],
            "Estadio_Fenologico": ["V2", "", "V3"],
            "Momento_Aplicacao": ["Pré-plantio", "", "Pós-plantio"],
            "Custo_Producao_Reais_ha": [1500, 0, 1200],
            "Produtividade_Final_sc_ha": [60, 0, 50]
        })
        buffer = BytesIO()
        df.to_excel(buffer, index=False)
        return buffer.getvalue()

    def test_load_file(self, sample_file):
        """Teste se o arquivo é carregado corretamente"""
        processor = AdubacaoProcessor(sample_file, "teste.xlsx")
        assert isinstance(processor.df, pd.DataFrame)
        assert "inscricao" in processor.df.columns 

    def test_clean_data(self, sample_file):
        """Teste se valores inválidos são tratados"""
        processor = AdubacaoProcessor(sample_file, "teste.xlsx")
        processor.clean_data()
        assert "#N/D" not in processor.df.values
        assert processor.df.isnull().sum().sum() == 0 

    def test_normalize_strings(self, sample_file):
        """Teste se strings foram normalizadas"""
        processor = AdubacaoProcessor(sample_file, "teste.xlsx")
        processor.clean_data().normalize_strings()
        str_cols = processor.df.select_dtypes(include="object").columns
        for col in str_cols:
            assert processor.df[col].str[0].str.isupper().all() or processor.df[col].eq("").all()

    def test_mark_invalid_records(self, sample_file):
        """Teste se registros inválidos foram marcados"""
        processor = AdubacaoProcessor(sample_file, "teste.xlsx")
        processor.clean_data().normalize_strings().mark_invalid_records()
        assert "is_invalid" in processor.df.columns
        assert processor.df["is_invalid"].iloc[-1] is True

    def test_to_clickhouse_records(self, sample_file):
        """Teste se registros são exportados para formato ClickHouse"""
        processor = AdubacaoProcessor(sample_file, "teste.xlsx")
        records = processor.process()
        assert isinstance(records, list)
        assert isinstance(records[0], dict)
        assert "timestamp" in records[0]
        assert "value" in records[0]
        json.loads(records[0]["value"])