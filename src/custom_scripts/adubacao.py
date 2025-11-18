import pandas as pd
from io import BytesIO
from datetime import datetime
import json

class AdubacaoProcessor:
    def __init__(self, file_data: bytes, file_path: str):
        self.file_data = file_data
        self.file_path = file_path
        self.df = self._load_file()

    def _load_file(self) -> pd.DataFrame:
        """Carrega o arquivo CSV ou Excel em DataFrame pandas"""
        if self.file_path.endswith((".xlsx", ".xls")):
            df = pd.read_excel(BytesIO(self.file_data))
        else:
            df = pd.read_csv(BytesIO(self.file_data), sep=";")

        # padroniza nomes das colunas
        df.columns = df.columns.str.strip().str.lower()

        # adiciona timestamp se não existir
        if "timestamp" not in df.columns:
            df["timestamp"] = datetime.utcnow()

        return df

    def clean_data(self):
        """Limpa valores inválidos e preenche NaN"""
        for col in self.df.columns:
            if self.df[col].dtype == "O":
                self.df[col] = self.df[col].replace(
                    ["#N/D", "NÃO SEI", "******"], ""
                ).fillna("")
            else:
                self.df[col] = self.df[col].fillna(0)
        return self

    def normalize_strings(self):
        """Padroniza strings para capitalização e remove espaços extras"""
        str_cols = self.df.select_dtypes(include="object").columns
        for col in str_cols:
            self.df[col] = self.df[col].astype(str).str.strip().str.title()
        return self

    def mark_invalid_records(self):
        """Cria coluna is_invalid para registros com campos obrigatórios faltando"""
        obrigatorias = [
            "inscricao", "id_produtor", "nome_produtor",
            "safra", "nome_propriedade", "cidade_propriedade", "uf_propriedade",
            "tipo_adubacao", "nitrogenio", "fosforo", "potacio", "outros_nutrientes",
            "fabricante", "nome_comercial", "dose", "unidade", "modo_aplicacao",
            "dias_antes_semeadura", "dias_apos_semeadura", "estadio_fenologico",
            "momento_aplicacao", "custo_producao_reais_ha", "produtividade_final_sc_ha"
        ]
        self.df["is_invalid"] = self.df[obrigatorias].apply(
            lambda row: any(
                (val in [None, "", 0]) if not isinstance(val, (int, float)) else pd.isnull(val)
                for val in row
            ),
            axis=1
        )
        return self

    def to_clickhouse_records(self):
        """Transforma o DataFrame em registros compatíveis com ClickHouse"""
        records = []
        for _, row in self.df.iterrows():
            record = {
                "timestamp": row.get("timestamp", datetime.utcnow()),
                "value": json.dumps(row.drop("timestamp").to_dict(), ensure_ascii=False)
            }
            records.append(record)
        return records

    def process(self):
        """Executa todo o pipeline de transformação"""
        return (
            self.clean_data()
            .normalize_strings()
            .mark_invalid_records()
            .to_clickhouse_records()
        )
