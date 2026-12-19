# Skill `code-triage`

Faz o agente funcionar como um **analista de malware de primeira triagem**: lê um código ou uma pasta, diz se é **malicioso, suspeito ou seguro**, explica o que faz (até linha a linha) e aponta os indicadores, com a técnica MITRE ATT&CK.

- **Somente leitura:** nunca executa, altera ou apaga os arquivos analisados.
- **Pasta padrão:** [`quarentena/`](../../quarentena/), privada (não vai para o GitHub).
- **Não melhora malware:** explica para defender, nunca deixa o código mais eficaz.

O arquivo que o agente segue é o [`SKILL.md`](SKILL.md).
