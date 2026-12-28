# Logs, history and Discord

## Log files {#logs}

PalDefender writes to `PalDefender/Logs`. The [settings](settings.md#logs) that start with `log` say what. Hits on summoned Pals go to `Logs/SummonDamage`.

## The history {#history}

The history keeps what players did: joins, chat, commands, captures, crafting, building, deaths, trades and what admins did. Read it on the *History* page of the window. It is in `PalDefender/History.db`, an SQLite database.

![The history of one player](../../assets/client/history.png)

| Setting | What it does |
| --- | --- |
| `keepHistory` | Keeps the history. |
| `keepHistoryDays` | How many days. `0` is for good. |
| `recordPositions` | Also keeps where players were, for trails and the heatmap. |
| `keepPositionsDays` | How many days of that. 32 players on the move all day take about 6 MB a day. |

Passwords are cut out of commands before they are written.

## Discord {#discord}

PalDefender can write to channels of your Discord.

1. In Discord, open the settings of the channel, then *Integrations* and *Webhooks*, and make a new one.
2. Copy its address.
3. Put it into `PalWebhooks` in `Config.json`, or into *Server settings > Discord webhooks* in the window.

```json
"PalWebhooks": {
    "webhookURL_Chat": "https://discord.com/api/webhooks/...",
    "webhookURL_AntiCheats": "https://discord.com/api/webhooks/..."
}
```

| Webhook | What it needs |
| --- | --- |
| `webhookURL_Deaths` | `announcePlayerDeaths` or `logPlayerDeaths` |
| `webhookURL_JoinLeave` | `announceConnections` |
| `webhookURL_Oilrig` | `announceOpenOilrigBoxes`, `announceHelicopterKills` |

The [others](settings.md#webhooks) need nothing more. Nothing arrives? The log says why Discord refused a message.

!!! warning "Treat the address like a password"
    Whoever has it can write to your channel. The window never shows it, only whether it is set.

## When the server crashes {#crashes}

PalDefender writes a folder to `PalDefender/Crashes` with a `Report.txt`: what crashed, the versions, the loaded mods and the last lines of the log. Ids of players, IP addresses and passwords are left out.

For help, send `Report.txt` on [Discord](https://discord.gg/bdTxPbwSEW) or [GitHub](https://github.com/Ultimeit/PalDefender/issues). `Dump.dmp` is a piece of the server's memory. Send it only to people you trust.
