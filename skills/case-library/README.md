# Skill `case-library`

Dá ao agente uma **"memória de experiência"**. Depois de cada análise, incidente, triagem ou teste, ele propõe salvar um **relatório de caso** (anonimizado) em [`arsenal/casos/`](../../arsenal/). Antes de cada nova análise, ele **procura casos parecidos** e mostra o que já funcionou.

Exemplo: em uma empresa, você resolveu um ataque de força bruta em SSH. O caso fica salvo. Meses depois, em outra empresa, o agente reconhece o mesmo padrão nos logs, mostra a solução anterior e sugere como testar (com autorização) se o problema é o mesmo.

- Pergunta antes de salvar.
- Anonimiza nomes, IPs, e-mails e credenciais.
- Não guarda código malicioso funcional, só a descrição e os indicadores.

O arquivo que o agente segue é o [`SKILL.md`](SKILL.md).
