# Servidor ponte entre MQTT e HTTP

Para facilitar a comunicação com o Raspberry e possibilitar usuários mais de um equipamento, foi criado um servidor HTTP que implementa as mesmas funcionalidades dos comandos dentro do Raspberry, porém com uma interface HTTP por cima.

Além de enviar comandos, ele também recebe avisos, erros e medições periódicas vindos dos equipamentos. As medições são armazenadas em um banco de dados **SQLite** local, enquanto os avisos e erros recebidos são apenas mostrados no terminal. Futuramente os avisos podem ser integrados com um banco de dados **Firebase** para realizar notificações para aplicativos android.

## Cliente mqtt

Para receber mensagens dos equipamentos, esse servidor possui um cliente mqtt integrado que se inscreve em tópicos de resposta e notificações, ele é iniciado junto com a aplicação.

Também foi utilizado um sistema de envio e resposta assíncrono baseado em uuid, por isso o sistema pode escalar para milhares de consultas ou comandos enviados para os equipamentos sem se preocupar com performance ou integridade das respostas.

## Bibliotecas externas utilizadas

**aiomqtt**

Conexão com o broker mqtt e envio/recebimento de mensagens

**sqlalchemy**

Mapeamento de entidades para o banco de dados, conexão e criação do banco local

**fastapi**

Criação da API ponte entre os dispositivos e os equipamentos

**uvicorn**

Para executar o servidor web

**pwdlib [argon2]**

Criação de hash de senhas seguras

**python jose**

Implementação de JWT na API

**python dot-env**

Para utilizar variáveis de ambiente

**pydantic**

Utilizado para verificações de dados internos e externos

## Como executar

Baixe todas as dependências com o comando

```bash
pip install -r requirements.txt
```

Crie um arquivo chamado `.env` utilizando o `.env.example` como base. Com o arquivo criado, preencha os campos com as informações do seu broker mqtt (o mesmo que os equipamentos utilizam) e por fim, coloque a secret key e o algoritmo que será utilizado para a geração dos JWTs

Agora apenas rode o servidor com o comando

```bash
python main.py
```

Após rodar o servidor, um arquivo chamado `database.db` será criado na pasta `core` no qual já irá vir com dados iniciais, criados pelo arquivo `seed.py`. Isso irá acontecer apenas na primeira vez que o servidor for executado