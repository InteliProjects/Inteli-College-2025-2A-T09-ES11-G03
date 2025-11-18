import pytest
import requests


def fetch_requsição():
    #Função que pega metadados simulados de uma API pública (para uso com pytest-recording).
    url = "https://jsonplaceholder.typicode.com/posts/1"
    resp = requests.get(url)
    return resp.json()


@pytest.mark.vcr()
def test_fetch_metadata():
    result = fetch_requsição()
    assert "id" in result
    assert result["id"] == 1
    assert "title" in result
