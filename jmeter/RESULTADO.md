# JMeter · leitura do catálogo WebCom

Executado em 09/12/2026 com Apache JMeter 5.6.3, em modo não gráfico. O plano usa GET em https://automationexercise.com/api/productsList e verifica HTTP 200 e presença de products no corpo.

Cada usuário aguarda um segundo antes de enviar a próxima amostra. O plano para ao primeiro erro para respeitar a disponibilidade do ambiente público. O ramp-up configurado foi de dois segundos.

| Rodada | Usuários | Iterações por usuário planejadas | Amostras | Falhas | Respostas | Média | P95 | Vazão |
|---|---:|---:|---:|---:|---|---:|---:|---:|
| 1 | 2 | 500 | 737 | 2 | 735 × HTTP 200, 2 × HTTP 503 | 520,33 ms | 1032,30 ms | 1,31 req/s |
| 2 | 1 | 263 | 59 | 1 | 58 × HTTP 200, 1 × HTTP 503 | 636,44 ms | 1392,00 ms | 0,61 req/s |

**Total observado: 796 requisições, 793 bem-sucedidas e 3 falhas (0,38%).**

A primeira rodada parou com 737 amostras após dois HTTP 503. A parada graciosa permitiu concluir a requisição do segundo usuário já em curso.
A rodada complementar buscou as 263 requisições restantes com um usuário virtual.
As duas rodadas registradas ficaram abaixo da meta de 1.000 requisições.

A vazão inclui a pausa configurada e a latência da rede. Este teste mede somente leitura do catálogo, sem meta de latência oficial. Os HTTP 503 registram indisponibilidade observada, com causa a investigar.

[Plano JMX](webcom.jmx)

- Rodada 1 · [amostras JTL](evidencias/rodada-1.jtl) · [estatísticas do dashboard](evidencias/rodada-1-estatisticas.json)
- Rodada 2 · [amostras JTL](evidencias/rodada-2.jtl) · [estatísticas do dashboard](evidencias/rodada-2-estatisticas.json)

## Validação na versão do professor

O manifesto do ApacheJMeter.jar disponibilizado no Drive indica Apache JMeter 5.3. O plano JMX da entrega foi validado com a instalação do JMeter 5.3 da Área de Trabalho de Daniel, usando Java 8 (Eclipse Temurin 8u514).

Foi feita uma rodada curta com um usuário virtual e quatro iterações. As quatro requisições retornaram HTTP 200 e passaram nas asserções. As 796 amostras das rodadas de carga acima foram obtidas na versão 5.6.3 e permanecem identificadas separadamente.

- [Amostras do JMeter 5.3](evidencias/compatibilidade-53.jtl)
- [Estatísticas da rodada no JMeter 5.3](evidencias/compatibilidade-53-estatisticas.json)
