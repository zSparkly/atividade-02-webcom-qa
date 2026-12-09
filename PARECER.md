# Parecer sobre o WebCom

**Aprovado com Ressalvas** para os fluxos observados no ambiente de demonstração. Para produção, a recomendação depende de validar o fluxo no ambiente de destino sem a interferência descrita abaixo e com os controles de pagamento e segurança exigidos pelo produto.

Foram conferidos 16 casos concretos no navegador, quatro por requisito. Os resultados foram registrados no TestLink. As notas de execução identificam quando uma ficha foi aberta pelo endereço do link. O checkout foi simulado com dados fictícios. As verificações de API e as métricas de leitura do catálogo complementam a evidência funcional. O cenário JMeter mede somente a leitura de catálogo e não estabelece capacidade para o checkout.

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
