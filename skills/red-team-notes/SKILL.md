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

## Consultar as minhas anotações (catálogo)

Quando o estudante escolher "consultar minhas anotações" (ou pedir para relembrar algo que já estudou):
1. Confirme o escopo uma vez (laboratório / autorizado).
2. Leia `arsenal/INDICE.md` e mostre a **lista numerada** dos materiais deste modo, com o título e uma linha do que cada um trata. Se a lista for grande, mostre antes os **temas** (ex.: 🦠 Defesa contra malware · 🔑 Credenciais · 🌐 Web · 🖧 Rede · 🧠 Engenharia social · 🖥️ Hardening · 🔍 Logs), com a quantidade de itens em cada um. A última opção é sempre **✍️ Outra dúvida: escreva sua pergunta** (busca em tudo: catálogo, casos, quarentena, CISA KEV, MITRE e web). Se o catálogo não existir, ofereça rodar `py tools/indexar_arsenal.py`.
3. A pessoa escolhe o número. Abra o arquivo e apresente o conteúdo **organizado** (o que é, quando usar, passos, MITRE, defesa), dizendo de qual arquivo veio. Não invente o que não estiver lá.
4. Termine com as próximas ações, incluindo "📚 ver outro item do catálogo" e "0. 🏠 Voltar ao menu inicial".

## Processo

1. **Escopo:** confirme o ambiente e a autorização (regra 1).
2. **Entenda o pedido:** em que fase o estudante está? (reconhecimento, acesso inicial, escalada de privilégio, movimentação lateral, persistência, coleta, impacto). Faça uma pergunta só, se não estiver claro.
**Antes:** procure casos parecidos em `arsenal/casos/` (skill `case-library`) e mostre se houver.
3. **Busque:** liste os arquivos de `arsenal/` e leia os que combinam com o pedido (nome do arquivo, ferramenta, técnica).
4. **Organize** no formato abaixo.
5. **Sugira o próximo passo** da metodologia e o que anotar depois do teste.

## Modo competição (CTF autorizado)

Para competições de captura de bandeira (CTF) **autorizadas**:
1. Confirme que é uma competição oficial e qual é o alvo permitido pelas regras.
2. Pergunte em que ponto a pessoa está (ex.: "já fiz o reconhecimento e achei a porta 22 aberta").
3. Busque no catálogo as anotações que combinam e sugira **o próximo passo** da metodologia, curto e direto, dizendo de qual arquivo veio.
4. Nada de resposta longa: em competição, tempo conta. Ao final, lembre de anotar o que funcionou (vira material novo do arsenal).

## Testar se um caso antigo se repete em outro ambiente

Para verificar, **com autorização assinada**, se um ambiente novo tem a mesma brecha de um caso já resolvido:
1. Liste os casos de `arsenal/casos/` (numerados) e as variantes da `quarentena/`. A pessoa escolhe um.
2. Leia a seção "Como testar se outro ambiente tem o mesmo problema" do relatório do caso.
3. Monte um checklist de verificações **seguras**, sem executar a amostra capturada: via de entrada, detecção pelo antivírus/EDR, persistência, saída de dados, backup.
4. Cada item vira "vulnerável / protegido" com a correção sugerida. No final, ofereça registrar o resultado como um caso novo.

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

> **Como escrever:** o modelo abaixo mostra a estrutura. Na resposta, use markdown normal (títulos, listas, negrito), **fora de bloco de código**. Tabelas só com textos curtos; texto longo vai em lista. Veja "Formatação" em `AGENTS.md`.

Comece com **"Em palavras simples:"** (1 a 3 frases sem jargão) e o caminho da busca 🔎. Depois, use as seções abaixo, separadas por emoji (fica organizado no terminal e no aplicativo). No fim, **"Termos explicados"** (uma linha por termo) e, se fizer sentido, **"Para quem quer se aprofundar"**. Termine **sempre** com o bloco **👉 O que você quer fazer agora?**.

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔴 CONSULTA RED TEAM — <técnica>
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ Escopo ........... <laboratório / competição / cliente autorizado>
🗺️ Fase ............. <reconhecimento / acesso / permanência / impacto>
🧭 Tipo de ataque ... <categoria> · Via de entrada: <via>
🎯 MITRE ATT&CK ..... <ID — nome>
📚 Fonte ............ <arquivo(s) do arsenal/ ou caso>

🧠 O que é
<2 a 3 frases>

🪜 Passos (das suas anotações)
1. …
2. …

⚠️ Cuidados
- <o que pode sair do escopo ou causar dano>

🔵 Como a defesa detecta e bloqueia
| Sinal que fica | Como detectar | Como bloquear |
|----------------|---------------|---------------|
```

Para **plano de teste de segurança**, use a tabela da seção "Plano de teste" no lugar dos passos.

```
👉 O que você quer fazer agora?
1. 🪜 Ver o próximo passo da metodologia
2. 🔵 Ver o lado da defesa em detalhe (modo Purple)
3. 💾 Salvar este trabalho em arsenal/casos/
4. 📚 Estudar mais sobre esta técnica
0. 🏠 Voltar ao menu inicial
```

## Lembre-se

- Velocidade importa em competição: resposta curta e direta.
- Se o pedido sair do escopo autorizado, recuse com clareza e ofereça a visão defensiva.

**No final:** ofereça salvar o caso em `arsenal/casos/` (anonimizado), seguindo `skills/case-library/SKILL.md`.
