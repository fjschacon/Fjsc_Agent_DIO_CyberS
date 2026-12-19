# 🧪 Quarentena — pasta de varredura

Coloque aqui códigos **suspeitos** que você quer que o agente analise com a skill `code-triage` (somente leitura).

## Cuidados antes de colocar um arquivo aqui

- Prefira fazer isso **dentro de uma máquina virtual**, sem rede ou em Host-Only.
- **Nunca dê dois cliques** nem rode os arquivos desta pasta.
- Para scripts, acrescente `.txt` no fim do nome (ex.: `suspeito.py.txt`). Assim nem você nem o Windows executam por engano.
- O antivírus pode apagar o arquivo: isso é ele fazendo o trabalho dele. Não desative o antivírus do computador do trabalho.

## Organização: uma pasta por tipo de ameaça

```
quarentena/
├── keylogger/
│   ├── keylogger.py.txt     ← amostras, sempre com .txt no fim
│   └── analise.md           ← o que é, como funciona, linha a linha, como se defender
├── ransomware/
│   ├── ransoware.py.txt
│   └── analise.md
└── <outro-tipo>/
```

- Cada amostra nova vai para a pasta do **tipo** dela (keylogger, ransomware, trojan, phishing…). Se o tipo ainda não existir, o agente cria a pasta, com o seu "sim".
- O `analise.md` de cada pasta é o **arquivo de consulta** daquele tipo: o agente atualiza a cada nova amostra analisada (com hash, data e explicação linha a linha).
- O relatório de cada **trabalho** (cliente, data, o que foi feito, progresso) fica em `arsenal/casos/` e aponta para cá.

## Como pedir

- `analise a pasta quarentena/ e me diga se tem algo malicioso`
- `o arquivo quarentena/suspeito.py.txt é malicioso? explique linha a linha`

## ⚠️ Privacidade

Nada desta pasta vai para o GitHub (só este README).
