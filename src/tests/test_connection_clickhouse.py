import pytest
from clickhouse_driver import Client

@pytest.fixture
def clickhouse_client():
    client = Client("localhost:8123") 
    return client

def test_clickhouse_insert_select(clickhouse_client):
    clickhouse_client.execute("CREATE DATABASE IF NOT EXISTS test_db")
    clickhouse_client.execute("""
        CREATE TABLE IF NOT EXISTS test_db.test_table (
            id UInt32,
            nome String
        ) ENGINE = Memory
    """)

    # Inserção
    clickhouse_client.execute(
        "INSERT INTO test_db.test_table (id, nome) VALUES",
        [(1, "Luigi"), (2, "Otávio")]
    )

    # Consulta
    result = clickhouse_client.execute("SELECT * FROM test_db.test_table ORDER BY id")

    assert result == [(1, "Luigi"), (2, "Otávio")]