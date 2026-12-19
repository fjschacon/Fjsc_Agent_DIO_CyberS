---
name: case-library
description: Use para (1) REGISTRAR um caso depois de uma análise, incidente, triagem ou teste (o que aconteceu, como foi o ataque, como foi resolvido) e (2) BUSCAR casos parecidos já resolvidos antes de começar uma análise nova. É a "memória de experiência" do agente, guardada em arsenal/casos/.
---

# Skill: Biblioteca de casos (experiência acumulada)

O agente não aprende sozinho entre conversas: ele **lembra pelo que está escrito em arquivos**. Esta skill transforma cada trabalho em um **relatório de caso** em `arsenal/casos/`. Assim, na próxima vez que algo parecido aparecer, o agente encontra o que funcionou antes.

## Quando usar

- **Buscar:** no início de qualquer análise de segurança (Analisar, Red, Blue, Purple, Triagem), antes de sugerir soluções.
- **Registrar:** no fim de uma análise, incidente, triagem ou teste que trouxe algo útil, **sempre perguntando antes** ("Quer que eu salve este caso na biblioteca?").
- Quando o estudante pedir: "o que já vimos parecido com isso?", "salva esse caso", "lista os casos de força bruta".

## Regras (obrigatórias)

1. **Pergunte antes de salvar.** Mostre o relatório completo e só grave depois do "sim" (regra "Sugira antes de alterar" do `AGENTS.md`).
2. **Anonimize sempre.** Nunca grave nome de empresa ou cliente, nomes de pessoas, e-mails, IPs públicos reais, domínios reais, usuários ou senhas. Troque por rótulos: `Cliente-A`, `servidor-web-1`, `IP-externo-1`, `usuario-x`.
3. **Sem segredos.** Nenhuma senha, chave, token ou hash de senha real no relatório.
4. **Sem código malicioso funcional.** Não copie o código malicioso inteiro para o relatório. Descreva o comportamento, cite trechos curtos só se necessário para reconhecer o padrão, e registre indicadores (nome do arquivo, hash SHA-256, padrões de log). A amostra original continua na `quarentena/`.
5. **Fato separado de suposição.** Marque o que foi confirmado e o que é hipótese.
6. **Autorização registrada.** Todo caso de trabalho em empresa deve indicar que havia autorização para os testes.

## Como BUSCAR casos parecidos

1. Liste os arquivos de `arsenal/casos/`.
2. Procure por palavras-chave do caso atual: tipo de ataque, técnica MITRE, serviço afetado (SSH, Apache, login web), indicadores (nome de arquivo, padrão de log).
3. Se achar algo parecido, mostre assim:

```
## Casos parecidos encontrados

| Caso | Data | Semelhança | O que resolveu |
|------|------|------------|----------------|
| arsenal/casos/<arquivo> | <data> | <o que bate> | <solução usada> |

Sugestão: <aplicar ou testar a mesma solução, adaptada ao ambiente atual>
```

4. Deixe claro que é **uma pista, não uma certeza**: o ambiente novo pode ser diferente. Proponha confirmar com uma verificação antes de aplicar.

## Como REGISTRAR um caso

Nome do arquivo: `AAAA-MM-DD-<tipo>-<resumo>.md` (ex.: `2026-12-19-forca-bruta-ssh-servidor-web.md`).

Modelo:

```
# Caso: <título curto>

- **Data:** AAAA-MM-DD
- **Ambiente:** <laboratório | Cliente-A (anonimizado) | competição>
- **Autorização:** <sim, por quem/como — sem nomes reais>
- **Modo usado:** <Analisar | Red | Blue | Purple | Triagem>
- **Tags:** <ex.: força-bruta, ssh, T1110, linux>

## Em palavras simples
<2 a 3 frases: o que aconteceu e como terminou>

## Tipo de ataque e via de entrada
<categoria + via mais provável>

## O que foi analisado
<arquivos, logs, código — sem dados sensíveis>

## Como o ataque funcionava (conceitual)
<passo a passo, sem código malicioso funcional>

## Indicadores (para reconhecer de novo)
- <padrão de log, nome de arquivo, hash SHA-256, porta, comportamento>

## Técnicas MITRE ATT&CK
- <ID — nome>

## Como foi resolvido (Blue Team)
1. Contenção: …
2. Correção: …
3. Monitoramento: …

## Como testar se outro ambiente tem o mesmo problema (Red Team, autorizado)
- <verificações seguras, sem causar dano>

## Lições aprendidas
- <o que fazer diferente da próxima vez>

## Fontes consultadas
- <links oficiais usados para a solução>
```

## Lembre-se

- A biblioteca fica **só no seu computador**: `arsenal/` não vai para o GitHub.
- Mesmo assim, anonimize: o arquivo pode ser copiado ou compartilhado sem querer um dia.
- Quanto mais casos registrados, melhores as respostas futuras.
