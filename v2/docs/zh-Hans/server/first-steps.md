# 入门

PalDefender 从第一次启动起就会保护你的服务器。完成以下步骤大约需要十分钟，之后服务器就由你掌控了。

## 1. 成为所有者 {#1-become-the-owner}

只要服务器还没有所有者，每次启动都会在控制台显示一次性密码：

```text
[AdminClient] This server has no owner yet. To become the owner, join it with the PalDefender Client, press Insert
[AdminClient] and enter this one-time password: XXXX-XXXX-XXXX-XXXX
```

它也保存在文件 `PalDefender/AdminClientOwnerPassword.txt` 中。

1. 在你的游戏中[安装 PalDefender Client](../client/installation.md)。
2. 加入你的服务器，然后按 `Insert`。
3. 输入密码。现在你就是所有者了，此后每次加入都会自动登录。

!!! warning "不要告诉别人"
    第一个输入此密码的人会成为所有者。密码使用后即失效，在此之前，每次启动都会生成新密码。

不想使用窗口？用游戏自带的 `/AdminPassword` 登录，然后在聊天中使用[命令](commands.md)。请先将你的 IP 地址加入 `adminIPs`，见下一步。

## 2. 查看设置 {#2-look-at-the-settings}

在窗口中打开 *服务器设置*，或用编辑器打开 `PalDefender/Config.json`。请先看这几项：

| 设置 | 原因 |
| --- | --- |
| `language` | PalDefender 与你的玩家交流时使用的语言 |
| `MOTD` | 玩家加入时看到的内容 |
| `shouldKickCheaters`, `shouldBanCheaters` | 如何处理作弊者 |
| `useWhitelist` | 是否只有名单上的玩家才能加入 |
| `adminIPs`, `useAdminWhitelist` | 可以从哪些 IP 地址使用游戏的管理员密码 |
| `PalWebhooks` | 将消息发送到你的 Discord 的哪些频道 |

在窗口中的更改会立即保存。修改文件后，请输入 `/reloadcfg`。

![窗口中的服务器设置](../../assets/client/server-settings.png)

## 3. 邀请你的管理团队 {#3-bring-in-your-staff}

在 *管理员* 页面，*邀请他人* 会为某个身份组生成一次性密码。版主和查看者有各自的身份组，你可以修改它们，也可以创建新的。参见[身份组](roles.md)。

## 4. 打造你的世界 {#4-shape-your-world}

- 用[区域](zones-and-rules.md)保护出生点或集市。
- 用[玩家规则](zones-and-rules.md#player-rules)禁止武器、建筑或科技。
- 用[活动](events.md)安排一个周末首领。
- 用 [Webhook](logs-and-discord.md#discord) 将服务器动态发送到 Discord。

## 5. 了解如何恢复 {#5-know-how-to-go-back}

- 管理员给予和删除的内容可以[撤销](../client/moderation.md#undo)。
- 被管理员摧毁的据点可以[恢复](bases.md)。
- PalDefender 不能代替世界备份。请保留游戏或服务商的备份。
