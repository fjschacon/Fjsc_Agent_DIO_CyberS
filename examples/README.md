# Exemplos de laboratório

Código **vulnerável de propósito**, criado só para testar o agente de AppSec. Não use em sistemas reais.

| Arquivo | O que é |
|---------|---------|
| [`app.py`](app.py) | Login simples com banco SQLite. A consulta é montada juntando o que a pessoa digitou (falha proposital). |
| [`criar_banco.py`](criar_banco.py) | Cria o banco de testes com dois usuários fictícios. |

## Como preparar

No Windows use `py`; no Linux/Mac, `python3`:

```bash
py examples/criar_banco.py
py examples/app.py
```

Teste primeiro com credenciais válidas e inválidas, para ver o comportamento normal. Depois peça ao agente a análise de segurança do `app.py` (veja o [README principal](../README.md)).
