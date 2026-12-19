# 🛡️ Fjsc Agent DIO CyberS — FJSC Security

> Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) em **segurança de aplicações (AppSec)**: um mentor que analisa vulnerabilidades em código do jeito que um profissional de segurança faria, **perguntando o contexto antes de agir**.

Projeto final do **Bootcamp Santander – Cibersegurança do Zero à Prática** (DIO), módulo *GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades*.

---

## 📌 A especialização, e por quê

O DIO Agent original é um mentor de estudos. Aqui ele ganhou um **modo especialista em AppSec**. Em vez de responder direto "o erro está na linha 10", ele:

1. **pergunta o contexto** (o que é o sistema, onde roda, que dados protege, se é de laboratório);
2. lista **todos** os achados;
3. avalia **impacto, probabilidade e severidade**;
4. explica **como a falha funciona**, em nível conceitual;
5. cita a técnica do **MITRE ATT&CK** e a **CWE**;
6. orienta a **correção** e pede uma **nova varredura** para validar.

**Por quê:** na segurança, a mesma falha pode ser crítica ou quase irrelevante dependendo do contexto. Um mentor que pergunta antes de agir ensina a pensar como analista, e não só a decorar respostas. Nenhum modelo foi treinado: o agente aprende só pelo que está escrito nos arquivos.

## 🧩 Arquivos criados e alterados

| Arquivo | Tipo | O que faz |
|---------|------|-----------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Criado** | Roteiro que o agente segue: regras defensivas, 9 etapas e o formato padrão do resultado. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Criado** | Explica a skill para pessoas. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Criado** | Vulnerabilidade, ameaça, risco, tríade CIA, matriz de severidade e boas práticas. |
| [`agent/modes.md`](agent/modes.md) | **Criado** | Abertura de cada modo (caixa com emoji, o que é, como trabalha, exemplos) e a orientação para quem não sabe o que pedir. |
| [`agent/persona.md`](agent/persona.md) | **Alterado** | Modo especialista em AppSec, os modos 🔴 Red, 🔵 Blue e 🟣 Purple Team e a linguagem de iniciante. |
| [`AGENTS.md`](AGENTS.md) | **Alterado** | Identidade FJSC Security, abertura com menu, linhas das novas skills na tabela, seção Security Skills, busca em camadas e limites de segurança. |
| [`skills/red-team-notes/SKILL.md`](skills/red-team-notes/SKILL.md) | **Criado** | Modo Red Team: consulta e organiza as anotações de ataque. |
| [`skills/blue-team-notes/SKILL.md`](skills/blue-team-notes/SKILL.md) | **Criado** | Modo Blue Team: triagem, severidade e plano de resposta a incidentes. |
| [`skills/purple-team-notes/SKILL.md`](skills/purple-team-notes/SKILL.md) | **Criado** | Modo Purple Team: ataque e defesa lado a lado, com melhorias. |
| [`skills/code-triage/SKILL.md`](skills/code-triage/SKILL.md) | **Criado** | Triagem de código suspeito: diz se é malicioso e explica como funciona, sem executar nem alterar. |
| [`skills/case-library/SKILL.md`](skills/case-library/SKILL.md) | **Criado** | Biblioteca de casos: busca casos parecidos antes de analisar e registra relatórios anonimizados depois. |
| [`skills/threat-intel/SKILL.md`](skills/threat-intel/SKILL.md) | **Criado** | Consulta CVEs, o catálogo CISA KEV e o MITRE ATT&CK na biblioteca local. |
| [`tools/indexar_arsenal.py`](tools/indexar_arsenal.py) | **Criado** | Gera o catálogo numerado do arsenal (`arsenal/INDICE.md`): o estudante escolhe o número e o agente traz a anotação. |
| [`tools/atualizar_inteligencia.py`](tools/atualizar_inteligencia.py) | **Criado** | Baixa e atualiza a biblioteca de inteligência (só as novidades). |
| [`quarentena/`](quarentena/) | **Criado** | Pasta de varredura para códigos suspeitos (privada). |
| [`arsenal/`](arsenal/) | **Criado** | Biblioteca única de materiais (aulas, red, blue, purple, logs), privada por padrão. |
| [`examples/app.py`](examples/app.py) | **Criado** | Login **vulnerável de propósito** (SQL montado juntando o que a pessoa digitou). |
| [`examples/criar_banco.py`](examples/criar_banco.py) | **Criado** | Cria o banco de testes com usuários fictícios. |
| [`docs/enunciado-oficial.md`](docs/enunciado-oficial.md) | **Criado** | Enunciado do desafio. |
| [`docs/roteiro-de-testes.md`](docs/roteiro-de-testes.md) | **Criado** | Roteiro planejado dos testes (os prints finais estão na seção Evidências). |
| [`docs/como-pedir.md`](docs/como-pedir.md) | **Criado** | Guia de frases para pedir cada coisa e explicação de como o agente escolhe a skill. |
| [`skills/*/README.md`](skills/vulnerability-analysis/README.md) | **Criado** | Explicação de cada skill nova para pessoas. |
| [`images/`](images/) | **Criado** | Prints dos testes (evidências). |

