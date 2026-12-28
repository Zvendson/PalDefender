# 玩家和处罚管理

封禁、警告、举报、白名单、名字和聊天。所有这些都可以在[窗口](../client/moderation.md)中、用[命令](commands.md)或通过 [REST API](../api/index.md) 管理。

## 封禁 {#bans}

![谁被封禁，以及封禁到什么时候](../../assets/client/bans.png)

- 封禁可以是永久的，也可以在你选定的时间后结束：`/tempban <player> 7d Griefing`
- 玩家尝试加入时，会看到封禁原因和结束时间。
- IP 封禁也会把使用同一地址的其他人挡在外面，例如一家人。请优先选择封禁账号。
- 封禁保存在 `PalDefender/Banlist.json` 中。已到期的封禁会保留在其中，并标记为已失效。

## 警告和备注 {#warnings}

警告会立即显示给玩家，如果玩家不在线，则在下次加入时显示。备注只有管理员能看到。两者都会保留在玩家的个人资料中。

服务器可以在警告达到一定次数后自动处理：

```json
"warningsUntilKick": 2,
"warningsUntilBan": 3,
"warningBanMinutes": 1440
```

这里第二次警告会踢出玩家，第三次会封禁一天。`0` 表示关闭。撤回的警告不再计入。

## 举报 {#reports}

每名玩家都可以在聊天中输入 `/report <player> <reason>`：每分钟一次，每人最多三个未处理的举报。管理员可以在 *处罚管理* 中查看，并会收到通知。可以用 `allowPlayerReports` 关闭此功能。

![玩家的举报](../../assets/client/moderation.png)

## 白名单 {#whitelist}

开启 `useWhitelist` 后，只有名单上的玩家才能加入。条目可以是 UserId、IP 地址，或 `192.0.2.*` 这样的地址范围。`whitelistMessage` 是其他人看到的内容：可以在那里写上你的 Discord。

![白名单](../../assets/client/whitelist.png)

!!! tip "不要把自己锁在外面"
    开启之前，先把自己加入名单。

## 名称 {#names}

| 设置 | 执行内容 |
| --- | --- |
| `bannedNames` | 名字中含有这类文字的玩家无法加入。 |
| `reservedNames` | 任何人都不能使用的名字，例如 `Admin` 或 `Moderator`。`Adm1n` 这类相似写法也包括在内。`*` 代表任意内容。有身份组的管理员可以使用这些名字。 |
| `uniquePlayerNames` | 任何两名玩家都不能同名。第二名玩家的名字会加上编号。 |

不会有人因为保留名字而无法加入：他们会被命名为 `Player` 加编号。`PalDefender` 和 `SYSTEM` 这两个名字始终保留。

## 聊天 {#chat}

- **私聊**：`/w <player> <message>` 和 `/r <message>`。管理员可以在历史记录中查看。可以用 `allowWhispers` 关闭此功能。
- **谁会收到消息**：Palworld 会把每条消息发送给所有玩家的游戏，只是在那里将其隐藏。开启 `hideChatFromOthers` 后，公会聊天、附近聊天和私聊只会发送给应该收到的人。
- **禁用词**：包含 `bannedChatWords` 中任意词语的消息不会发送。
- **PalDefender 的名字**：`chatSenderName` 是它发消息时使用的名字。
- **窗口中的聊天**：`shareChatHistory` 允许所有安装了客户端的玩家查看过去的全局聊天。

## 被误踢？ {#false}

延迟和其他模组可能看起来像作弊。如果玩家没有作弊，却一再被检测到：

1. 在 *可疑玩家* 或日志中查看是哪项检查。
2. 在[设置](settings.md#checks)中找到它的开关，将其关闭，或放宽限制。
3. 在 [Discord](https://discord.gg/bdTxPbwSEW) 上告诉我们，并附上相关日志。
