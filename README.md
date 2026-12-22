# Projeto Multidisciplinar - Qualidade de Software
## Rede Raizes do Nordeste

Este repositorio contem uma API demonstrativa e artefatos de teste para fins academicos. A API nao representa um sistema comercial em producao e utiliza dados ficticios em memoria.

## Requisitos
- Windows 11
- Python 3.10 ou superior
- Postman (opcional, para executar a colecao visualmente)

## Executar a API
Na raiz do projeto:
```powershell
.\.venv\Scripts\python.exe -m uvicorn api.main:app --reload
```
API: http://127.0.0.1:8000
Documentacao interativa: http://127.0.0.1:8000/docs

## Executar testes automatizados
Abra outro PowerShell na raiz do projeto:
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r api\requirements.txt
$env:PYTHONPATH = (Get-Location).Path
py -m pytest -v
```

## Executar pelo Postman
1. Inicie a API.
2. Importe `postman/QA-Raizes-do-Nordeste.postman_collection.json`.
3. Execute a colecao.
4. Registre os resultados reais e capturas em `evidencias/`.

## Endpoints
- GET `/health`: disponibilidade.
- GET `/api/pedidos`: lista pedidos.
- GET `/api/pedidos/1001`: consulta pedido existente.
- GET `/api/pedidos/99999999`: exemplo de pedido inexistente (404).
- POST `/api/pedidos`: cria pedido em memoria (201); valor deve ser maior que zero.

## Limites
- Os dados ficam somente em memoria e sao reiniciados quando a API reinicia.
- Nao existe banco de dados, autenticacao, gateway de pagamento ou integracao real.
- A API e local; o endereco 127.0.0.1 nao fica acessivel ao professor pela internet.
- O plano JMeter e uma proposta de execucao; nao e evidencia de teste executado.
- Nao declare testes como executados sem rodar e guardar os resultados verdadeiros.

## Estrutura
- `api/`: API demonstrativa.
- `tests/`: testes automatizados com pytest.
- `postman/`: colecao Postman.
- `jmeter/`: plano de desempenho.
- `evidencias/`: capturas e relatorios reais.
- `documentacao/`: diagramas e documentos complementares.
