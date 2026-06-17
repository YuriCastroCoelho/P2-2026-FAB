from tests.conftest import api_client, item_no_banco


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


def test_listar_produtos(api_client):
    res = api_client.get("/produtos")
    assert res.status_code == 200
    assert isinstance(res.json(), list)


def test_buscar_produto_por_id(api_client, item_no_banco):
    id_criado = item_no_banco["id"]
    res = api_client.get(f"/produtos/{id_criado}")
    assert res.status_code == 200
    assert res.json()["id"] == id_criado
    assert res.json()["nome"] == item_no_banco["nome"]


def test_buscar_produto_inexistente(api_client):
    res = api_client.get("/produtos/99999")
    assert res.status_code == 404


def test_deletar_produto(api_client, item_no_banco):
    id_criado = item_no_banco["id"]
    res = api_client.delete(f"/produtos/{id_criado}")
    assert res.status_code == 204


def test_deletar_produto_inexistente(api_client):
    res = api_client.delete("/produtos/99999")
    assert res.status_code == 404


def test_criar_produto_preco_invalido(api_client):
    invalido = {
        "nome": "Produto Inválido ou Fora de Estoque",
        "preco": -10.0,
        "estoque": 1,
        "ativo": True,
    }
    res = api_client.post("/produtos", json=invalido)
    assert res.status_code == 422


def test_criar_produto_vazio(api_client):
    invalido = {
        "nome": "",
        "preco": 150.0,
        "estoque": 10,
        "ativo": True,
    }
    res = api_client.post("/produtos", json=invalido)
    assert res.status_code == 422