import pandas as pd
from datetime import datetime
from custom_scripts.implantacaoAgricola.transform import DataTransformer

def test_clean_data():
    df = pd.DataFrame({
        "col1": [1, None, 3],
        "col2": ["a", None, "c"]
    })
    transformer = DataTransformer(b"", "file.csv")
    transformer.df = df
    transformer._clean_data()
    df_clean = transformer.df

    assert df_clean.isnull().sum().sum() == 0
    assert df_clean.loc[1, "col1"] == 0
    assert df_clean.loc[1, "col2"] == ""

def test_normalize_strings():
    df = pd.DataFrame({
        "col1": [" a ", "B", "c"]
    })
    transformer = DataTransformer(b"", "file.csv")
    transformer.df = df
    transformer._normalize_strings()
    df_norm = transformer.df

    assert df_norm.loc[0, "col1"] == "A"
    assert df_norm.loc[1, "col1"] == "B"

def test_mark_invalid_records():
    df = pd.DataFrame({
        "inscricao": [1, None],
        "id_produtor": [2, 2],
        "nome_produtor": ["X", None],
        "safra": [2020, 2021]
    })
    transformer = DataTransformer(b"", "file.csv")
    transformer.df = df
    transformer._mark_invalid_records()
    df_invalid = transformer.df

    assert df_invalid["is_invalid"].tolist() == [False, True]


def test_clean_data():
    data = b"col1,col2\n1,a\n,\n3,c"
    transformer = DataTransformer(data, "file.csv")
    transformer._load_data()
    transformer._clean_data()
    assert transformer.df.isnull().sum().sum() == 0
    assert transformer.df.loc[1, "col1"] == 0
    assert transformer.df.loc[1, "col2"] == ""


def test_normalize_strings():
    data = b"col1\n a \nB\nc"
    transformer = DataTransformer(data, "file.csv")
    transformer._load_data()
    transformer._normalize_strings()
    assert transformer.df.loc[0, "col1"] == "A"
    assert transformer.df.loc[1, "col1"] == "B"


def test_mark_invalid_records():
    data = b"inscricao,id_produtor,nome_produtor,safra\n1,2,X,2020\n,2,,2021"
    transformer = DataTransformer(data, "file.csv")
    transformer._load_data()
    transformer._mark_invalid_records()
    assert transformer.df["is_invalid"].tolist() == [False, True]

def test_transform_csv():
    data = b"inscricao;id_produtor;nome_produtor;safra;colunaoriginal\n1;2;X;2020;abc"
    transformer = DataTransformer(data, "file.csv")
    records = transformer.transform()
    assert len(records) == 1
    assert "timestamp" in records[0]
    assert "value" in records[0]