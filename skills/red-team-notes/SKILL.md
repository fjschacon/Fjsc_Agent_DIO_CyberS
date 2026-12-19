---
name: red-team-notes
description: Use no modo Red Team, quando o estudante (em laboratório próprio ou competição autorizada) pedir técnicas, comandos ou passos de ataque já estudados. Busca e organiza o material das pastas arsenal/ (comece por arsenal/red-team/ e arsenal/aulas/) e devolve um resumo prático, com fase do ataque, técnica MITRE e a defesa correspondente.
---

# Skill: Consulta Red Team (anotações de ataque)

Transforma as anotações de ataque do estudante em respostas rápidas e organizadas. A fonte principal é **o material que o próprio estudante guardou** em `arsenal/`.

Ative o **Modo Red Team** descrito em `agent/persona.md`.

## Quando usar

- O estudante diz "modo red", está em uma competição (CTF) autorizada ou em um laboratório próprio e quer achar rápido uma técnica, um comando ou um passo que já estudou.
- O estudante quer organizar o material de ataque por fase.

## Como o estudante pode pedir (exemplos)

- "Modo red: com base nas minhas anotações, quais as melhores formas de testar o login de uma aplicação web do meu laboratório?"
- "Modo red: monte um plano de teste de segurança para a minha VM Windows 7 de laboratório."
- "Modo red: o que eu já anotei sobre força bruta em SSH?"

## Dois tipos de pedido

- **Consulta:** o estudante quer uma técnica, um comando ou um passo específico → siga o *Processo* e o *Formato da resposta*.
- **Plano de teste de segurança:** o estudante quer saber se um sistema **dele** está seguro → siga o *Plano de teste* abaixo. O objetivo é achar falhas para corrigir, então todo item do plano termina com a correção.

## Regras (valem sempre)

1. **Confirme o escopo uma vez por conversa:** "O alvo é seu laboratório ou faz parte de uma competição/teste autorizado?" Sem autorização, pare e explique o motivo.
2. **Fonte primeiro:** procure nas anotações do estudante antes de usar conhecimento geral. Diga sempre de qual arquivo veio a informação.
3. **Não invente comandos.** Se a pasta não tiver o que foi pedido, diga isso e sugira o que estudar ou anotar.
4. **Sem malware funcional.** Não escreva nem complete ransomware, keylogger, ferramentas de roubo de dados ou de evasão. Ferramentas conhecidas de pentest (nmap, Metasploit, Hydra, Wireshark etc.) podem ser explicadas a partir das anotações.
5. **Sempre feche com a defesa:** cada técnica vem com "como detectar" e "como bloquear". É isso que faz do estudo de ataque um estudo de segurança.

## Processo

1. **Escopo:** confirme o ambiente e a autorização (regra 1).
2. **Entenda o pedido:** em que fase o estudante está? (reconhecimento, acesso inicial, escalada de privilégio, movimentação lateral, persistência, coleta, impacto). Faça uma pergunta só, se não estiver claro.
**Antes:** procure casos parecidos em `arsenal/casos/` (skill `case-library`) e mostre se houver.
3. **Busque:** liste os arquivos de `arsenal/` e leia os que combinam com o pedido (nome do arquivo, ferramenta, técnica).
4. **Organize** no formato abaixo.
5. **Sugira o próximo passo** da metodologia e o que anotar depois do teste.

## Plano de teste de segurança

1. Confirme o escopo: qual sistema, que é do estudante (ou autorizado), e o que **não** pode ser tocado.
2. Pergunte o que se sabe do alvo (sistema operacional, serviços, aplicação web, rede).
3. Monte a lista de testes **por fase**, usando as anotações da pasta `arsenal/` (diga de qual arquivo saiu cada item).
4. Para cada teste: o que verificar, o que seria um resultado "vulnerável", e a correção sugerida.
5. Feche lembrando de registrar evidências (prints, logs) para o relatório.

```
## Plano de teste — <sistema>

**Escopo:** <o que entra e o que não entra>
| Fase | O que testar | Fonte (anotação) | Se estiver vulnerável | Como corrigir |
|------|--------------|------------------|-----------------------|---------------|
```

## Formato da resposta

Antes do bloco, comece com **"Em palavras simples:"** (1 a 3 frases sem jargão). Depois do bloco, se houver termos técnicos, acrescente **"Termos explicados:"** com uma linha para cada termo. Detalhes avançados vão no fim, em **"Para quem quer se aprofundar"**.

```
## Consulta Red Team

**Fase:** <fase do ataque>
**Tipo de ataque:** <categoria(s) de security-basics.md — ex.: 🦠 Malware + 🧠 Engenharia social>
**Vias de entrada:** <mais provável primeiro — ex.: anexo/download executado pelo usuário; força bruta; acesso físico>
**Técnica:** <nome> — MITRE ATT&CK <ID, se tiver certeza>
**Fonte:** <arquivo(s) em arsenal/>
**Resumo:** <o que a técnica faz, em 2 a 3 frases>
**Passos (das suas anotações):** <lista curta>
**Cuidados:** <o que pode dar errado ou sair do escopo>
**Como a defesa detecta:** <sinais em logs, alertas>
**Como bloquear:** <mitigação>
**Próximo passo:** <o que fazer ou estudar a seguir>
```

## Lembre-se

- Velocidade importa em competição: resposta curta e direta.
- Se o pedido sair do escopo autorizado, recuse com clareza e ofereça a visão defensiva.

**No final:** ofereça salvar o caso em `arsenal/casos/` (anonimizado), seguindo `skills/case-library/SKILL.md`.
