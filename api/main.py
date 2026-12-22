from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal

app = FastAPI(
    title="API Demonstrativa - Rede Raizes do Nordeste",
    description="API acadêmica para demonstrar testes de qualidade de software.",
    version="1.0.0"
)

class PedidoNovo(BaseModel):
    cliente: str = Field(min_length=2, max_length=100)
    unidade: str = Field(min_length=2, max_length=80)
    valor: float = Field(gt=0)
    forma_pagamento: Literal["PIX", "CARTAO", "DINHEIRO"]

PEDIDOS = {
    1001: {
        "pedidoId": 1001,
        "cliente": "Maria da Silva",
        "unidade": "Unidade Recife",
        "status": "RECEBIDO",
        "valor": 59.90,
        "forma_pagamento": "PIX"
    }
}

@app.get("/")
def inicio():
    return {"sistema": "Rede Raizes do Nordeste", "api": "online", "versao": "1.0.0"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/api/pedidos")
def listar_pedidos():
    return list(PEDIDOS.values())

@app.get("/api/pedidos/{pedido_id}")
def consultar_pedido(pedido_id: int):
    pedido = PEDIDOS.get(pedido_id)
    if pedido is None:
        raise HTTPException(status_code=404, detail="Pedido nao encontrado")
    return pedido

@app.post("/api/pedidos", status_code=201)
def criar_pedido(novo: PedidoNovo):
    novo_id = max(PEDIDOS.keys(), default=1000) + 1
    pedido = {
        "pedidoId": novo_id,
        **novo.model_dump(),
        "status": "RECEBIDO"
    }
    PEDIDOS[novo_id] = pedido
    return pedido
