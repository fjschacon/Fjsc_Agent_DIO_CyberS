# Skill `threat-intel`

Dá ao agente uma **biblioteca de inteligência de ameaças sempre atualizável**, guardada no seu computador em `arsenal/inteligencia/`:

- **CISA KEV:** vulnerabilidades que **estão sendo exploradas de verdade** (catálogo do governo dos EUA).
- **NVD:** CVEs publicados nos últimos dias, de gravidade alta ou crítica.
- **MITRE ATT&CK:** todas as técnicas de ataque com ID e táticas (opcional).

O programa [`tools/atualizar_inteligencia.py`](../../tools/atualizar_inteligencia.py) baixa só o necessário e registra **o que é novo** desde a última vez. O agente avisa quando a biblioteca passa de 7 dias e pergunta antes de atualizar.

O arquivo que o agente segue é o [`SKILL.md`](SKILL.md).
