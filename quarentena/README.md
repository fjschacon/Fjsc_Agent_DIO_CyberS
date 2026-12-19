# 🧪 Quarentena — pasta de varredura

Coloque aqui códigos **suspeitos** que você quer que o agente analise com a skill `code-triage` (somente leitura).

## Cuidados antes de colocar um arquivo aqui

- Prefira fazer isso **dentro de uma máquina virtual**, sem rede ou em Host-Only.
- **Nunca dê dois cliques** nem rode os arquivos desta pasta.
- Para scripts, acrescente `.txt` no fim do nome (ex.: `suspeito.py.txt`). Assim nem você nem o Windows executam por engano.
- O antivírus pode apagar o arquivo: isso é ele fazendo o trabalho dele. Não desative o antivírus do computador do trabalho.

## Organização: tipo de ameaça → variantes

```
quarentena/
├── keylogger/
│   ├── README.md                        ← visão geral do tipo + tabela comparando as variantes
│   ├── variante-01-captura-local/
│   │   ├── keylogger.py.txt             ← amostra (sempre .txt)
│   │   └── analise.md                   ← linha a linha, defesa específica
│   └── variante-02-envio-por-email/
│       ├── keylogger_email.py.txt
│       └── analise.md                   ← destaca o que ela faz A MAIS que as outras
└── ransomware/
    ├── README.md
    └── variante-01-criptografia-local/
        ├── ransoware.py.txt
        └── analise.md
```

- **Uma pasta por tipo** (keylogger, ransomware, trojan, phishing…), sem repetir pastas.
- **Uma subpasta por variante** (`variante-NN-<o-que-a-diferencia>`): cada código diferente que aparecer vira uma variante nova.
- O `README.md` do tipo resume todas as variantes numa tabela e diz **o que muda de uma para outra** e **qual defesa cobre cada diferença**.
- O relatório de cada **trabalho** (cliente, data, progresso) fica em `arsenal/casos/` e aponta para a variante.

## Como pedir

- `analise a pasta quarentena/ e me diga se tem algo malicioso`
- `o arquivo quarentena/suspeito.py.txt é malicioso? explique linha a linha`

## ⚠️ Privacidade

Nada desta pasta vai para o GitHub (só este README).
