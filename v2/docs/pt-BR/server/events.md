# Eventos

Um evento faz algo sozinho no horário que você escolher, mesmo sem nenhum admin online: um chefe toda noite, uma mensagem a cada hora, presentes em um feriado.

![Os eventos de um servidor](../../assets/client/events.png)

## Como criar um {#make}

Abra *Eventos* na janela e clique em *Novo evento*. Você define três coisas:

1. **Um nome.**
2. **Quando é executado**: uma vez, repetidamente, ou em um horário em certos dias da semana. Todo horário vale até os segundos. O que se repete pode ter uma primeira execução e um fim.
3. **O que ele faz**: até 10 etapas, como escrever no chat, mostrar um aviso, executar uma [invocação](summons.md), invocar um Pal, ou dar itens, Pals ou um kit a todos que estão online.

![Um chefe para os fins de semana de janeiro](../../assets/client/event-form.png)

*Executar agora* testa um evento na hora.

!!! tip "Relógio de quem?"
    Você digita os horários do seu próprio PC. Se o servidor está em outro fuso horário, a janela converte os horários e mostra que horas serão no relógio do servidor.

## Bom saber {#rules}

- Um evento pode exigir que haja jogadores suficientes online. Se houver poucos, essa execução é pulada.
- Um evento que invoca algo é executado no máximo a cada 10 minutos e precisa de pelo menos um jogador online, para que os Pals não se acumulem.
- Se o servidor estava desligado, uma execução é recuperada quando o atraso é menor que 10 minutos.
- Você só pode criar eventos que façam o que o seu próprio cargo permite. É preciso ter `Events.Manage` para criá-los e `Events.View` para vê-los.
- Um servidor pode ter no máximo 50 eventos.

## Ideias {#ideas}

| Evento | Quando | Etapas |
| --- | --- | --- |
| Chefe da noite | Todos os dias às 20:00 | Um aviso, depois uma invocação |
| Aviso de reinício | Todos os dias, 10 minutos antes de o servidor reiniciar | Um aviso |
| Regras | A cada 2 horas | Uma linha no chat |
| Presente de fim de ano | Uma vez, em 24 de dezembro | Um kit para todos que estão online |
| Fim de semana em dobro | A cada 30 minutos, de sexta a domingo | Experiência para todos que estão online |

??? note "O arquivo Events.json"
    O PalDefender o lê de novo em poucos segundos. `Schedule` tem um `Rhythm`:

    | `Rhythm` | Outros campos |
    | --- | --- |
    | `Once` | `At`: segundos desde 1970 |
    | `Every` | `Minutes` e `Seconds` entre duas execuções, juntos pelo menos 10 segundos |
    | `Daily` | `MinuteOfDay` e `Seconds` no relógio do servidor (`1200` é 20:00), e `Days`: 1 para domingo, 2 para segunda, 4 para terça e assim por diante, somados. 127 é todos os dias. |

    `Every` e `Daily` podem ter `From` e `Until`, ambos em segundos desde 1970. Para `Every`, `From` é a primeira execução.
