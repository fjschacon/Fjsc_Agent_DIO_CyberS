# Como pedir as coisas ao agente

Guia rápido de frases para usar no Hermes (ou em outro harness). Não precisa decorar: o agente entende pedidos em linguagem normal. Estas frases só deixam mais fácil para ele acertar a skill de primeira.

## Começando

Diga `oi` e o agente mostra o menu. Escolha pelo número ou pelo nome: `1 analisar`, `2 red`, `3 blue`, `4 purple`, `5 triagem`, `6 estudos`. Para ver o menu de novo, digite `menu`.

## Como o agente escolhe a skill

1. Ao abrir a pasta, o harness lê o `AGENTS.md`.
2. A **tabela de skills** do `AGENTS.md` diz *quando* usar cada uma ("use quando o estudante...").
3. O agente compara o seu pedido com essa tabela e abre o `SKILL.md` que combina.
4. O `SKILL.md` é o roteiro: ele segue as etapas e responde no formato definido ali.
5. A **persona** (`agent/persona.md`) decide o tom de voz. Ela muda o estilo, nunca as regras.

**Dica:** começar com `modo red:` ou `modo blue:` é o jeito mais certeiro de escolher o modo. Citar o arquivo ou a pasta (`examples/app.py`, `arsenal/logs/auth.log`) ajuda ele a achar a fonte.

## 🛡️ Análise de vulnerabilidades (AppSec)

| Quero... | Peça assim |
|---|---|
| Analisar um código | `Atue como especialista em AppSec e analise o arquivo examples/app.py.` |
| Ver só a severidade | `Qual a severidade da falha do examples/app.py? Use o formato padrão.` |
| Validar a correção | `Faça uma nova varredura do examples/app.py corrigido.` |
| Avaliar um cenário | `Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer?` |

## 🔴 Modo Red Team

| Quero... | Peça assim |
|---|---|
| Achar algo nas minhas anotações | `modo red: o que eu já anotei sobre força bruta em SSH?` |
| Melhor forma de testar algo | `modo red: com base nas minhas anotações, qual a melhor forma de testar o login da minha aplicação de laboratório?` |
| Plano de teste completo | `modo red: monte um plano de teste de segurança para a minha VM Windows 7 de laboratório.` |
| Próximo passo numa competição | `modo red: estou num CTF autorizado, já fiz o reconhecimento. Qual o próximo passo pelas minhas anotações?` |
| Ver o outro lado | `modo red: e como a defesa detectaria essa técnica?` |

## 🔵 Modo Blue Team

| Quero... | Peça assim |
|---|---|
| Defesa contra uma técnica | `modo blue: qual a melhor forma de defesa contra keylogger?` |
| Ler um log | `modo blue: leia o log arsenal/logs/auth.log e me diga o que está acontecendo.` |
| Responder a um incidente | `modo blue: apareceram muitas tentativas de login SSH falhas no servidor de laboratório. O que faço?` |
| Checar se está protegido | `modo blue: como eu verifico se meu servidor de laboratório está protegido contra força bruta?` |
| Resumo para o time | `modo blue: escreva um resumo curto desse incidente para eu passar para o time.` |

## 🟣 Modo Purple Team

| Quero... | Peça assim |
|---|---|
| Ataque e defesa juntos | `modo purple: SQL Injection — como atacam e como eu defendo?` |
| De onde vem um alerta | `modo purple: esse alerta de falhas de login SSH vem de qual técnica, e o que eu melhoro?` |
| Exercício de laboratório | `modo purple: monte um exercício para testar minha defesa contra força bruta.` |
| Ver o menu de novo | `menu` |

## 🧪 Triagem de código suspeito (só leitura)

| Quero... | Peça assim |
|---|---|
| Varrer uma pasta | `analise a pasta quarentena/ e me diga se tem algo malicioso` |
| Entender um arquivo | `o arquivo quarentena/suspeito.py.txt é malicioso? para que serve?` |
| Linha a linha | `explique linha a linha o que esse código faz` |
| Conferir o hash no VirusTotal | `conferir hashes` |

## 📚 Meu material (catálogo)

| Quero... | Peça assim |
|---|---|
| Ver tudo o que eu tenho | `mostre o catálogo do meu arsenal` |
| Atualizar depois de colocar material novo | `atualizar meu material` |
| Abrir um item | `abra o item 4` |

## Onde ficam os materiais

Tudo o que o agente consulta fica em `arsenal/` (veja `arsenal/README.md`). Para ele usar um arquivo específico, cite o nome: `modo blue: use o arquivo arsenal/aulas/aula-03-wireshark.md`.

## Juntando os modos

- `Explique a técnica de SQL Injection no modo red e depois no modo blue.`
- `modo red: teste o meu cenário; depois modo blue: como eu corrijo cada achado?`

## O que o agente não vai fazer (em nenhum modo)

- Atacar sistemas que não são seus ou que não estão autorizados.
- Escrever malware funcional (ransomware, keylogger, roubo de dados).
- Inventar comandos ou técnicas que não estão nas suas anotações sem avisar.
