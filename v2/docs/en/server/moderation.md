# Players and moderation

Bans, warnings, reports, the whitelist, names and the chat. All of it works in the [window](../client/moderation.md), with [commands](commands.md) and over the [REST API](../api/index.md).

## Bans {#bans}

![Who is banned, and until when](../../assets/client/bans.png)

- A ban is for good, or ends after the time you choose: `/tempban <player> 7d Griefing`
- The player reads the reason and the end when they try to join.
- An IP ban also keeps out everyone else behind the same address, such as a family. Prefer a ban of the account.
- Bans are in `PalDefender/Banlist.json`. A ban that ran out stays there as inactive.

## Warnings and notes {#warnings}

A warning is shown to the player, at once or when they join next. A note is only for admins. Both stay in the profile of the player.

A server can act on its own after a number of warnings:

```json
"warningsUntilKick": 2,
"warningsUntilBan": 3,
"warningBanMinutes": 1440
```

Here the second warning kicks, and the third bans for a day. `0` turns it off. A warning you take back no longer counts.

## Reports {#reports}

Every player can write `/report <player> <reason>` in the chat: once a minute, and three open reports each. Admins see them under *Moderation* and get a notice. `allowPlayerReports` turns it off.

![A report of a player](../../assets/client/moderation.png)

## Whitelist {#whitelist}

With `useWhitelist` on, only players on the list may join. An entry is a UserId, an IP address or a range such as `192.0.2.*`. `whitelistMessage` is what the others read: put your Discord there.

![The whitelist](../../assets/client/whitelist.png)

!!! tip "Do not lock yourself out"
    Put yourself on the list before you switch it on.

## Names {#names}

| Setting | What it does |
| --- | --- |
| `bannedNames` | Players with such a text in their name cannot join. |
| `reservedNames` | Names nobody may have, such as `Admin` or `Moderator`. Look-alikes such as `Adm1n` count too. `*` stands for anything. Admins with a role may use them. |
| `uniquePlayerNames` | No two players have the same name. The second one gets a number. |

Nobody is kept from joining because of a reserved name: they are called `Player` and a number. The names `PalDefender` and `SYSTEM` are always taken.

## Chat {#chat}

- **Private messages**: `/w <player> <message>` and `/r <message>`. Admins can read them in the history. `allowWhispers` turns them off.
- **Who gets a line**: Palworld sends every line to every game and only hides it there. With `hideChatFromOthers`, guild chat, nearby chat and private messages go only to those they are for.
- **Words**: a message with one of the `bannedChatWords` is not sent.
- **The name of PalDefender**: `chatSenderName` is the name it writes under.
- **The chat in the window**: `shareChatHistory` lets every player who has the client read the global chat of the past.

## Kicked for nothing? {#false}

Lag and other mods can look like cheating. If a player is caught again and again although they play fair:

1. Look under *Suspicious players* or in the log which check it was.
2. Find its switch in the [settings](settings.md#checks), turn it off, or loosen its limit.
3. Tell us on [Discord](https://discord.gg/bdTxPbwSEW), with the lines of the log.
