from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)

def test_health_retorna_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_consultar_pedido_existente():
    response = client.get("/api/pedidos/1001")
    assert response.status_code == 200
    body = response.json()
    assert body["pedidoId"] == 1001
    assert body["status"] == "RECEBIDO"

def test_consultar_pedido_inexistente():
    response = client.get("/api/pedidos/99999999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Pedido nao encontrado"

def test_criar_pedido_valido():
    payload = {
        "cliente": "Joao Teste",
        "unidade": "Unidade Natal",
        "valor": 35.5,
        "forma_pagamento": "PIX"
    }
    response = client.post("/api/pedidos", json=payload)
    assert response.status_code == 201
    assert response.json()["status"] == "RECEBIDO"

def test_criar_pedido_com_valor_invalido():
    payload = {
        "cliente": "Joao Teste",
        "unidade": "Unidade Natal",
        "valor": -10,
        "forma_pagamento": "PIX"
    }
    response = client.post("/api/pedidos", json=payload)
    assert response.status_code == 422