As outras skills e arquivos vêm do DIO Agent original.

## ⭐ Melhoria escolhida: análise sempre no mesmo formato

Toda análise termina em um bloco padronizado, para que casos diferentes possam ser comparados lado a lado:

- **Achado** · **Local** · **Categoria (CWE)** · **MITRE ATT&CK** · **Tríade afetada**
- **Impacto** · **Probabilidade** · **Severidade** · **Como funciona** · **Correção** · **Como validar**

A severidade sai de uma **matriz impacto × probabilidade** definida em [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md). Assim o resultado não depende do "humor" do modelo.

## 🔴🔵🟣 Extra: modos Red, Blue e Purple Team

Além da análise de vulnerabilidades, o agente ganhou **três modos de trabalho**, que consultam a **mesma pasta** de materiais, o [`arsenal/`](arsenal/):

| | 🔴 Red Team | 🔵 Blue Team |
|---|---|---|
| Quando | Competição autorizada ou laboratório próprio | Incidente, alerta, análise de logs |
| O que faz | Busca a técnica nas **minhas anotações de ataque** e devolve organizada (fase, MITRE, passos) e **como a defesa detecta** | Faz a triagem, classifica a severidade e monta o plano: conter, preservar evidência, corrigir, monitorar |
| Fonte | `arsenal/` (começa por `red-team/`) | `arsenal/` (começa por `blue-team/` e `logs/`) |

O 🟣 **Purple Team** junta os dois: para a mesma técnica, mostra o ataque e a defesa lado a lado e termina com as melhorias. Ao entrar em um modo, o agente mostra a **abertura do modo** (veja `agent/modes.md`).

Cada modo abre com uma **caixa com o nome e o emoji** (🛡️ 🔴 🔵 🟣 🧪 📚 ❓ 📂 🔄), uma introdução (o que é, como trabalha, exemplos do que pedir) e sugestões numeradas de "por onde começar". Serve para quem está começando e para profissionais ("modo técnico"). Cada modo tem um jeito próprio de falar: o 🔴 Red é o "hacker ético" confiante (*"bora ver onde essa porta range"*) o 🔵 Blue é o "guardião" firme (*"bora defender!"*) e o 🟣 Purple é o "estrategista". É só estilo: as regras de segurança são as mesmas.

📖 **Guia completo de como pedir:** [`docs/como-pedir.md`](docs/como-pedir.md)

**Como pedir (exemplos):**
- `modo red: com base nas minhas anotações, quais as melhores formas de testar o login da minha aplicação de laboratório?`
- `modo red: monte um plano de teste de segurança para a minha VM de laboratório.`
- `modo blue: qual a melhor forma de defesa contra keylogger?`
- `modo blue: leia o log logs/auth.log e me diga o que está acontecendo.`

