import pandas as pd
from io import BytesIO
from datetime import datetime
import json


class PlanilhaProcessor:
    def __init__(self, file_data: bytes, file_path: str):
        self.file_data = file_data
        self.file_path = file_path
        self.df = self._load_file()

    def _load_file(self) -> pd.DataFrame:
        """Carrega a planilha em DataFrame pandas"""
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
        """Padroniza strings para maiúsculas sem espaços extras"""
        str_cols = self.df.select_dtypes(include="object").columns
        for col in str_cols:
            # Handle NaN values first
            self.df[col] = self.df[col].fillna("")
            # Clean up strings and convert to uppercase, preserving empty strings
            self.df[col] = self.df[col].astype(str).apply(
                lambda x: x.strip().upper() if x.strip() else ""
            )
        return self

    def mark_invalid_records(self):
        """Cria coluna is_invalid para registros com campos obrigatórios faltando"""
        obrigatorias = ["inscricao", "id_produtor", "nome_produtor", "safra"]
        # Check for both null values and empty strings
        is_empty = lambda x: pd.isna(x) | (x == "") if x.dtype == "O" else pd.isna(x)
        self.df["is_invalid"] = False
        for col in obrigatorias:
            self.df["is_invalid"] |= is_empty(self.df[col])
        return self
        return self

    def to_clickhouse_records(self):
        """Transforma o DataFrame em registros compatíveis com ClickHouse"""
        records = []
        for _, row in self.df.iterrows():
            record = {
                "timestamp": row.get("timestamp", datetime.utcnow()),
                "value": json.dumps(row.drop("timestamp").to_dict(), ensure_ascii=False),
            }
            records.append(record)
        return records

    def process(self):
        """Executa o pipeline completo de transformação"""
        return (
            self.clean_data()
            .normalize_strings()
            .mark_invalid_records()
            .to_clickhouse_records()
        )
