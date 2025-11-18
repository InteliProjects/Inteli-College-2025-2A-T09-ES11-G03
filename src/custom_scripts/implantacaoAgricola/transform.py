import pandas as pd
from io import BytesIO
from datetime import datetime
import json
import requests

class DataTransformer:
    def __init__(self, file_data: bytes, file_path: str):
        self.file_data = file_data
        self.file_path = file_path
        self.df = None

    def _load_data(self):
        if self.file_path.endswith((".xlsx", ".xls")):
            self.df = pd.read_excel(BytesIO(self.file_data))
        else:
            self.df = pd.read_csv(BytesIO(self.file_data), sep=";")

    def _standardize_columns(self):
        self.df.columns = self.df.columns.str.strip().str.lower()
        self.df = self.df.rename(
            columns={"colunaoriginal": "coluna_tratada", "ano": "ano"},
            errors="ignore"
        )

    def _ensure_timestamp(self):
        if "timestamp" not in self.df.columns:
            self.df["timestamp"] = datetime.utcnow()

    def _clean_data(self):
        for col in self.df.columns:
            if self.df[col].dtype == "O":
                self.df[col] = self.df[col].fillna("")
            else:
                self.df[col] = self.df[col].fillna(0)

    def _normalize_strings(self):
        str_cols = self.df.select_dtypes(include="object").columns
        for col in str_cols:
            self.df[col] = self.df[col].astype(str).str.strip().str.upper()

    def _mark_invalid_records(self):
        required_cols = ["inscricao", "id_produtor", "nome_produtor", "safra"]
        existing_cols = [col for col in required_cols if col in self.df.columns]
        if existing_cols:  # só cria se colunas existirem
            self.df["is_invalid"] = self.df[existing_cols].isnull().any(axis=1)
        else:
            self.df["is_invalid"] = False

    def transform(self) -> list[dict]:
        self._load_data()
        self._standardize_columns()
        self._ensure_timestamp()
        self._clean_data()
        self._normalize_strings()
        self._mark_invalid_records()

        records = []
        for _, row in self.df.iterrows():
            record = {
                "timestamp": row.get("timestamp", datetime.utcnow()),
                "value": json.dumps(row.drop("timestamp").to_dict())
            }
            records.append(record)

        return records

