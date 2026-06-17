import pytest
from fastapi.testclient import TestClient


# Teste 1 — listar com banco vazio retorna []
def test_listar_banco_vazio(api_client):
    res = api_client.get("/produtos")
    assert res.status_code == 200
    assert res.json() == []


# Teste 2 — criar produto retorna 201 e verifica campos
def test_criar_produto(api_client):
    novo = {
        "nome": "Cadeira Gamer",
        "preco": 350.00,
        "estoque": 2,
        "ativo": True,
    }
    res = api_client.post("/produtos", json=novo)
    assert res.status_code == 201
    dados = res.json()
    assert dados["nome"] == "Cadeira Gamer"
    assert dados["preco"] == 350.00
    assert dados["estoque"] == 2
    assert dados["ativo"] is True
    assert "id" in dados


# Teste 3 — produto criado aparece na listagem
def test_produto_aparece_na_listagem(api_client):
    novo = {
        "nome": "Monitor 4K",
        "preco": 4000.00,
        "estoque": 10,
        "ativo": True,
    }
    api_client.post("/produtos", json=novo)
    res = api_client.get("/produtos")
    assert res.status_code == 200
    nomes = [p["nome"] for p in res.json()]
    assert "Monitor 4K" in nomes


# Teste 4 — buscar por id retorna 200 e dados corretos
def test_buscar_produto_por_id(api_client, item_no_banco):
    id_criado = item_no_banco["id"]
    res = api_client.get(f"/produtos/{id_criado}")
    assert res.status_code == 200
    assert res.json()["id"] == id_criado
    assert res.json()["nome"] == item_no_banco["nome"]


# Teste 5 — buscar id inexistente retorna 404
def test_buscar_produto_inexistente(api_client):
    res = api_client.get("/produtos/99999")
    assert res.status_code == 404


# Teste 6 — deletar produto retorna 204
def test_deletar_produto(api_client, item_no_banco):
    id_criado = item_no_banco["id"]
    res = api_client.delete(f"/produtos/{id_criado}")
    assert res.status_code == 204


# Teste 7 — deletar e confirmar com GET que sumiu
def test_deletar_e_confirmar_remocao(api_client, item_no_banco):
    id_criado = item_no_banco["id"]
    api_client.delete(f"/produtos/{id_criado}")
    res = api_client.get(f"/produtos/{id_criado}")
    assert res.status_code == 404


# Teste 8 — deletar id inexistente retorna 404
def test_deletar_produto_inexistente(api_client):
    res = api_client.delete("/produtos/99999")
    assert res.status_code == 404


# Teste 9 — payloads inválidos retornam 422
@pytest.mark.parametrize("payload_invalido", [
    {"nome": "",        "preco": 100.0, "estoque": 1, "ativo": True},
    {"nome": "Produto", "preco": -5.0,  "estoque": 1, "ativo": True},
    {"nome": "Produto", "preco": 0.0,   "estoque": 1, "ativo": True},
    {"nome": "Produto", "preco": 100.0, "estoque": -1, "ativo": True},
])
def test_criar_produto_payload_invalido(api_client, payload_invalido):
    res = api_client.post("/produtos", json=payload_invalido)
    assert res.status_code == 422


# Teste 10 — isolamento: produto criado num teste não aparece em outro
def test_isolamento_banco_limpo(api_client):
    res = api_client.get("/produtos")
    assert res.status_code == 200
    assert res.json() == []