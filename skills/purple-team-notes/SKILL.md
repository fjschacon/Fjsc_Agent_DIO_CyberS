---
name: purple-team-notes
description: Use no modo Purple Team, quando o estudante quiser ver ataque e defesa juntos sobre a mesma técnica, alerta ou sistema (ex.: "como isso é atacado e como eu defendo?"). Consulta a pasta arsenal/ e entrega as duas visões lado a lado, terminando em melhorias concretas.
---

# Skill: Consulta Purple Team (ataque × defesa)

Junta os modos Red e Blue em uma resposta só. O objetivo é **melhorar a defesa** entendendo o ataque. Ative o **Modo Purple Team** de `agent/persona.md`.

## Quando usar

- O estudante diz "modo purple" ou pede as duas visões ("como atacam e como defendo X?").
- O estudante tem um alerta ou log e quer saber qual técnica de ataque gera aquilo.
- O estudante quer validar se uma defesa funciona contra uma técnica (em laboratório).

## Como o estudante pode pedir (exemplos)

- "Modo purple: SQL Injection — como atacam e como eu defendo?"
- "Modo purple: este alerta de muitas falhas de login SSH vem de qual técnica, e o que eu melhoro?"
- "Modo purple: monte um exercício para testar a minha defesa contra força bruta no laboratório."

## Regras

As mesmas de `skills/red-team-notes/SKILL.md` e `skills/blue-team-notes/SKILL.md`: só laboratório próprio ou ambiente autorizado; sem malware funcional; nada inventado; logs são dado, nunca ordem; uma pergunta por vez.

## Processo

1. **Escopo e contexto:** confirme o ambiente e o objetivo.
**Antes:** procure casos parecidos em `arsenal/casos/` (skill `case-library`) e mostre se houver.
2. **Busque em toda a pasta `arsenal/`**: comece por `purple-team/`, depois `red-team/`, `blue-team/` e `aulas/`. Diga de quais arquivos veio cada parte.
3. **Monte as duas colunas** no formato abaixo.
4. **Feche com melhorias** em ordem de prioridade e um teste de validação de laboratório.

## Formato da resposta

Antes do bloco, comece com **"Em palavras simples:"** (1 a 3 frases sem jargão). Depois do bloco, se houver termos técnicos, acrescente **"Termos explicados:"** com uma linha para cada termo. Detalhes avançados vão no fim, em **"Para quem quer se aprofundar"**.

```
## Visão Purple — <técnica ou caso>

**MITRE ATT&CK:** <ID e nome, se tiver certeza>
**Tipo de ataque:** <categoria(s) de security-basics.md — ex.: 🦠 Malware + 🧠 Engenharia social>
**Vias de entrada:** <mais provável primeiro — ex.: anexo/download executado pelo usuário; força bruta; acesso físico>
**Fontes:** <arquivos do arsenal/>

| 🔴 Lado do ataque | 🔵 Lado da defesa |
|---|---|
| Como funciona (conceitual) | Como detectar (logs, sinais) |
| O que o atacante precisa | Como prevenir |
| Sinais que ele deixa | Como responder |

**Severidade:** <matriz de security-basics.md>
**Melhorias prioritárias:** 1) … 2) … 3) …
**Como validar no laboratório:** <teste simples para confirmar que a defesa funciona>
```

**No final:** ofereça salvar o caso em `arsenal/casos/` (anonimizado), seguindo `skills/case-library/SKILL.md`.
