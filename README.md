# 🛡️ Fjsc Agent DIO CyberS

> Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) em **cibersegurança de aplicações (AppSec)**: um mentor que analisa vulnerabilidades em código do jeito que um profissional de segurança faria.

Projeto final do **Bootcamp Santander – Cibersegurança do Zero à Prática** (DIO).

> 🚧 **Status: em construção.** A base do agente já está no repositório. A especialização (skill, conhecimento e persona de segurança) está sendo montada passo a passo, junto com as aulas do módulo *GuardAI*.

---

## 📌 Sobre o projeto

O DIO Agent original é um mentor de estudos. Neste projeto ele é **evoluído para um mentor de cibersegurança**, sem treinar nenhum modelo: o agente aprende apenas pelo que está escrito nos arquivos do projeto (`AGENTS.md`, persona, conhecimento e skills).

O enunciado oficial do desafio está em [`docs/enunciado-oficial.md`](docs/enunciado-oficial.md).

## 🧩 O que será entregue

| Item | Situação |
|------|----------|
| Skill de análise de vulnerabilidades | ⏳ a fazer |
| Arquivo de conhecimento com fundamentos de segurança | ⏳ a fazer |
| Trecho de persona voltado para segurança | ⏳ a fazer |
| Registro da skill na tabela do `AGENTS.md` | ⏳ a fazer |
| Demonstração com código vulnerável (analisar, explicar, corrigir e reanalisar) | ⏳ a fazer |
| Melhoria escolhida e prints dos testes | ⏳ a fazer |

## 📁 Estrutura atual

```text
.
├── AGENTS.md                  # definição do agente e tabela de skills (base DIO Agent)
├── CLAUDE.md                  # aponta para o AGENTS.md (Claude Code)
├── agent/
│   ├── persona.md             # personalidade e tom do agente
│   └── knowledge/             # base de conhecimento
├── skills/                    # skills do agente (cada uma com um SKILL.md)
└── docs/
    ├── enunciado-oficial.md   # enunciado do desafio final
    ├── glossary.md            # glossário do DIO Agent
    └── youcom-mcp.md          # nota sobre pesquisa na web
```

## ▶️ Como executar

1. Baixe o repositório: `git clone https://github.com/fjschacon/fjsc_agent_dio_cybers.git`
2. Abra **a pasta do projeto** (a que contém o `AGENTS.md`) no seu harness, por exemplo o Claude Code. Abrir em outra pasta faz o agente não encontrar os arquivos.
3. Converse normalmente. O agente lê o `AGENTS.md` sozinho e escolhe a skill certa.

## 🔐 Cuidados de segurança

- Todos os testes são feitos **somente em código e ambientes próprios**, criados para estudo.
- Nenhuma chave, senha ou token entra no repositório (o `.gitignore` bloqueia `.env`).

## 🙏 Créditos

Base: [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da Digital Innovation One. Especialização e documentação por **Flávio J. S. Chacon**, com apoio de IA (Claude).
