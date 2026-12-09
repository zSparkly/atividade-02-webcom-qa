# WebCom · Teste de Software para Sistemas Web

Daniel de Oliveira Barreto Moura · UNIPÊ · Projeto prático, Parte II

O projeto avalia o WebCom no site Automation Exercise. O convite de colaboração para faellima foi enviado. [Abrir o site avaliado](https://automationexercise.com/)

## Roteiro de correção

| Etapa do enunciado | O que conferir | Material |
|---|---|---|
| **Planejamento** | Plano de uma semana com escopo, estratégia, cobertura e contingências. | [Plano de testes em PDF](PLANO.pdf) |
| **Projeto e execução funcional** | 16 roteiros concretos, quatro por requisito, com pré-condições, dados, ações, resultados esperados e observações da execução. | [Relatório de impressão do TestLink](testlink/relatorio-execucao-testlink.pdf) · [Matriz de cobertura](#cobertura-por-requisito) |
| **Automação e CI** | Oito dos mesmos casos funcionais no Cypress e dois testes adicionais de API. | [Código Cypress](reproducao/cypress/e2e/) · [Workflow](.github/workflows/ci.yml) · [Execução da revisão no GitHub Actions](https://github.com/zSparkly/atividade-02-webcom-qa/actions/runs/48396228888) |
| **Defeitos, melhorias e parecer** | Passos de reprodução, impacto e prioridade de cada achado. Decisão de liberação com ressalvas. | [Parecer e achados](PARECER.md) |
| **Bônus de performance** | Leitura do catálogo no Apache JMeter 5.3 com 1.000 requisições HTTP, todas aprovadas. | [Plano JMX](jmeter/webcom.jmx) · [Resultado e evidências](jmeter/RESULTADO.md) |

O relatório do TestLink reúne os casos e as execuções. As notas registram as observações feitas no navegador. O campo Execution Mode indica que o registro do resultado foi feito pela API do TestLink. O campo Execution type identifica o roteiro como manual.

## Cobertura por requisito

Os 16 casos abaixo estão definidos no relatório do TestLink. O Cypress automatiza dois desses mesmos casos por requisito com os mesmos identificadores. No PRO-02, o Cypress segue o endereço do link **View Product** para validar a ficha. A interferência observada no clique está descrita no parecer.

| Requisito | Casos no TestLink que também rodam no Cypress | Casos somente no TestLink |
|---|---|---|
| Registro de usuário | REG-01, REG-02 | REG-03, REG-04 |
| Pesquisa e visualização de produtos | PRO-01, PRO-02 | PRO-03, PRO-04 |
| Adição de itens ao carrinho | CAR-01, CAR-02 | CAR-03, CAR-04 |
| Finalização da compra | CHK-01, CHK-02 | CHK-03, CHK-04 |

O Cypress executa também **API-01** (listar produtos) e **API-02** (pesquisa sem termo), dois testes de backend adicionais.

## Executar o Cypress

Requer Node.js 22. A pasta reproducao contém a automação Cypress e os arquivos de apoio do TestLink. Na raiz do repositório, execute:

```sh
cd reproducao
npm ci
npm test
```

A suíte tem oito casos de interface e dois de API. O workflow roda quando a automação muda na branch main ou por acionamento manual e arquiva os XMLs JUnit. O alvo é [Automation Exercise](https://automationexercise.com/). O checkout usa dados fictícios no cenário público de prática.

## Executar o JMeter

Abra `jmeter/webcom.jmx` no Apache JMeter 5.3 com Java 8 ou rode na raiz. A pasta HTML deve ser nova ou vazia.

```sh
jmeter -n -t jmeter/webcom.jmx -l webcom.jtl -e -o relatorio-jmeter
```

O plano padrão faz 1.000 amostras HTTP de leitura de catálogo, com dois usuários, pausa de um segundo por usuário e recuo ao receber HTTP 429 ou 503. Para uma verificação curta, informe `-Jiteracoes=2`. O fluxo completo leva vários minutos.

## Materiais do professor

[Softwares](https://drive.google.com/drive/folders/1_-FDlf0DLpcsg8gblZcm_Y2Zjhn6p7zU) contém a distribuição do JMeter 5.3. O manifesto do arquivo ApacheJMeter.jar identifica essa versão. [Arquivo de CI](https://drive.google.com/drive/folders/1k4P3B0L2A7CTMz0-daQF0tfhG6gWh_AR) contém um exemplo de workflow GitHub Actions.

## Uso de IA

Usei OpenAI Codex para apoiar a elaboração e a revisão dos artefatos, a automação dos testes e a execução guiada dos roteiros no navegador. Os estados registrados no TestLink correspondem ao que foi observado nessa rodada.
