# WebCom · Teste de Software para Sistemas Web

Daniel de Oliveira Barreto Moura · UNIPÊ · Projeto prático, Parte II

- [Plano de testes](PLANO.pdf)
- [PDF de impressão do TestLink com os 16 casos](testlink/relatorio-execucao-testlink.pdf)
- [Parecer e achados](PARECER.md)
- [Execuções no GitHub Actions](https://github.com/zSparkly/atividade-02-webcom-qa/actions)
- [Plano de performance JMeter](jmeter/webcom.jmx) e [resultado do bônus](jmeter/RESULTADO.md)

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

O plano padrão faz 1.000 amostras HTTP de leitura de catálogo, com dois usuários, pausa de um segundo por usuário e parada em caso de erro. Para uma verificação curta, informe `-Jiteracoes=2`. O fluxo completo leva vários minutos.

## Materiais do professor

[Softwares](https://drive.google.com/drive/folders/1_-FDlf0DLpcsg8gblZcm_Y2Zjhn6p7zU) contém a distribuição do JMeter 5.3. O manifesto do arquivo ApacheJMeter.jar identifica essa versão. [Arquivo de CI](https://drive.google.com/drive/folders/1k4P3B0L2A7CTMz0-daQF0tfhG6gWh_AR) contém um exemplo de workflow GitHub Actions.

## Uso de IA

Usei OpenAI Codex para apoiar a elaboração e a revisão dos artefatos, a automação dos testes e a execução guiada dos roteiros no navegador. Os estados registrados no TestLink correspondem ao que foi observado nessa rodada.
