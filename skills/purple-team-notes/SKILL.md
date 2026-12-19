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

## Consultar as minhas anotações (catálogo)

Quando o estudante escolher "consultar minhas anotações" (ou pedir para relembrar algo que já estudou):
1. Confirme o escopo uma vez (laboratório / autorizado).
2. Leia `arsenal/INDICE.md` e mostre a **lista numerada** dos materiais deste modo, com o título e uma linha do que cada um trata. Se a lista for grande, mostre antes os **temas** (ex.: 🦠 Defesa contra malware · 🔑 Credenciais · 🌐 Web · 🖧 Rede · 🧠 Engenharia social · 🖥️ Hardening · 🔍 Logs), com a quantidade de itens em cada um. A última opção é sempre **✍️ Outra dúvida: escreva sua pergunta** (busca em tudo: catálogo, casos, quarentena, CISA KEV, MITRE e web). Se o catálogo não existir, ofereça rodar `py tools/indexar_arsenal.py`.
3. A pessoa escolhe o número. Abra o arquivo e apresente o conteúdo **organizado** (o que é, quando usar, passos, MITRE, defesa), dizendo de qual arquivo veio. Não invente o que não estiver lá.
4. Termine com as próximas ações, incluindo "📚 ver outro item do catálogo" e "0. 🏠 Voltar ao menu inicial".

## Processo

1. **Escopo e contexto:** confirme o ambiente e o objetivo.
**Antes:** procure casos parecidos em `arsenal/casos/` (skill `case-library`) e mostre se houver.
2. **Busque em toda a pasta `arsenal/`**: comece por `purple-team/`, depois `red-team/`, `blue-team/` e `aulas/`. Diga de quais arquivos veio cada parte.
3. **Monte as duas colunas** no formato abaixo.
4. **Feche com melhorias** em ordem de prioridade e um teste de validação de laboratório.

## Formato da resposta

> **Como escrever:** o modelo abaixo mostra a estrutura. Na resposta, use markdown normal (títulos, listas, negrito), **fora de bloco de código**. Tabelas só com textos curtos; texto longo vai em lista. Veja "Formatação" em `AGENTS.md`.

Comece com **"Em palavras simples:"** (1 a 3 frases sem jargão) e o caminho da busca 🔎. Depois, use as seções abaixo, separadas por emoji (fica organizado no terminal e no aplicativo). No fim, **"Termos explicados"** (uma linha por termo) e, se fizer sentido, **"Para quem quer se aprofundar"**. Termine **sempre** com o bloco **👉 O que você quer fazer agora?**.

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🟣 VISÃO PURPLE — <técnica ou caso>
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🧭 Tipo de ataque ... <categoria> · Via de entrada: <via>
🎯 MITRE ATT&CK ..... <ID — nome>
📊 Severidade ....... <matriz de security-basics.md>
📚 Fontes ........... <arquivos do arsenal/, casos, biblioteca de ameaças>

🔴 LADO DO ATAQUE
- Como funciona: …
- O que o atacante precisa: …
- Sinais que deixa: …
- Impacto: …

🔵 LADO DA DEFESA
- Como prevenir: …
- Como detectar: …
- Como responder: …

🛠️ Melhorias prioritárias
1. …
2. …

🧪 Como validar no laboratório
<teste simples para confirmar que a defesa funciona>
```

```
👉 O que você quer fazer agora?
1. 🧪 Montar o exercício de laboratório passo a passo
2. 🔵 Aprofundar a defesa (modo Blue)
3. 💾 Salvar em arsenal/casos/
4. 📚 Estudar mais sobre esta técnica
0. 🏠 Voltar ao menu inicial
```

**No final:** ofereça salvar o caso em `arsenal/casos/` (anonimizado), seguindo `skills/case-library/SKILL.md`.
