# Monitoramento Hidropônico Automático

Este é um projeto no qual realiza medições e regagens de forma automática em plantações hidropônicas, utilizando um Raspberry como controlador e um Arduino como ponte de comunicação com os sensores.

Além do controle da plantação, o sistema também é focado em monitoramento a distância, onde o usuário poderá ver pelo próprio celular ou computador o estado atual do sistema.

## Divisão entre os módulos

Por existir diferentes equipamentos, o projeto foi divido em três arquivos principais: **arduino**, **raspberry** e **server**.

O módulo do `arduino` contém o código referente á comunicação com os sensores e com o raspberry, onde espera receber comandos para depois responde-los.

O módulo do `rasberry` apresenta toda a lógica de controle dos sensores e comunicação externa, no qual utiliza o protocolo MQTT para abrir uma conexão externa, possibilitando assim enviar notificações e receber comandos.

Já o módulo `server` foi criado para servir uma API HTTP, com o objetivo de ser uma ponte entre os usuários e o raspberry, adicionando assim mais segurança e funcionalidades. Ele também recebe as notificações dos equipamentos, aquelas que forem do tipo medição é guardado em um banco de dados sqlite local, enquanto notificações de avisos e erros são apenas mostradas no terminal.


## Arquitetura resumida do sistema

O **Arduino** é utilizado como um sistema servo, no qual controla e conversa com os sensores a partir dos comandos recebidos via Serial, no qual foi programado em C++ 

Já o **Raspberry** é o controlador central, responsável por: Conversar com o Arduino via Serial, agendar comandos com base em intervalos fixos, enviar eventos (notificações, erros e medições) para o servidor e receber comandos do servidor. Foi feito com Python junto com bibliotecas de validação e comunicação, como o pydantic e o aiomqtt.

Para que o Raspberry pudesse se conectar á internet, foi utilizado um **Broker MQTT**, no qual permite enviar e receber mensagens, assim todos os eventos internos do sistema são enviados para o Broker, enquanto as mensagens recebidas são tratadas como comandos que podem apenas consultar o estado atual de um sensor ou mudar os intervalos do sistema de agendamento.

Para facilitar a comunicação com o Raspberry, também foi feito uma **API HTTP** (nomeado de **server**), no qual possui um cliente MQTT embutido, essa API recebe todos os eventos do sistema, ao mesmo tempo que faz o roteamento dos comandos para os equipamentos corretos. Assim, as medições recebidas são guardadas em um banco de dados, notificações podem ser encaminhadas para um sistema de notificações push do firebase, os erros podem ir para os logs, e enquanto isso o usuário pode utilizar a API para monitorar e controlar o seu sistema de monitoramento de forma segura e rápida.  A API web foi feita totalmente com Python, utilizando o SQL Alchemy junto com PostgreSQL como banco de dados e o FastAPI para criar a API HTTP.

**Imagem ilustrativa:**

<img width="2001" height="1386" alt="Fluxo do sistema hidroponico drawio (2)" src="https://github.com/user-attachments/assets/4cb5b83a-e627-45e8-9059-cf28b3e018f8" />


---

Mais informações de como executar e de tecnologias utilizadas estão dentro dos próprios módulos
