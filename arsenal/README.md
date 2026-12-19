# 🗄️ Arsenal — a biblioteca do agente

Pasta **única** onde ficam todos os seus materiais. Os três modos (🔴 Red, 🔵 Blue e 🟣 Purple) consultam esta mesma pasta e escolhem o que serve para o pedido.

## Organização sugerida

| Pasta | O que guardar |
|-------|---------------|
| `aulas/` | Resumos e anotações das aulas do bootcamp e de outros cursos. |
| `red-team/` | Técnicas e passos de ataque **de laboratório**, por tema. |
| `blue-team/` | Defesa, detecção, hardening, resposta a incidentes, lições aprendidas. |
| `purple-team/` | Material que junta os dois lados (ataque × defesa). |
| `logs/` | Logs **de laboratório** para análise no modo Blue. |
| `inteligencia/` | CVEs, CISA KEV e MITRE ATT&CK baixados pelo `tools/atualizar_inteligencia.py`. Não edite à mão. |
| `casos/` | Relatórios de casos já analisados e resolvidos (a "experiência" do agente). Criados pela skill `case-library`, sempre anonimizados. |

Pode também deixar arquivos soltos na raiz do `arsenal/` e criar outras subpastas. O agente procura em tudo.

## Prints e imagens

Você pode guardar prints junto com o material, numa subpasta `evidencias/` (ex.: `arsenal/red-team/evidencias/01-medusa-ftp.png`). Use número + descrição no nome. O catálogo lista as imagens, e o agente consegue abrir e explicar o que cada uma mostra. Cuidado com dados pessoais, senhas e IPs reais nos prints.

## Que formatos o agente consegue ler

| Formato | Leitura |
|---------|---------|
| `.md`, `.txt`, `.log`, `.csv`, `.json` | ✅ Direto, sem problema. |
| `.pdf`, `.docx` (Word), `.xlsx` (Excel) | ⚠️ Depende das ferramentas do harness. Pode funcionar, mas pode falhar ou ler pela metade. |

**Recomendação:** converta para `.md` ou `.txt` o material importante. É mais rápido, gasta menos e o agente entende melhor.

## Como dar nome aos arquivos

Nome curto e claro ajuda o agente a achar o arquivo certo: `metasploit-basico.md`, `defesa-keylogger.md`, `aula-03-wireshark.md`. Dentro de cada arquivo, use títulos (`##`) e, quando der: **o que é · quando usar · passos · técnica MITRE · como detectar · como bloquear**.

## ⚠️ Privacidade

O repositório é **público**, mas o `.gitignore` **não envia nada desta pasta** para o GitHub (só este README). Seus materiais ficam só no seu computador. Mesmo assim, nunca coloque senhas reais, dados do trabalho ou de outras pessoas.
