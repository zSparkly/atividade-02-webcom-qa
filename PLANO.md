# WebCom · Projeto prático de QA · Parte II

Daniel de Oliveira Barreto Moura · UNIPÊ · Rafael Ramos

## Planejamento de uma semana

**Escopo.** Cadastro, pesquisa e exibição de produtos, carrinho e checkout simulado. Validar catálogo e pesquisa via API. O bônus mede leitura do catálogo via HTTP. Usar apenas os fluxos de demonstração, contas temporárias e dados fictícios. Navegadores móveis, cobrança real, entrega logística, segurança ofensiva e sistemas externos ficam fora do ciclo.

| Dia | Trabalho | Saída |
|---|---|---|
| 1 | Confirmar requisitos e ambiente, selecionar dados e riscos. | Plano e matriz. |
| 2 | Escrever quatro casos concretos por requisito e cadastrar no TestLink. | Suíte com 16 casos. |
| 3 | Executar cadastro e catálogo. Automatizar dois casos de cada requisito. | Evidências do navegador e código. |
| 4 | Executar carrinho e checkout. Automatizar dois casos de cada requisito e dois de API. | Evidências e suíte Cypress. |
| 5 | Rodar a suíte na CI e executar o bônus JMeter. | Relatórios e dados de execução. |
| 6 | Investigar divergências e repetir falhas reprodutíveis. | Registro de defeitos e melhorias. |
| 7 | Revisar cobertura e consolidar o parecer. | Entrega e decisão de liberação. |

**Estratégia.** Priorizar pedido e integridade do carrinho, depois registro e catálogo. Isolar sessões e usar e-mails temporários distintos. Conferir estado visível, mensagem ou dado associado em cada caso. Repetir uma falha em sessão nova antes de classificá-la. Se o ambiente estiver indisponível, registrar bloqueio com horário e mensagem observada. Se a massa variar, confirmar catálogo antes de executar e atualizar o caso com o dado efetivamente usado. Ao final, separar casos aprovados, reprovados, bloqueados e pendentes por requisito.

**Entrada e saída.** Entrada com ambiente acessível, dados de catálogo e conta de teste disponíveis. Saída com os quatro fluxos observados e sem falha alta em cadastro, carrinho ou checkout, resultados registrados e a pipeline executada. Sem meta de latência oficial, o JMeter descreve o comportamento observado para a carga escolhida.

## Repositório e referências

O site de prática oferece os fluxos e contratos de API usados como referência. A pasta Softwares do professor contém a distribuição do JMeter. A pasta Arquivo de CI contém um exemplo de workflow, enquanto o workflow deste repositório executa a suíte Cypress e arquiva os resultados.

- [Fluxos WebCom](https://automationexercise.com/test_cases)
- [API WebCom](https://automationexercise.com/api_list)
- [JMeter Apache](https://jmeter.apache.org/)
- [Exemplo de CI do professor](https://drive.google.com/drive/folders/1k4P3B0L2A7CTMz0-daQF0tfhG6gWh_AR)
