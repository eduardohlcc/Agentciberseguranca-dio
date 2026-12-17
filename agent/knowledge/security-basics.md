# Fundamentos de segurança

- **Vulnerabilidade:** fraqueza que pode ser explorada. Ex.: SQL montado com texto do usuário.
- **Ameaça:** quem ou o que pode explorar a fraqueza.
- **Risco:** chance de a ameaça explorar a vulnerabilidade, combinada com o estrago causado.

## Tríade CIA
- **Confidencialidade:** só quem pode vê os dados.
- **Integridade:** os dados não são alterados indevidamente.
- **Disponibilidade:** o sistema funciona quando precisam dele.

## Matriz de severidade

| Impacto \ Probabilidade | Baixa | Média | Alta |
|---|---|---|---|
| Alto | Média | Alta | Crítica |
| Médio | Baixa | Média | Alta |
| Baixo | Baixa | Baixa | Média |

É uma matriz simples para estudo, não substitui padrões como o CVSS.

## Boas práticas
- Usar consultas parametrizadas.
- Validar entradas no servidor.
- Armazenar senhas com hash próprio para senhas (Argon2, bcrypt ou scrypt).
- Dar a cada conta só o acesso necessário.
- Manter sistemas atualizados e expor só os serviços necessários.
- Não guardar segredos no código.
- Manter backups e registros de acesso.
