# 日志、历史记录和 Discord

## 日志文件 {#logs}

PalDefender 会写入 `PalDefender/Logs`。以 `log` 开头的[设置](settings.md#logs)决定记录哪些内容。对召唤出的帕鲁的攻击会记录到 `Logs/SummonDamage`。

## 历史记录 {#history}

历史记录会保存玩家做过的事情：加入、聊天、命令、捕捉、制作、建造、死亡、交易，以及管理员的操作。你可以在窗口的 *历史记录* 页面查看。它保存在 SQLite 数据库 `PalDefender/History.db` 中。

![一名玩家的历史记录](../../assets/client/history.png)

| 设置 | 执行内容 |
| --- | --- |
| `keepHistory` | 保存历史记录。 |
| `keepHistoryDays` | 保存的天数。`0` 表示永久保存。 |
| `recordPositions` | 同时保存玩家去过的位置，用于轨迹和热力图。 |
| `keepPositionsDays` | 位置记录保存的天数。32 名玩家全天移动时，每天约占用 6 MB。 |

命令中的密码会在写入前删去。

## Discord {#discord}

PalDefender 可以向你的 Discord 频道发送消息。

1. 在 Discord 中打开频道设置，依次进入 *Integrations*（整合）和 *Webhooks*（Webhook），然后新建一个。
2. 复制它的地址。
3. 将地址填入 `Config.json` 中的 `PalWebhooks`，或窗口中的 *服务器设置 > Discord Webhook*。

```json
"PalWebhooks": {
    "webhookURL_Chat": "https://discord.com/api/webhooks/...",
    "webhookURL_AntiCheats": "https://discord.com/api/webhooks/..."
}
```

| Webhook | 所需条件 |
| --- | --- |
| `webhookURL_Deaths` | `announcePlayerDeaths` 或 `logPlayerDeaths` |
| `webhookURL_JoinLeave` | `announceConnections` |
| `webhookURL_Oilrig` | `announceOpenOilrigBoxes`, `announceHelicopterKills` |

[其他 Webhook](settings.md#webhooks)不需要额外设置。没有收到任何消息？日志会说明 Discord 拒绝消息的原因。

!!! warning "像保护密码一样保护这个地址"
    任何拿到地址的人都能在你的频道中发消息。窗口绝不会显示地址，只会显示是否已设置。

## 服务器崩溃时 {#crashes}

PalDefender 会在 `PalDefender/Crashes` 中创建一个文件夹，其中的 `Report.txt` 记录了崩溃内容、版本、已加载的模组和日志的最后几行。玩家的 id、IP 地址和密码不会写入。

如需帮助，请在 [Discord](https://discord.gg/bdTxPbwSEW) 或 [GitHub](https://github.com/Ultimeit/PalDefender/issues) 上发送 `Report.txt`。`Dump.dmp` 是服务器内存的一部分。只能发给你信任的人。