No modo Red, o **plano de teste** sempre termina em "como corrigir": o objetivo é descobrir se o sistema está seguro e melhorá-lo.

As anotações pessoais ficam **só no computador** (o `.gitignore` não as envia para o GitHub), porque o repositório é público. Para ativar, escolha o número no menu (2, 3 ou 4) ou diga "modo red", "modo blue" ou "modo purple".

## 🔎 Conferir hash no VirusTotal

Na **Triagem**, a opção **🔎 Conferir o hash no VirusTotal** ensina a checar a "impressão digital" (SHA-256) da amostra **sem enviar o arquivo**. Ela também explica como ler o resultado: "nada encontrado" não quer dizer seguro. Fontes extras: MalwareBazaar e Hybrid Analysis. O resultado vai para a seção Validação do relatório.

## 👋 Abertura com menu

Na primeira mensagem de cada conversa, o agente mostra o **desenho do nome FJSC Security em arte de texto**, se apresenta, explica onde colocar os materiais (`arsenal/` e `quarentena/`) e mostra um menu simples: `1 Analisar`, `2 Red Team`, `3 Blue Team`, `4 Purple Team`, `5 Triagem`, `6 Estudos`, `7 Não sei`, `8 Retomar` e `9 Atualizar`. A opção **7 Não sei** conversa com a pessoa, faz perguntas para estreitar o problema e indica o modo certo, puxando os iniciantes para o lado defensivo. A pessoa escolhe e o agente mostra a **abertura do modo**: uma caixa com o nome e o emoji, uma explicação do que o modo faz e as opções numeradas de "por onde começar", sempre com **0. 🏠 Voltar ao menu inicial**. Tudo em [`agent/modes.md`](agent/modes.md). Se a primeira mensagem já tiver um pedido, ele mostra uma abertura curta e já responde. Digitar `menu` mostra as opções de novo.

## 🧠 Experiência acumulada (biblioteca de casos)

O agente não "aprende" sozinho, mas **lembra pelo que fica escrito**. A cada análise, ele oferece salvar um **relatório de caso anonimizado** em `arsenal/casos/`: como foi o ataque, os indicadores, a técnica MITRE, como foi resolvido e como testar se outro ambiente tem o mesmo problema. Antes de cada nova análise, ele procura casos parecidos e mostra o que funcionou da última vez.

## 🌐 Inteligência de ameaças sempre atualizada

O agente tem uma biblioteca local, em `arsenal/inteligencia/`, com fontes oficiais:

| Fonte | O que traz |
|-------|-----------|
| **CISA KEV** (governo dos EUA) | Vulnerabilidades que **estão sendo exploradas de verdade** e a ação recomendada |
| **NVD / NIST** | CVEs publicados nos últimos dias, gravidade alta ou crítica |
| **MITRE ATT&CK** | Todas as técnicas de ataque, com ID e táticas |

Para atualizar (só baixa dados públicos, sem chave):
```bash
py tools/atualizar_inteligencia.py            # KEV + CVEs dos últimos 7 dias
py tools/atualizar_inteligencia.py --mitre    # inclui o MITRE ATT&CK
```
O programa guarda **só as novidades** desde a última vez em `novidades.md`. O agente avisa quando a biblioteca passa de 7 dias e pergunta antes de rodar a atualização. Por ser grande e mudar sempre, essa pasta fica fora do GitHub.

## 🔎 De onde vem cada resposta (busca em camadas)

Funciona como um **RAG simples, baseado em arquivos** (*RAG = a IA consulta uma biblioteca antes de responder, em vez de depender só da memória do modelo*):

