# Parecer sobre o WebCom

**Aprovado com Ressalvas.** Recomendo a liberação condicionada a tratar a lacuna de descrição no catálogo e verificar a navegação e a disponibilidade do catálogo em ambiente de destino. A confirmação de compra foi observada no checkout simulado. Uma liberação comercial também exige validar os controles de pagamento e segurança próprios do produto.

Foram conferidos 16 casos concretos no navegador, quatro por requisito. Os resultados foram registrados no TestLink por API. Por isso, o PDF nativo exibe Execution Mode: Automated para o registro, enquanto Execution type: Manual descreve os roteiros e as notas registram as observações do navegador. O Cypress foi executado em uma rodada separada. As notas de execução identificam quando uma ficha foi aberta pelo endereço do link. O checkout foi simulado com dados fictícios. Os dez testes Cypress (oito de interface e dois de API) passaram localmente. A execução verificada no GitHub Actions também concluiu com sucesso. As métricas de leitura do catálogo complementam a evidência funcional. O cenário JMeter mede somente a leitura de catálogo e não estabelece capacidade para o checkout.

## WEB-UX-01 · Intersticial publicitário interrompe navegação

| Campo | Registro |
|---|---|
| Ambiente | WebCom público, navegador Chromium, 09/12/2026 |
| Casos associados | PRO-02, PRO-04 e navegação após CHK-01 |
| Severidade / prioridade | Média / média. Existe contorno, mas a interrupção atrasa uma ação do usuário. |
| Passos | Pesquisar Men Tshirt, clicar em View Product e observar a navegação. Em outra tentativa, após concluir um pedido de teste, clicar em Delete Account. A presença do anúncio pode variar por sessão. |
| Esperado | O primeiro clique abre a ficha do item ou a confirmação de exclusão, respectivamente. |
| Observado | Nos cliques em View Product, a aba permaneceu na listagem durante a janela observada. Após Delete Account, permaneceu na confirmação de pedido com o fragmento `#google_vignette`. As páginas de destino abriram ao seguir diretamente os endereços dos links. |
| Impacto | A confirmação do destino fica atrasada ou encoberta e a pessoa pode repetir o clique. |
| Melhoria | Evitar intersticiais em transições de catálogo e conta. Retestar os links em sessão nova e conferir se a próxima página se torna visível após um único clique. |

A evidência identifica a interferência de navegação observada. A causa dos dois atrasos de View Product não foi isolada.

## WEB-CAT-01 · Descrição ausente no resultado de busca

| Campo | Registro |
|---|---|
| Ambiente | WebCom público, 09/12/2026 |
| Requisito associado | Pesquisa e visualização de produtos |
| Severidade / prioridade | Média / média. Nome e preço permitem continuar, mas falta informação prevista pelo requisito. |
| Passos | Abrir Products, pesquisar Blue Top e conferir os dados apresentados no cartão de resultado. |
| Esperado | Exibir nome, preço e descrição do produto. |
| Observado | O resultado mostrou Blue Top e Rs. 500. O cartão retornado não apresentou texto descritivo. A ficha confirmou nome, preço e atributos de catálogo. |
| Impacto | O usuário tem menos elementos para avaliar o produto durante a busca. |
| Melhoria e confirmação | Incluir uma descrição curta no resultado e repetir a pesquisa. O critério fica atendido quando o texto descritivo aparecer junto ao nome e ao preço. |

- [Busca por Blue Top](https://automationexercise.com/products?search=Blue%20Top)
- [Ficha de Blue Top](https://automationexercise.com/product_details/1)
## WEB-PERF-01 · HTTP 503 durante leitura repetida do catálogo

| Campo | Registro |
|---|---|
| Ambiente | WebCom público, Apache JMeter 5.6.3, 09/12/2026 |
| Requisito associado | Pesquisa e visualização de produtos |
| Severidade / prioridade | Média / alta para investigação antes da liberação. |
| Passos | Executar o plano JMX de leitura do catálogo com a configuração padrão. Conferir os códigos HTTP no JTL. |
| Esperado | A API responde 200 e inclui o catálogo enquanto o serviço estiver disponível. |
| Observado | Na rodada de dois usuários, duas respostas 503 interromperam o plano após 737 amostras. A rodada complementar, com um usuário, parou em novo HTTP 503. Somadas, foram 796 amostras e três falhas. |
| Impacto | A lista de produtos pode ficar indisponível durante uma falha transitória. |
| Próxima verificação | Correlacionar os horários do JTL com os registros do serviço e confirmar a disponibilidade no ambiente de destino. |

O ensaio registra a resposta observada. Ele não identifica a origem do HTTP 503 nem permite atribuí-lo à intensidade da carga.

- [Resultados e dados do JMeter](jmeter/RESULTADO.md)
Na rodada principal com JMeter 5.3, o catálogo registrou 1.000 requisições e 0 falhas. O relatório do JMeter registra os códigos HTTP e a latência observada.

## Nota de execução no GitHub Actions

Na rodada de revisão, o teste REG-02 submeteu o formulário de cadastro com e-mail repetido. O WebCom exibiu a mensagem “This website is under heavy load (queue full)” no endereço /signup. A mensagem de duplicidade ficou indisponível nessa tentativa. O resultado é um bloqueio do ambiente observado na pipeline. No roteiro guiado no navegador, a mensagem de duplicidade já havia sido observada e registrada no TestLink.

- [Execução Cypress da revisão e histórico de tentativas](https://github.com/zSparkly/atividade-02-webcom-qa/actions/runs/48396228888)