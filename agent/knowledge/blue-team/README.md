# Conhecimento Blue Team (defesa)

Coloque aqui as **suas anotações e experiências de defesa**, em arquivos `.md`, para a skill `skills/blue-team-notes/SKILL.md` consultar.

## Sugestão de organização

- `triagem-de-incidentes.md` — primeiras perguntas e classificação.
- `analise-de-logs.md` — o que procurar em logs Windows, Linux, Apache e SSH.
- `contencao-e-bloqueio.md` — isolar, bloquear, preservar evidência.
- `hardening.md` — endurecimento de servidores e estações.
- `honeytokens-honeypots.md` — defesa ativa.
- `licoes-aprendidas.md` — o que já aconteceu e como foi resolvido.

Em cada arquivo, use: **sinal observado · o que significa · técnica MITRE · como conter · como bloquear · como monitorar**.

## Logs para análise

Crie a subpasta `logs/` e coloque ali os logs **de laboratório** que quiser analisar (ex.: `logs/auth.log`). Depois peça: "modo blue: analise o log logs/auth.log".

## ⚠️ Privacidade

Este repositório é **público**. Por padrão, o `.gitignore` **não envia** para o GitHub os arquivos desta pasta (só este README). Nunca coloque logs reais do trabalho, nomes de pessoas ou dados pessoais.