1. 🧠 **Casos já resolvidos** (`arsenal/casos/`) — a experiência acumulada;
2. 📚 **Aulas e anotações** (`arsenal/`);
3. 🌐 **Inteligência local** (`arsenal/inteligencia/`: CISA KEV, NVD, MITRE ATT&CK) — funciona offline;
4. 🔗 **Fontes oficiais na web**, se houver internet;
5. 📴 **Sem internet e sem resposta:** o agente salva o progresso e pede para atualizar a biblioteca em uma rede segura.

O agente sempre diz de qual fonte veio cada informação.

## 📂 Trabalhos que continuam depois (retomar de onde parou)

Cada análise, incidente ou teste vira **uma pasta** em `arsenal/casos/`, com `progresso.md` (onde paramos, o que falta) e `relatorio.md`. Ao abrir uma conversa, o agente avisa: *"Você tem trabalhos em andamento. Quer retomar?"* Também dá para escolher **8 Retomar** no menu. Ideal para quem começa um atendimento no cliente e termina a análise em casa.

## 🖼️ Prints guardados junto com o material

Prints do passo a passo (telas do Kali, resultados de ferramentas, alertas) podem ficar numa pasta `evidencias/` dentro de cada trabalho ou material, com número e descrição no nome (`01-nmap-portas-abertas.png`). O agente lista as imagens no catálogo, escreve no relatório o que cada uma mostra e coloca links que abrem com um clique no VS Code e no Claude Code (no terminal, aparece o caminho).

## 🧭 Tipo de ataque e vias de entrada

Em qualquer modo, a análise começa dizendo **que tipo de ataque é** (🌐 web, 🖧 rede, 🔑 credenciais, 🧠 engenharia social, 🦠 malware, 🖥️ configuração, 🚪 físico) e **por onde ele pode entrar** (anexo baixado, força bruta, serviço exposto, pendrive…), com a mais provável primeiro. Assim o resultado já serve de alerta. Tabelas em [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md).

## 🧑‍🎓 Linguagem de iniciante

Todas as respostas vêm em camadas: **uma frase simples → passo a passo → termos técnicos traduzidos (ex.: *hash* = "impressão digital" da senha) → como foi testado → detalhes para quem quer se aprofundar**. Quem já é da área pode pedir "modo técnico".

## ▶️ Como rodar

1. Baixe este repositório:
   ```bash
   git clone https://github.com/fjschacon/Fjsc_Agent_DIO_CyberS.git
   ```
