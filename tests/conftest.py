import pytest
from fastapi.testclient import TestClient

from main import app, Base, get_db
from tests.database_test import motor_teste, sobrescreve_db


@pytest.fixture(scope="function")
def api_client():
    Base.metadata.create_all(bind=motor_teste)
    app.dependency_overrides[get_db] = sobrescreve_db

    yield TestClient(app)

    Base.metadata.drop_all(bind=motor_teste)
    app.dependency_overrides.clear()


@pytest.fixture(scope="function")
def item_no_banco(api_client):
    novo_item = {
        "nome": "Teclado Mecânico RGB",
        "preco": 349.90,
        "estoque": 12,
        "ativo": True,
    }

    res = api_client.post("/produtos", json=novo_item)
    assert res.status_code == 201, (
        f"Falha ao inserir item de teste: {res.status_code} | {res.text}"
    )

    return res.json()
