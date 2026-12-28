# Jogadores e moderação

Banimentos, avisos, denúncias, a whitelist, nomes e o chat. Tudo funciona na [janela](../client/moderation.md), com [comandos](commands.md) e pela [REST API](../api/index.md).

## Banimentos {#bans}

![Quem está banido, e até quando](../../assets/client/bans.png)

- Um banimento é para sempre ou termina depois do tempo que você escolher: `/tempban <player> 7d Griefing`
- O jogador lê o motivo e o fim do banimento quando tenta entrar.
- Um banimento de IP também deixa de fora todos os outros com o mesmo endereço, como uma família. Prefira banir a conta.
- Os banimentos ficam em `PalDefender/Banlist.json`. Um banimento que expirou continua lá como inativo.

## Avisos e notas {#warnings}

Um aviso é mostrado ao jogador na hora ou na próxima vez que ele entrar. Uma nota é só para os admins. Ambos ficam no perfil do jogador.

Um servidor pode agir sozinho depois de um certo número de avisos:

```json
"warningsUntilKick": 2,
"warningsUntilBan": 3,
"warningBanMinutes": 1440
```

Aqui, o segundo aviso expulsa, e o terceiro bane por um dia. `0` desliga isso. Um aviso que você retira deixa de contar.

## Denúncias {#reports}

Todo jogador pode escrever `/report <player> <reason>` no chat: uma vez por minuto, e com no máximo três denúncias abertas cada um. Os admins as veem em *Moderação* e recebem um aviso. `allowPlayerReports` desliga isso.

![Uma denúncia de um jogador](../../assets/client/moderation.png)

## Whitelist {#whitelist}

Com `useWhitelist` ligado, só podem entrar os jogadores da lista. Uma entrada é um UserId, um endereço IP ou um intervalo como `192.0.2.*`. `whitelistMessage` é o que os outros leem: coloque o seu Discord ali.

![A whitelist](../../assets/client/whitelist.png)

!!! tip "Não se tranque do lado de fora"
    Coloque a si mesmo na lista antes de ligá-la.

## Nomes {#names}

| Configuração | O que faz |
| --- | --- |
| `bannedNames` | Jogadores com um desses textos no nome não podem entrar. |
| `reservedNames` | Nomes que ninguém pode ter, como `Admin` ou `Moderator`. Nomes parecidos, como `Adm1n`, também contam. `*` representa qualquer coisa. Os admins com um cargo podem usá-los. |
| `uniquePlayerNames` | Dois jogadores nunca têm o mesmo nome. O segundo recebe um número. |

Ninguém é impedido de entrar por causa de um nome reservado: a pessoa passa a se chamar `Player` e um número. Os nomes `PalDefender` e `SYSTEM` estão sempre ocupados.

## Chat {#chat}

- **Mensagens privadas**: `/w <player> <message>` e `/r <message>`. Os admins podem lê-las no histórico. `allowWhispers` as desliga.
- **Quem recebe uma linha**: o Palworld envia cada linha a todos os jogos e só a esconde neles. Com `hideChatFromOthers`, o chat da guilda, o chat próximo e as mensagens privadas vão só para quem devem ir.
- **Palavras**: uma mensagem com uma das `bannedChatWords` não é enviada.
- **O nome do PalDefender**: `chatSenderName` é o nome com que ele escreve.
- **O chat na janela**: `shareChatHistory` permite que todo jogador que tem o cliente leia as mensagens antigas do chat global.

## Expulso sem motivo? {#false}

Lag e outros mods podem parecer trapaça. Se um jogador é pego várias vezes, embora jogue limpo:

1. Veja em *Jogadores suspeitos* ou no log qual verificação foi.
2. Procure essa verificação nas [configurações](settings.md#checks) e desligue-a, ou deixe o limite dela mais tolerante.
3. Avise-nos no [Discord](https://discord.gg/bdTxPbwSEW), com as linhas do log.
