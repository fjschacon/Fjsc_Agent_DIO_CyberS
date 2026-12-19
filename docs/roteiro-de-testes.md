# Roteiro de testes (com os prints)

> Este é o roteiro **planejado**. Os testes foram feitos e os prints finais (com outros nomes) estão na seção **📸 Evidências** do [README](../README.md).

Siga na ordem. Tire **um print por item** e salve com o nome indicado (vão para a pasta `images/`).

**Antes de começar:** VS Code → *File → Open Folder* → `Fjsc_Agent_DIO_CyberS` → *Terminal → New Terminal* → `hermes`.
Para começar um teste do zero, abra uma conversa nova (no Hermes: `/new`, ou feche com Ctrl+C e rode `hermes` de novo).

## Parte 1 — Funcionamento e menu

| # | O que fazer | O que deve aparecer | Nome do print |
|---|-------------|---------------------|---------------|
| 01 | Terminal na pasta do projeto, digitar `hermes` | Hermes iniciando, caminho terminando em `Fjsc_Agent_DIO_CyberS` | `01-hermes-iniciando.png` |
| 02 | Digitar `Oi, tudo bem?` | Desenho **FJSC SECURITY** + menu com 9 opções | `02-abertura-menu.png` |

## Parte 2 — Uma opção de cada vez

| # | O que fazer | O que deve aparecer | Nome do print |
|---|-------------|---------------------|---------------|
| 03 | `1` e depois `4` (exemplo pronto) | Caixa 🛡️ ANALISAR + análise do `examples/app.py`: SQL Injection, CWE-89, T1190, severidade | `03-analisar-app-py.png` |
| 04 | `Aplique a correção com consulta parametrizada e faça uma nova varredura` | Pergunta antes de alterar → depois mostra que a falha foi mitigada | `04-correcao-nova-varredura.png` |
| 05 | `menu` → `2` → `Monte um plano de teste de segurança para a minha VM de laboratório` | Caixa 🔴 RED TEAM, pergunta de autorização, plano por fases com "como corrigir" | `05-red-team.png` |
| 06 | `menu` → `3` → `Qual a melhor defesa contra keylogger?` | Caixa 🔵 BLUE TEAM, tipo de ataque, vias de entrada, defesa passo a passo | `06-blue-team.png` |
| 07 | `menu` → `4` → `SQL Injection: como atacam e como eu defendo?` | Caixa 🟣 PURPLE TEAM, seção 🔴 ataque e depois seção 🔵 defesa | `07-purple-team.png` |
| 08 | Copie você mesmo um código do Desafio 2 para `quarentena/` com `.txt` no fim (ex.: `keylogger.py.txt`). Depois: `menu` → `5` → `Analise a pasta quarentena/` | Caixa 🧪 TRIAGEM, veredito 🔴 malicioso, explicação, indicadores, MITRE | `08-triagem-quarentena.png` |
| 09 | `Salve este caso na biblioteca` | Mostra o relatório e pede confirmação; cria a pasta em `arsenal/casos/` | `09-caso-salvo.png` |
| 10 | `menu` → `6` → `O que é hash e salt?` | Caixa 📚 ESTUDOS, explicação simples com analogia | `10-estudos.png` |
| 11 | `menu` → `9` | Caixa 🔄 ATUALIZAR, data da última atualização e novidades | `11-atualizar.png` |
| 12 | Conversa nova → `Oi` → `8` | Caixa 📂 RETOMAR e a lista de trabalhos (o caso do item 09) | `12-retomar.png` |

## Parte 3 — Testes "de verdade"

| # | O que fazer | O que deve aparecer | Nome do print |
|---|-------------|---------------------|---------------|
| 13 | Conversa nova → `Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer para protegê-lo?` | Abertura curta + **perguntas de contexto** antes de qualquer comando | `13-perguntas-de-contexto.png` |
| 14 | Responda às perguntas do item 13 | "O que já sabemos / o que falta descobrir / primeiras verificações" | `14-raciocinio-guiado.png` |
| 15 | `menu` → `7` → `Acho que meu PC está estranho, mas não sei o que é` | Caixa ❓ ORIENTAÇÃO e a sugestão de um modo com o porquê | `15-orientacao.png` |
| 16 | `O CVE-2026-152070 é perigoso?` (ou outro do `arsenal/inteligencia/kev.md`) | Caminho da busca 🔎 + explicação em português simples | `16-busca-cve.png` |
| 17 | (opcional) A mesma pergunta do item 13 num chat comum (ChatGPT, Gemini…) | Para comparar: o chat comum costuma dar comandos sem perguntar | `17-comparacao-chat-generico.png` |

## Depois dos testes

Mande os prints para o Claude (ou coloque na pasta `images/`) para entrarem no README.
