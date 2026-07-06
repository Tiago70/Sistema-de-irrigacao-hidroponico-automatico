# Sistema de monitoramento para o Raspberry

Este é o código responsável por controlar o Arduino e manter uma comunicação externa via protocolo MQTT.

Para isso, seu núcleo foi divido em duas partes principais: o **agendador**, responsável por executar tarefas cronometradas
e o **controlador mqtt**, responsável por receber comandos.

## O Agendador

Por conta da bomba de água, era preciso um sistema de cronometragem que suportasse intervalos sequenciais, para assim deixar a bomba desligada por um tempo e ligada por outro.

Para isso foi criado o agendador, que pode receber uma lista de intervalos em cada comando, possibilitando assim uma liberdade maior para as medições e regagens do sistema

Por exemplo: se eu quiser que a bomba de água fique ligada por 10 minutos depois desligue por 30 e ligue de novo por 20 minutos, é totalmente possível.

## Controlador mqtt

Para que fosse possível receber comandos via internet, foi colocado um Cliente que tenta se conectar em um broker MQTT. Após conectado, o raspberry passa a enviar e receber comandos, além de enviar notificações e erros internos que ocorrerem no sistema

As mensagens foram todas baseadas em dados estruturados utilizando JSON em conjunto com os tópicos mqtt, que foram tratados como se fossem URLs, possibilitando assim um roteamento de comandos.

## Bibliotecas externas utilizadas

**pyserial**

Utilizado para comunicação via Serial com o Arduino

**aiomqtt**

Utilizado para se conectar ao broker mqtt e enviar/receber mensagens

**pydantic**

Utilizado para validação da estrutura dos dados externas e internas

## Como executar

Com o projeto aberto, baixe todas as dependências rodando o comando:

```bash
pip install -r requirements.txt
```

Após baixar todas as dependências, crie um arquivo dentro da pasta `config` chamado `system.json` e utilize o arquivo `system_example.json` como corpo para ser utilizado nas configurações do sistema.

No arquivo do `system.json` criado, preencha as informações de conexão e autenticação do seu broker e coloque o nome da porta em que o Arduino está conectado.

Com estas configurações feitas, apenas execute o arquivo principal com o comando:

```bash
python main.py 
```