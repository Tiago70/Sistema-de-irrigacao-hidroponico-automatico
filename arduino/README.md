# Sistema servo para Arduino

Este é código o responsável por receber comandos via serial e enviar uma resposta, seja de sucesso ou falha.

Nunca irá enviar uma resposta por conta própria.

## Formato de solicitações

As solicitações são todas padronizadas em formato de texto, contendo um código de um sensor seguido de sua ação separado por um espaço em branco. 

Por exemplo: "B 1", onde "B" é o código da bomba de água e "1" é ação, que nesse caso será interpretado como ligar a bomba de água. 

Para casos onde não tem ações (como pegar o valor atual de um sensor) é enviado apenas o código do sensor.

Por exemplo: "B", perceba que como não tem nenhum comando na mensagem, será retornando apenas o estado atual da bomba.

## Formato de respostas

Após o Arduino receber uma solicitação, ele retornará uma resposta simples, também via serial. A resposta contém um código de sucesso (1 ou 0) seguido de uma mensagem.

Por exemplo: "1=12.5", o primeiro digito representa o código de sucesso e o que vem depois da igualdade é a mensagem, esse pode ser um exemplo de resposta ao solicitar o valor atual do sensor de temperatura. Caso ocorra um erro, ele retornará "0" seguido da mensagem de erro.

## Equipamentos utilizados

Foram utilizados 4 equipamentos diferentes para realizar o monitoramento, são ele:

- Bomba de água
- Sensor de temperatura
- Sensor de condutividade
- Modulo de relógio RTC

A bomba de água é a única que foi desenvolvida com a possibilidade de alterar o seu estado via serial, já os outros foram feitos para retornar apenas o seus valores atuais.

## Bibliotecas externas utilizadas

**DallasTemperature**

Utilizado para realizar a comunicação com o sensor de temperatura `ds18b20`

**One wire**

Utilizado para comunicação do tipo `1-Wire` para o sensor de temperatura

**Ds1302**

Utilizado para realizar a comunicação com o relógio RTC do modelo `ds1302`

## Como executar o sistema

Baixe todas as bibliotecas utilizadas por meio do Arduino IDE, feito isso clique no botão de compilar e enviar, para que assim o código seja compilado e enviado diretamente para o Arduino.

Após ser enviado o código, você mesmo poderá testar abrindo o painel serial do Arduino IDE e mandar mensagens escritas a mão e observar as respostas.