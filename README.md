# Monitoramento Hidropônico Automático

Este é um projeto no qual realiza medições e regagens de forma automática em plantações hidropônicas, utilizando um Raspberry como controlador e um Arduino como ponte de comunicação com os sensores.

Além do controle da plantação, o sistema também é focado em monitoramento a distância, onde o usuário poderá ver pelo próprio celular ou computador o estado atual do sistema.

## Divisão entre os módulos

Por existir diferentes equipamentos, o projeto foi divido em três arquivos principais: **arduino**, **raspberry** e **server**.

O módulo do `arduino` contém o código referente á comunicação com os sensores e com o raspberry, onde espera receber comandos para depois responde-los.

O módulo do `rasberry` apresenta toda a lógica de controle dos sensores e comunicação externa, no qual utiliza o protocolo MQTT para abrir uma conexão externa, possibilitando assim enviar notificações e receber comandos.

Já o módulo `server` foi criado para servir uma API HTTP, com o objetivo de ser uma ponte entre os usuários e o raspberry, adicionando assim mais segurança e funcionalidades. Ele também recebe as notificações dos equipamentos, aquelas que forem do tipo medição é guardado em um banco de dados sqlite local, enquanto notificações de avisos e erros são apenas mostradas no terminal.


## Arquitetura resumida do sistema

<img width="2001" height="1386" alt="fluxo final" src="https://github.com/user-attachments/assets/61b6321d-aabd-4a51-855c-55e453bb0983" />

---

Mais informações de como executar e de tecnologias utilizadas estão dentro dos próprios módulos
