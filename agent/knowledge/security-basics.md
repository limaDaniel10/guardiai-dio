# Fundamentos para a conversa

Uma vulnerabilidade é uma fraqueza. A ameaça é aquilo que pode tirar proveito dela ou causar dano. O risco depende da probabilidade de isso acontecer e do impacto esperado.

- Confidencialidade — quem poderia ler dados sem autorização?
- Integridade — alguém poderia alterar registros indevidamente?
- Disponibilidade — quem ficaria sem acesso ao serviço?

Ao revisar consultas, confira se os valores são passados como parâmetros. Use dados fictícios e dê à aplicação somente as permissões necessárias.

## Régua do exercício

Impacto baixo significa dano limitado e reversível com dados de teste. Médio indica interrupção parcial ou retrabalho relevante. Alto envolve informação sensível exposta, perda grave ou serviço essencial indisponível.

Probabilidade baixa exige barreiras verificadas e acesso restrito. Média indica acesso possível com pré-requisitos. Alta exige evidência de que a condição está acessível e sem barreira eficaz. Exposição pública sozinha não confirma uma falha.

| Impacto / probabilidade | Baixa | Média | Alta |
| --- | --- | --- | --- |
| Baixo | Baixa | Baixa | Média |
| Médio | Baixa | Média | Alta |
| Alto | Média | Alta | Crítica |

Esta matriz é didática. Se um dos eixos for desconhecido, deixe a severidade indeterminada. Nunca substitua informação ausente por risco baixo.
