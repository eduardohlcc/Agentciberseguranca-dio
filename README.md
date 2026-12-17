# DIO Agent: mentor de cibersegurança

Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para analisar vulnerabilidades.

## Por quê
Para que o agente não responda de imediato: ele deve entender o contexto, avaliar impacto, probabilidade e severidade e orientar a correção. Nenhum modelo é treinado, só há arquivos novos e ajustados.

## O que foi criado ou alterado
- `skills/vulnerability-analysis/SKILL.md`: roteiro e regras defensivas
- `skills/vulnerability-analysis/README.md`: explicação para pessoas
- `agent/knowledge/security-basics.md`: conceitos, CIA, matriz e boas práticas
- `agent/persona.md`: modo mentor de cibersegurança
- `AGENTS.md`: registro da skill na tabela
- `lab/app.py`: login **propositalmente vulnerável**, só para estudo local

As demais skills do projeto original continuam disponíveis (veja o `AGENTS.md`).

## Como rodar
1. Instale o [Hermes](https://hermes-agent.nousresearch.com/docs) e configure um modelo.
2. Clone este repositório e abra um terminal na pasta dele.
3. Rode `hermes`.
4. Peça: "Como especialista em AppSec, analise o lab/app.py, explique a falha, cite a técnica do MITRE ATT&CK e reescreva o código."

## Melhoria escolhida
Formato fixo de análise, com impacto, probabilidade e severidade, para comparar casos.
