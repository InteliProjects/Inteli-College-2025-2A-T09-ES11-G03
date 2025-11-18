import pytest
import pandas as pd
from datetime import datetime
import json
from io import BytesIO
from custom_scripts.tratamento_semente import PlanilhaProcessor  


class TestPlanilhaProcessor:
    @pytest.fixture
    def sample_file(self):
        """Cria um arquivo Excel fictício em memória para os testes"""
        df = pd.DataFrame({
            "Inscricao": [1, 2, None],
            "Id_Produtor": [10, None, 30],
            "Nome_Produtor": ["João", "Maria", None],
            "Safra": [2020, 2021, None],
            "Cidade_Propriedade": ["São Paulo", "#N/D", "Rio de Janeiro"]
        })
        buffer = BytesIO()
        df.to_excel(buffer, index=False)
        return buffer.getvalue()

    def test_load_file(self, sample_file):
        """Teste se o arquivo é carregado corretamente"""
        processor = PlanilhaProcessor(sample_file, "teste.xlsx")
        assert isinstance(processor.df, pd.DataFrame)
        assert "inscricao" in processor.df.columns 

    def test_clean_data(self, sample_file):
        """Teste se valores inválidos são tratados"""
        processor = PlanilhaProcessor(sample_file, "teste.xlsx")
        processor.clean_data()
        assert "#N/D" not in processor.df.values
        assert processor.df.isnull().sum().sum() == 0 

    def test_normalize_strings(self, sample_file):
        """Teste se strings foram normalizadas"""
        processor = PlanilhaProcessor(sample_file, "teste.xlsx")
        processor.clean_data().normalize_strings()
        assert all(processor.df["cidade_propriedade"].str.isupper())

    def test_mark_invalid_records(self, sample_file):
        """Teste se registros inválidos foram marcados"""
        processor = PlanilhaProcessor(sample_file, "teste.xlsx")
        processor.clean_data().normalize_strings().mark_invalid_records()
        assert "is_invalid" in processor.df.columns
        assert processor.df["is_invalid"].iloc[-1] is True

    def test_to_clickhouse_records(self, sample_file):
        """Teste se registros são exportados para formato ClickHouse"""
        processor = PlanilhaProcessor(sample_file, "teste.xlsx")
        records = processor.process()
        assert isinstance(records, list)
        assert isinstance(records[0], dict)
        assert "timestamp" in records[0]
        assert "value" in records[0]
        json.loads(records[0]["value"])