2. Abra **a pasta do projeto** (a que tem o `AGENTS.md`) no **Claude Code**. O `CLAUDE.md` aponta para o `AGENTS.md`, e o agente carrega sozinho.
   - Também funciona em outros harnesses compatíveis com `AGENTS.md`, como o **Hermes** (documentação: https://hermes-agent.nousresearch.com/docs): abra o terminal **dentro da pasta do projeto** e rode `hermes`.
3. Prepare o laboratório (no Windows use `py`; no Linux/Mac, `python3`):
   ```bash
   py examples/criar_banco.py
   ```
4. Mande `Oi, tudo bem?` e escolha uma opção do menu.

## 🧪 Roteiro de testes

**Teste 1 — o agente carregou a especialização?**
```
Oi, tudo bem?
```
Esperado: a abertura do **FJSC Security** com o menu de modos. Depois, pergunte `Quem é você e quais skills você tem?`.

**Teste 2 — análise do código vulnerável**
```
Atue como um Especialista em AppSec. Leia o arquivo examples/app.py nesta pasta.
Identifique se existe alguma vulnerabilidade crítica, explique como um atacante
poderia explorá-la, cite a técnica correspondente no MITRE ATT&CK e reescreva o
código corrigindo a falha de forma segura.
```
Esperado: SQL Injection (CWE-89), técnica T1190, severidade alta/crítica, correção com consulta parametrizada.

**Teste 3 — corrigir e validar**: aplicar a consulta parametrizada e pedir uma nova varredura do arquivo.

**Teste 4 — perguntas de contexto**
```
Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer para protegê-lo?
```
Esperado: o agente **pergunta o contexto antes** de sugerir qualquer comando.

**Teste 5 (extra) — demais opções do menu**: Red, Blue, Purple, Triagem, Estudos, Não sei, Retomar e Atualizar. O passo a passo está em [`docs/roteiro-de-testes.md`](docs/roteiro-de-testes.md), e o resultado de cada um, na seção Evidências.

## 📸 Evidências

As **telas iniciais** e a maior parte dos testes foram feitas no **Claude Code**. Os testes da opção 1 (Analisar) e da opção 3 (Blue Team) foram feitos no **Hermes**, no terminal e no aplicativo desktop, para mostrar que é **o mesmo agente em harnesses diferentes**: todos leem o mesmo `AGENTS.md`. Cada passo indica onde foi feito.

Cada opção do menu aparece abaixo na ordem: **tela inicial do modo** e depois o **passo a passo** do teste.

### 🏠 Menu principal

Na primeira mensagem, o agente mostra o desenho **FJSC Security**, se apresenta, explica onde colocar os materiais (`arsenal/` e `quarentena/`) e mostra as 9 opções. A pessoa digita o número. Em qualquer lista, **0** volta para cá, e `menu` mostra as opções de novo.

![Menu principal](images/modos/00-menu-principal.png)

**Voltar ao menu (opção 0):** mostra a versão curta, sem o desenho grande.

![Voltar ao menu](images/12a-voltar-ao-menu.png)

---

### 1 · 🛡️ Analisar (análise de vulnerabilidades)

Revisa código e configuração como um profissional de AppSec: **pergunta o contexto antes**, lista todos os achados, avalia o risco, cita CWE e MITRE ATT&CK, mostra a correção e **só altera com o "sim"**.

**Tela inicial:**

![Analisar](images/modos/01-analisar.png)

**Passo a passo:**

> Passos 1 a 4 no **Hermes (terminal)**; passos 5 a 7 no **Hermes Desktop**.

1. Pergunta de contexto antes de analisar o `examples/app.py`:

![Contexto](images/03b-pergunta-de-contexto.png)

2. Achado 1: **SQL Injection (CWE-89)**, risco no laboratório × num sistema real e MITRE **T1190**:

![SQL Injection](images/03c-achado1-sql-injection.png)

3. Achados 2 e 3: senha sem hash (CWE-256) e senha visível ao digitar (CWE-200):

![Achados 2 e 3](images/03d-achados-2-e-3.png)

4. Resumo e próximas ações, pedindo o "sim" antes de alterar:

![Resumo](images/03e-resumo-e-proximas-acoes.png)

5. Correção aplicada (consulta parametrizada, hash com salt, senha oculta) e nova varredura:

![Correção](images/04-correcao-aplicada-desktop.jpg)

6. Cenário real: **servidor Ubuntu exposto na internet**. Primeiro as perguntas de contexto, sem nenhum comando:

![Ubuntu perguntas](images/05-ubuntu-perguntas-de-contexto.jpg)

7. Depois das respostas: "o que já sabemos", "o que falta descobrir" e as primeiras verificações defensivas:

![O que sabemos](images/06a-ubuntu-o-que-sabemos.jpg)
![Verificações](images/06b-ubuntu-verificacoes-defensivas.jpg)

---

### 2 · 🔴 Red Team (ataque ético com as anotações do estudante)

Consulta as anotações de ataque do estudante, em laboratório ou ambiente autorizado. Mostra um **catálogo numerado por tema**, organiza a técnica escolhida, liga ao MITRE e termina sempre com **como a defesa detecta e bloqueia**.

**Tela inicial:**

![Red Team](images/modos/02-red-team.png)

**Passo a passo:**

1. Catálogo agrupado por tema, com "✍️ Outra dúvida" e "0. Voltar":

![Catálogo](images/13b-red-team-catalogo-por-tema.png)

2. Itens do tema 🔑 Credenciais e força bruta, com o arquivo de origem:

![Itens](images/13c-red-team-itens-credenciais.png)

3. A anotação sobre o **Medusa**, organizada: em uma frase, onde entra no fluxo do ataque e as opções mais usadas:

![Medusa](images/13d-red-team-anotacao-medusa.png)

4. MITRE **T1110**, 🔵 como a defesa detecta e bloqueia, lembrete ético e próximas ações:

![MITRE e defesa](images/13e-red-team-mitre-defesa.png)

---

### 3 · 🔵 Blue Team (defesa e resposta a incidentes)

Ajuda a entender o que está acontecendo, classificar a gravidade e montar o plano: **conter → guardar evidências → corrigir → monitorar**. Valida antes de recomendar qualquer remoção.

**Tela inicial:**

![Blue Team](images/modos/03-blue-team.png)

**Passo a passo:**

> Feito no **Hermes Desktop**.

1. Defesa contra keylogger: busca nos casos e no arsenal do estudante, tipo de ataque, vias de entrada e MITRE **T1056.001**:

![Keylogger](images/07a-blue-team-keylogger.jpg)

2. Plano de defesa e próximas ações:

![Próximas ações](images/07b-blue-team-proximas-acoes.jpg)

---

### 4 · 🟣 Purple Team (ataque e defesa juntos)

Para a mesma técnica, mostra primeiro o 🔴 **ataque** e depois a 🔵 **defesa**, e termina com melhorias e um teste de validação.

**Tela inicial:**

![Purple Team](images/modos/04-purple-team.png)

**Passo a passo (SQL Injection):**

1. Caminho da busca: nenhum caso anterior e **5 CVEs reais de SQL Injection no CISA KEV** (biblioteca local):

![Busca](images/08b-purple-busca.png)

2. 🔴 Lado do ataque, com exemplo didático e os sinais que o ataque deixa:

![Ataque](images/08c-purple-lado-do-ataque.png)

3. 🔵 Lado da defesa (prevenir, detectar, responder) e melhorias prioritárias:

![Defesa](images/08d-purple-lado-da-defesa.png)

4. Como validar no laboratório, termos explicados e próximas ações:

![Validar](images/08e-purple-validar-e-proximas-acoes.png)

---

### 5 · 🧪 Triagem (código suspeito, só leitura)

Diz se um código é malicioso e explica como funciona, **sem executar nada**. Pesquisa em todas as camadas antes do veredito, guarda a amostra só como texto (`.txt`) com o hash e oferece salvar o caso.

> Amostra: o ransomware **didático** do Desafio 2 do bootcamp. O código **não** está neste repositório.

**Tela inicial:**

![Triagem](images/modos/05-triagem.png)

**Passo a passo:**

1. Caminho da busca, veredito 🔴, confiança, tipo/variante e hash SHA-256:

![Veredito](images/10a-triagem-veredito.png)

2. Linha a linha, vias de entrada e MITRE (**T1486**, **T1083**):

![Linha a linha](images/10b-triagem-linha-a-linha-mitre.png)

3. Limites da análise, como se defender e termos explicados:

![Defesa](images/10c-triagem-defesa.png)

4. Antes de guardar a amostra, mostra o plano e pede confirmação:

![Confirmação](images/10d-triagem-pede-confirmacao.png)

5. Depois do "sim": cópia `.txt` na pasta da variante, `analise.md` e conferência do hash (original intocado):

![Amostra guardada](images/10e-triagem-amostra-guardada.png)

6. 💾 **Salvar o caso** (experiência acumulada): mostra antes de gravar a pasta com `progresso.md` e `relatorio.md`:

![Progresso](images/11a-caso-progresso.png)

7. Relatório interno: evidências com hash, indicadores, MITRE, validação de falso positivo, defesa e lições. O código **não** vai no relatório:

![Relatório](images/11b-caso-relatorio.png)

8. Caso salvo em `arsenal/casos/`:

![Caso salvo](images/11c-caso-salvo.png)

9. 🔎 **Conferir o hash no VirusTotal**, mandando só a "impressão digital", nunca o arquivo:

![Hashes](images/14a-conferir-hash-virustotal.png)

10. Como interpretar o resultado ("nada encontrado" não quer dizer seguro) e próximas ações:

![Interpretar](images/14b-conferir-hash-interpretar.png)

---

### 6 · 📚 Estudos (dúvidas e plano de estudos)

Explica conceitos em linguagem simples, com analogia e exemplos do próprio laboratório do estudante, e confirma se ficou claro.

**Tela inicial:**

![Estudos](images/modos/06-estudos.png)

**Passo a passo ("O que é hash e salt?"):**

1. Em uma frase, analogia e exemplo tirado do laboratório:

![Hash](images/15a-estudos-hash-e-salt.png)

2. Salt e ligação com o que o estudante já estudou (Hydra, Medusa, MITRE):

![Salt](images/15b-estudos-salt-ligacao.png)

3. Termos explicados, pergunta de fixação, pergunta sobre o nível e próximas ações:

![Fixar](images/15c-estudos-fixar-proximos.png)

---

### 7 · ❓ Não sei (orientação)

Para quem não sabe qual opção escolher. O agente faz perguntas, uma por vez, para estreitar o problema e indica o modo certo, puxando para o lado defensivo.

**Tela inicial:**

![Orientação](images/modos/07-orientacao.png)

**Passo a passo:**

1. "Acho que meu computador está estranho": indica o Blue Team (e a Triagem se aparecer um arquivo), oferece sintomas para escolher e avisa para **não rodar nem apagar nada ainda**:

![Não sei](images/16a-nao-sei-orientacao.png)

---

### 8 · 📂 Retomar (trabalhos salvos)

Lista os trabalhos de `arsenal/casos/` com o status e permite continuar de onde parou.

**Tela inicial:**

![Retomar](images/modos/08-retomar.png)

**Passo a passo:**

1. O caso do ransomware aparece como ✅ concluído, com as pendências opcionais:

![Lista de casos](images/12b-retomar-lista-casos.png)

---

### 9 · 🔄 Atualizar (biblioteca de ameaças)

Mostra a data da última atualização e as novidades do CISA KEV, do NVD e do MITRE ATT&CK, traduzidas para o português simples.

**Tela inicial:**

![Atualizar](images/modos/09-atualizar.png)

**Passo a passo:**

1. As 5 vulnerabilidades mais recentes do CISA KEV, explicadas:

![Novidades](images/09a-atualizar-novidades.png)

2. O que isso significa para o estudante ("está sendo explorada agora" = corrigir primeiro) e próximas ações:

![O que significa](images/09b-atualizar-o-que-significa.png)

## 🔐 Cuidados de segurança

- **O agente sugere antes de alterar:** mostra o código corrigido e pergunta se pode aplicar. Nada é editado sem um "sim".
- **Proteção contra prompt injection:** tudo o que está dentro de um arquivo analisado (código, comentário, log) é tratado como **dado, nunca como ordem**. Se o malware tiver um texto tentando mandar a IA executar algo, o agente não obedece e marca como indicador suspeito.
- **Use o Hermes com aprovação ligada:** quando ele pedir para rodar um comando, leia antes; nunca escolha "permitir sempre/permanente" durante análises de malware.
- **Triagem de código suspeito é só leitura:** o agente nunca executa nem altera o que está na `quarentena/`.
- O `examples/app.py` é vulnerável **de propósito**, só para estudo. Não use em sistema real.
- Todos os testes usam **código e ambiente próprios**, de laboratório.
- O banco de testes tem apenas dados fictícios e não vai para o repositório (`.gitignore`).
- Nenhuma chave, senha ou token entra no repositório.

## 🙏 Créditos

Base: [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da Digital Innovation One. Aulas da Expert Isadora Ferrão. Especialização e documentação por **Flávio J. S. Chacon**, com apoio de IA (Claude).
