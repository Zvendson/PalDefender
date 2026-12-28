# 所有文件

PalDefender 保存的所有内容都在 `PalDefender` 文件夹中：Windows 上位于 `Pal/Binaries/Win64`，Linux 上位于 `Pal/Binaries/Linux`。

| 文件或文件夹 | 内容 |
| --- | --- |
| `Config.json` | [设置](settings.md) |
| `AdminClient.json` | [身份组](roles.md)、管理员、邀请和服务器的密钥。绝不要分享。 |
| `AdminClientOwnerPassword.txt` | 首位所有者的一次性密码，使用后即移除 |
| `Banlist.json` | [封禁](moderation.md#bans) |
| `WhiteList.json` | [白名单](moderation.md#whitelist) |
| `Moderation.json` | 已保存的原因、备注和警告 |
| `Reports.json`, `StaffChat.json`, `Gifts.json` | 举报、管理团队聊天，以及给离线玩家的礼物 |
| `Players.json` | 所有加入过的玩家，包括名字、IP 地址和游戏时长。关闭 `savePlayerIPs` 后不保存地址。 |
| `Zones.json`, `PlayerRules.json` | [区域和玩家规则](zones-and-rules.md) |
| `Events.json` | [活动](events.md) |
| `Kits.json` | [礼包](../client/creative.md#kits) |
| `Undo.json` | 管理员最近给予和删除的内容 |
| `History.db` | [历史记录](logs-and-discord.md#history) |
| `StoredBases/` | [已保存的据点](bases.md) |
| `DeletedBases/` | 每个被摧毁的据点中有什么，供查阅 |
| `Pals/Templates/` | [帕鲁模板](pal-templates.md) |
| `Pals/Summons/` | [召唤](summons.md) |
| `Pals/ImportRules/` | [导入规则](import-rules.md) |
| `Pals/Deleted/` | 管理员删除的每只帕鲁的副本 |
| `RESTAPI/` | [REST API](../api/index.md) 的设置和令牌 |
| `Logs/` | [日志文件](logs-and-discord.md#logs) |
| `Crashes/` | 每次[崩溃](logs-and-discord.md#crashes)的报告 |

## 手动编辑 {#editing}

- 修改 `Config.json`、`WhiteList.json` 或 `Banlist.json` 后，请输入 `/reloadcfg`。
- `Zones.json`、`PlayerRules.json`、`Events.json` 和 `Moderation.json` 会自动重新读取。
- 如果文件有错误，PalDefender 会在日志中说明，继续使用原有内容，并且不会覆盖你的文件。

## 备份 {#backups}

请不时复制整个文件夹，最好在服务器关闭时进行。它与服务器的世界相对应：已保存的据点、礼物和撤销功能在另一个世界中无法使用，[据点副本](bases.md#copy)除外。
