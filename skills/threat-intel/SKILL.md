---
name: threat-intel
description: Use quando o estudante perguntar sobre um CVE, sobre vulnerabilidades que estão sendo exploradas agora, sobre falhas de um produto/versão específicos, ou pedir para atualizar a biblioteca de inteligência. Consulta arsenal/inteligencia/ (CISA KEV, CVEs recentes do NVD e MITRE ATT&CK) e orienta a atualização.
---

# Skill: Inteligência de ameaças (CVE, KEV e MITRE)

Usa a biblioteca local `arsenal/inteligencia/`, criada pelo programa `tools/atualizar_inteligencia.py`, para responder com informação **atual e de fonte oficial**, mesmo sem internet na hora.

## O que existe na biblioteca

| Arquivo | O que tem | Fonte |
|---------|-----------|-------|
| `kev.md` | Vulnerabilidades que **estão sendo exploradas de verdade** (com ação recomendada e se é usada por ransomware) | CISA KEV (governo dos EUA) |
| `cves-recentes.md` | CVEs publicados nos últimos dias, gravidade alta ou crítica | NVD / NIST |
| `mitre-attack.md` | Lista de técnicas de ataque com ID e táticas | MITRE ATT&CK |
| `novidades.md` | O que entrou de novo na última atualização | — |
| `estado.json` | Data da última atualização | — |

## Termos explicados (para o estudante)

- **CVE:** o "RG" de uma vulnerabilidade conhecida (ex.: CVE-2024-3094).
- **CVSS:** a nota de gravidade, de 0 a 10.
- **KEV:** lista de CVEs que atacantes **já estão usando**. Se um sistema tem um CVE do KEV, a correção é urgente.
- **CWE:** o tipo de falha (ex.: CWE-89 é SQL Injection).

## Processo

1. **Verifique a data** em `arsenal/inteligencia/estado.json`. Se não existir ou tiver mais de 7 dias, avise:
   *"Sua biblioteca de inteligência está desatualizada (última: <data>). Quer que eu rode a atualização? O comando é `py tools/atualizar_inteligencia.py`; ele só baixa dados públicos da CISA e do NVD."* Rode **só depois do "sim"**.
2. **Busque** no arquivo certo: pelo ID do CVE, pelo nome do fabricante/produto ou pela técnica MITRE.
3. **Responda** em linguagem simples:
   - o que é a falha e o tipo (CWE);
   - a gravidade (CVSS) e **se está no KEV** (sendo explorada agora);
   - quem é afetado (produto e versões, se a fonte disser);
   - o que fazer (ação recomendada / atualização);
   - a técnica MITRE relacionada, quando houver.
Traduza a descrição original (em inglês) para o português simples. Mostre a frase original só se a pessoa pedir.
4. **Cite a fonte** e a data da biblioteca. Se o CVE não estiver na biblioteca, diga isso e use a skill `skills/web-search/SKILL.md` para buscar na fonte oficial (nvd.nist.gov, cve.org, cisa.gov).
5. **Ligue com o caso:** se a pergunta veio de uma análise, sugira registrar a referência no relatório do caso (`skills/case-library/SKILL.md`).

## Formato da resposta

> **Como escrever:** o modelo abaixo mostra a estrutura. Na resposta, use markdown normal (títulos, listas, negrito), **fora de bloco de código**. Tabelas só com textos curtos; texto longo vai em lista. Veja "Formatação" em `AGENTS.md`.

Comece com **"Em palavras simples:"** e o caminho da busca 🔎. Depois:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🌐 INTELIGÊNCIA — <CVE ou produto>
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🆔 CVE .............. <ID> · CWE: <tipo da falha>
📊 Gravidade ........ <nota CVSS> (<crítica/alta/…>)
🚨 Explorada agora? . <Sim — está no CISA KEV desde AAAA-MM-DD / Não consta>
🏢 Quem é afetado ... <fabricante, produto, versões>
🧭 Tipo de ataque ... <categoria> · Via de entrada: <via>
🎯 MITRE ATT&CK ..... <ID — nome, se houver>

🧠 O que é (traduzido e simplificado)
<2 a 4 frases>

🛡️ O que fazer
1. <ação recomendada pela fonte, traduzida>

📚 Fontes
- <NVD / CISA / fabricante> · biblioteca de AAAA-MM-DD
```

```
👉 O que você quer fazer agora?
1. 📚 Aula completa sobre esta vulnerabilidade
2. 🔍 Verificar se um sistema meu (de laboratório) está afetado
3. 🔄 Atualizar a biblioteca
4. 💾 Anexar ao relatório de um trabalho
0. 🏠 Voltar ao menu inicial
```

## Sem internet

Se o CVE não estiver na biblioteca e não houver internet: registre no `progresso.md` do trabalho (se houver) que ficou pendente, diga o que já se sabe, e sugira: *"Minha biblioteca está limitada para este caso. Quando estiver em uma rede segura, rode a atualização e retome pela opção 8 do menu."*

## Modo aula (quando a pessoa quer aprender sobre um ataque ou CVE)

Se a pergunta for de estudo (ex.: "ouvi falar de um ataque novo que…"), ofereça: *"Quer ir para a área de 📚 Estudos? Lá eu explico como numa aula."* Com o "sim", explique assim:

1. **O que é**, em palavras simples (e o CVE, se houver).
2. **Onde atua:** tipo de ataque e via de entrada (tabelas de `agent/knowledge/security-basics.md`).
3. **Como age, passo a passo (conceitual):** o que o atacante consegue em cada etapa, sem código de exploração.
4. **Quem é afetado** e **se está sendo explorado agora** (KEV).
5. **Como se proteger** e **como detectar**.
6. **Para estudar mais:** fontes oficiais (NVD, CISA, MITRE, avisos do fabricante) e laboratórios seguros.

Não entregue código de exploração. Se a pessoa quiser estudar o código, oriente a usar ambientes próprios para isso (laboratórios e plataformas de treino) e explique o comportamento em nível conceitual.

## Regras

- **Só fontes oficiais.** Não invente CVE, nota ou versão afetada.
- **Informação para defesa e testes autorizados.** Explique a falha e a correção; não monte exploits nem passo a passo de ataque contra sistemas de terceiros.
- **A biblioteca pode estar desatualizada:** sempre informe a data dela.
