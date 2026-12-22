# Plano de teste de desempenho - JMeter

Objetivo: observar o comportamento da API demonstrativa sob carga controlada.

Cenario sugerido:
- Requisicao: GET http://127.0.0.1:8000/api/pedidos/1001
- Usuarios virtuais: iniciar com 5; depois 10 e 20.
- Ramp-up: 5 segundos.
- Duracao: 60 segundos.
- Validacoes: taxa de erro, tempo medio, mediana, percentil 90 e requisicoes por segundo.

Estes valores sao uma proposta academica de teste, nao resultados medidos nem requisitos oficiais do negocio.
Executar somente em ambiente local/de teste, nunca contra sistemas de terceiros sem autorizacao.
