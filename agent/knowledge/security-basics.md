# Fundamentos de segurança

Base de conhecimento para a skill `skills/vulnerability-analysis/SKILL.md`. Use estes termos e esta matriz em toda análise, para as respostas ficarem consistentes.

## Conceitos-chave

| Termo | O que é | Exemplo |
|-------|---------|---------|
| **Vulnerabilidade** | Uma fraqueza no sistema, no código ou na configuração. | Consulta SQL montada juntando o que o usuário digitou. |
| **Ameaça** | Quem ou o que pode tirar proveito da fraqueza. | Uma pessoa mal-intencionada, um programa automatizado. |
| **Risco** | A chance de a ameaça explorar a vulnerabilidade, combinada com o dano que isso causa. | Login que pode ser burlado em um sistema com dados de clientes. |
| **Exploração** | O ato de usar a vulnerabilidade na prática. | Entrar sem saber a senha. |
| **Mitigação** | Uma ação que reduz ou elimina o risco. | Trocar por consulta parametrizada. |
| **Risco residual** | O que sobra de risco depois da mitigação. | Senhas ainda guardadas sem proteção. |

Ideia central: **risco = probabilidade × impacto**. Uma vulnerabilidade só vira risco alto se existe quem a explore e se o estrago for grande.

## Tríade CIA (confidencialidade, integridade e disponibilidade)

| Pilar | Pergunta | Quando é quebrado |
|-------|----------|-------------------|
| **Confidencialidade** | Só quem pode, vê? | Vazamento de senhas ou dados pessoais. |
| **Integridade** | Os dados continuam corretos e sem alteração indevida? | Alguém altera ou apaga registros. |
| **Disponibilidade** | O sistema está acessível quando precisam? | Serviço fora do ar. |

Em toda análise, diga quais pilares o achado afeta.

## Escala e matriz de severidade

**Impacto** (se for explorado): Alto, Médio ou Baixo.
**Probabilidade** (neste contexto): Alta, Média ou Baixa.

| | Probabilidade Baixa | Probabilidade Média | Probabilidade Alta |
|---|---|---|---|
| **Impacto Alto** | Média | Alta | **Crítica** |
| **Impacto Médio** | Baixa | Média | Alta |
| **Impacto Baixo** | Baixa | Baixa | Média |

A probabilidade depende do **contexto** (exposto na internet? dados sensíveis? quem tem acesso?). Por isso a skill pergunta o contexto antes de classificar.

## Boas práticas (resumo)

- **Separar comando de dados:** use consultas parametrizadas, nunca monte SQL juntando texto.
- **Validar a entrada:** trate tudo o que vem de fora como não confiável.
- **Menor privilégio:** cada usuário e cada conta de banco com o mínimo de permissão necessária.
- **Proteger senhas:** guardar só o *hash* (com sal), nunca a senha em texto puro.
- **Segredos fora do código:** chaves e senhas em variáveis de ambiente ou arquivo `.env`, que não vai para o repositório.
- **Defesa em profundidade:** várias camadas (firewall, autenticação, logs), porque uma pode falhar.
- **Manter atualizado:** sistema e bibliotecas com as correções em dia.
- **Registrar e monitorar:** logs ajudam a detectar e investigar.
- **Mensagens de erro discretas:** não mostrar detalhes internos ao usuário.
- **Testar só no que é seu:** laboratório próprio e com autorização.

## Tipos de ataque (categorias)

Toda análise começa dizendo em qual categoria o caso se encaixa (pode ser mais de uma):

| Categoria | O que é | Exemplos |
|-----------|---------|----------|
| 🌐 **Web / aplicação** | Falha em site, API ou sistema | SQL Injection, XSS, login sem proteção |
| 🖧 **Rede** | Ataque pelo tráfego ou por serviços expostos | Varredura de portas, interceptação (MITM), negação de serviço |
| 🔑 **Credenciais** | Descobrir ou roubar senhas | Força bruta, senhas vazadas, senhas fracas |
| 🧠 **Engenharia social** | Enganar a pessoa para ela agir | Phishing, anexo falso, ligação fingindo ser do suporte |
| 🦠 **Malware** | Programa malicioso rodando na máquina | Keylogger, ransomware, trojan |
| 🖥️ **Configuração / infraestrutura** | Sistema mal configurado ou desatualizado | Porta aberta sem necessidade, senha padrão, sistema sem atualização |
| 🚪 **Físico** | Acesso direto ao equipamento | Pendrive deixado na mesa, máquina desbloqueada |

## Vias de entrada (como o ataque chega até a vítima)

Para cada caso, liste as vias de entrada **possíveis** e diga qual é a **mais provável**:

| Via de entrada | Como acontece | MITRE (tática Acesso Inicial) |
|----------------|---------------|-------------------------------|
| 📧 Phishing / anexo / download | A pessoa abre um anexo, baixa um arquivo ou clica num link | T1566 (Phishing) |
| 👆 Execução pelo usuário | A pessoa mesma roda o programa achando que é legítimo | T1204 (User Execution) |
| 🔑 Força bruta / senha roubada | O atacante descobre a senha e entra | T1110 (Brute Force), T1078 (Valid Accounts) |
| 🌐 Serviço exposto na internet | O atacante explora uma falha em site ou servidor | T1190 (Exploit Public-Facing Application) |
| 🖥️ Acesso remoto | RDP, SSH ou VPN mal protegidos | T1133 (External Remote Services) |
| 💾 Mídia removível / físico | Pendrive ou acesso direto à máquina | T1091 (Replication Through Removable Media) |
| 📦 Programa ou atualização adulterada | Software legítimo que veio "contaminado" | T1195 (Supply Chain Compromise) |

**Exemplo — keylogger:** categoria 🦠 Malware (+ 🧠 Engenharia social). Vias mais prováveis: a pessoa baixa e executa um arquivo disfarçado (phishing / execução pelo usuário). Vias possíveis, mas mais trabalhosas: senha roubada ou força bruta para entrar e instalar, ou acesso físico com pendrive. Defesa principal: não executar arquivos de origem desconhecida, antivírus atualizado, conta sem privilégio de administrador, bloquear envio de dados para fora (filtro de saída).

## Referências para classificar

- **MITRE ATT&CK:** catálogo de táticas e técnicas de atacantes. Para exploração de uma aplicação exposta, a técnica geralmente citada é a **T1190 (Exploit Public-Facing Application)**. Confira sempre em https://attack.mitre.org.
- **CWE:** catálogo de tipos de falha. **CWE-89** é a injeção de SQL.
- **OWASP Top 10:** lista das falhas mais comuns em aplicações web. A injeção de código está nela.

Se não tiver certeza do identificador exato, diga e peça para o estudante conferir na fonte oficial. Não invente.

## Exemplo resumido: SQL Injection

- **O que é:** a aplicação monta um comando SQL juntando o texto digitado pelo usuário. O banco não sabe distinguir o que é comando do que é dado, e passa a tratar parte da entrada como comando.
- **Pilares afetados:** confidencialidade (leitura de dados), integridade (alteração de dados) e, em casos graves, disponibilidade.
- **Mitigação principal:** consulta parametrizada (comando e dados enviados separados).
- **Complementos:** menor privilégio na conta do banco, hash de senha, validação de entrada, mensagens de erro discretas.

## Limites

Estas informações são para **estudo e defesa**, em código e servidores do próprio estudante, de laboratório. Não são para testar sistemas de terceiros.
