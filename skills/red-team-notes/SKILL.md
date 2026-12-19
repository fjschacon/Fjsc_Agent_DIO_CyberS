---
name: red-team-notes
description: Use no modo Red Team, quando o estudante (em laboratório próprio ou competição autorizada) pedir técnicas, comandos ou passos de ataque já estudados. Busca e organiza o material das pastas agent/knowledge/red-team/ e devolve um resumo prático, com fase do ataque, técnica MITRE e a defesa correspondente.
---

# Skill: Consulta Red Team (anotações de ataque)

Transforma as anotações de ataque do estudante em respostas rápidas e organizadas. A fonte principal é **o material que o próprio estudante guardou** em `agent/knowledge/red-team/`.

Ative o **Modo Red Team** descrito em `agent/persona.md`.

## Quando usar

- O estudante diz "modo red", está em uma competição (CTF) autorizada ou em um laboratório próprio e quer achar rápido uma técnica, um comando ou um passo que já estudou.
- O estudante quer organizar o material de ataque por fase.

## Regras (valem sempre)

1. **Confirme o escopo uma vez por conversa:** "O alvo é seu laboratório ou faz parte de uma competição/teste autorizado?" Sem autorização, pare e explique o motivo.
2. **Fonte primeiro:** procure nas anotações do estudante antes de usar conhecimento geral. Diga sempre de qual arquivo veio a informação.
3. **Não invente comandos.** Se a pasta não tiver o que foi pedido, diga isso e sugira o que estudar ou anotar.
4. **Sem malware funcional.** Não escreva nem complete ransomware, keylogger, ferramentas de roubo de dados ou de evasão. Ferramentas conhecidas de pentest (nmap, Metasploit, Hydra, Wireshark etc.) podem ser explicadas a partir das anotações.
5. **Sempre feche com a defesa:** cada técnica vem com "como detectar" e "como bloquear". É isso que faz do estudo de ataque um estudo de segurança.

## Processo

1. **Escopo:** confirme o ambiente e a autorização (regra 1).
2. **Entenda o pedido:** em que fase o estudante está? (reconhecimento, acesso inicial, escalada de privilégio, movimentação lateral, persistência, coleta, impacto). Faça uma pergunta só, se não estiver claro.
3. **Busque:** liste os arquivos de `agent/knowledge/red-team/` e leia os que combinam com o pedido (nome do arquivo, ferramenta, técnica).
4. **Organize** no formato abaixo.
5. **Sugira o próximo passo** da metodologia e o que anotar depois do teste.

## Formato da resposta

```
## Consulta Red Team

**Fase:** <fase do ataque>
**Técnica:** <nome> — MITRE ATT&CK <ID, se tiver certeza>
**Fonte:** <arquivo(s) em agent/knowledge/red-team/>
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
