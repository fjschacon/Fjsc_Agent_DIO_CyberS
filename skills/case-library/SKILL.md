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
4. **Amostra guardada como evidência, fora do relatório.** O código malicioso encontrado **não vai colado dentro do relatório** (o relatório pode ser compartilhado e o antivírus pode apagá-lo). Em vez disso, com o "sim" do estudante:
   - guarde uma **cópia da amostra** em `quarentena/casos/<id-do-caso>/`, com `.txt` no fim do nome (ex.: `github.pyw.txt`), para não ser executada;
   - calcule e anote o **hash SHA-256** da amostra (a "impressão digital" do arquivo);
   - no relatório, registre **onde a amostra foi encontrada**, onde a cópia está guardada, o hash e **trechos curtos explicados** (as linhas que mostram o comportamento malicioso).
   - Nunca melhore, complete ou "conserte" a amostra.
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

> 📌 **Relatório interno do arsenal (não enviar ao cliente).** Este registro serve para consulta futura: se uma situação parecida aparecer, aqui está o passo a passo do que foi feito. Também pode ser usado para planejar **testes de segurança autorizados** (modo Red Team) e para **estudo**. A amostra está guardada como texto não executável em `quarentena/casos/`.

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

## Evidências
- **Arquivo encontrado:** <caminho original, ex.: pasta de inicialização do usuário> — <nome do arquivo>
- **Cópia preservada em:** quarentena/casos/<id-do-caso>/<arquivo>.txt
- **SHA-256:** <hash>
- **Trechos que mostram o comportamento:** <poucas linhas, cada uma com explicação>

## Explicação linha a linha da amostra
| Linha(s) da cópia | O que faz | Por que é malicioso / o que revela |
|-------------------|-----------|------------------------------------|
| <ex.: 1–3> | <explicação simples> | <ex.: importa biblioteca de captura de teclado> |

## Indicadores (para reconhecer de novo)
- <padrão de log, nome de arquivo, hash SHA-256, porta, comportamento>

## Técnicas MITRE ATT&CK
- <ID — nome>

## Como foi resolvido (Blue Team)
1. Contenção: …
2. Correção: …
3. Monitoramento: …

## Como testar se outro ambiente tem o mesmo problema (Red Team, autorizado)
> Com autorização formal assinada. **Não se executa a amostra capturada no cliente**: testa-se se as mesmas brechas existem.
- **Via de entrada:** o usuário consegue baixar e executar esse tipo de arquivo (ex.: `.pyw`)?
- **Detecção:** o antivírus/EDR reconhece o hash ou o padrão desta amostra?
- **Persistência:** é possível criar algo que inicie com o sistema sem permissão de administrador?
- **Saída de dados:** a máquina consegue enviar dados para fora (e-mail, HTTP) sem bloqueio?
- **Resultado:** cada item vira "vulnerável / protegido" com a correção sugerida.

## Para estudo
- <conceitos que este caso ensina e onde aprofundar>

## Lições aprendidas
- <o que fazer diferente da próxima vez>

## Fontes consultadas
- <links oficiais usados para a solução>
```

## Relatório para o cliente (opcional)

Se o estudante pedir, gere uma versão **para o cliente**, **sem código e sem a amostra**: em palavras simples, o que aconteceu, o risco, o que foi feito, o que o cliente deve fazer agora e recomendações. Salve como `arsenal/casos/<mesmo-nome>-cliente.md`.

## Como usar um caso antigo numa situação nova

1. Compare os **indicadores** do caso novo com os dos casos salvos (nome de arquivo, hash SHA-256, padrões de log, comportamento).
2. Se o hash for igual: é **a mesma amostra**. Mostre o relatório anterior e o que resolveu.
3. Se o hash for diferente, mas o comportamento parecido: é **uma variante**. Compare as duas amostras lado a lado (só leitura) e aponte o que mudou.
4. Proponha aplicar a solução anterior, adaptada ao ambiente atual, e registrar o novo caso.

## Lembre-se

- A biblioteca fica **só no seu computador**: `arsenal/` não vai para o GitHub.
- Mesmo assim, anonimize: o arquivo pode ser copiado ou compartilhado sem querer um dia.
- Quanto mais casos registrados, melhores as respostas futuras.
