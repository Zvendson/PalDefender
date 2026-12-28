# 操作

这些地址用来执行操作。请使用 `POST`，并以 JSON 格式发送字段。方括号中的字段可以省略。

- `Player` 可以是 UserId、PlayerUId，也可以是在线玩家的名字。
- 大多数针对玩家的操作都可以用 `Players` 代替 `Player`：填写最多 100 名玩家的列表，或用 `"Online"` 表示所有在线玩家。响应的 `Results` 中，每名玩家对应一行。
- `By` 是一名在线玩家。需要位置的操作会以这名玩家所在的位置执行。
- `"WhenTheyJoin": true` 会把你给予的东西变成礼物，留给离线的玩家。

## 给予和拿走 {#give}

| 地址 | 字段 |
| --- | --- |
| `players/give-item` | `Player`, `Item`, `Amount` |
| `players/give-items` | `Player`, `Items`: `[{"Item": "Wood", "Count": 5}]` |
| `players/give-pal` | `Player`, `NewPal` |
| `players/give-egg` | `Player`、`Item`（蛋）、`NewPal` |
| `players/give-pal-templates` | `Player`、`PalTemplates`（文件名列表） |
| `players/give-kit` | `Player`, `Kit` |
| `players/give-exp`, `players/set-money` | `Player`, `Amount` |
| `players/set-relic` | `Player`, `Relic`, `Amount` |
| `players/change-status-points`, `players/change-technology-points`, `players/change-ancient-points` | `Player`、`Amount`（负数表示扣除） |
| `players/learn-technology`, `players/forget-technology` | `Player`, `Technology` |
| `players/delete-item` | `Player`、`Container`、`Slot`、`Item`、`Amount`，与个人资料中的一致 |
| `players/delete-items` | `Player`、`Slots`：由相同字段组成的列表，最多 200 项 |
| `players/delete-pal` | `Player`、`Pal`（它在个人资料中的 id） |
| `undo/apply` | `Undo`（编号） |
| `gifts/cancel` | `Gift`（编号） |

`NewPal` 只有 `Species` 是必填的。它还支持 `Level`、`Rank`、`Gender`、`Souls`、`Talents`、`Lucky` 和 `Nickname`。

## 处罚管理 {#moderation}

| 地址 | 字段 |
| --- | --- |
| `players/kick` | `Player`, `Reason` |
| `players/ban` | `Player`、`Reason`、`[Minutes]`（省略则为永久） |
| `players/unban` | `Player`, `Reason` |
| `bans/add`, `bans/remove` | `UserId`，添加时可加 `[Minutes]` |
| `bans/add-ip`, `bans/remove-ip` | `Address`，添加时可加 `[Minutes]` |
| `bans/lift` | `UserId` 或 `Address`、`[Reason]` |
| `bans/save-reason`, `bans/delete-reason` | `Reason` |
| `players/warn`, `players/add-note` | `Player`, `Text` |
| `players/delete-note` | `Player`、`Note`（编号） |
| `players/hurt` | `Player`, `Amount`, `[Percent]`, `[IgnoreShield]`, `[LeaveAlive]`, `[Cause]`, `[Attacker]` |
| `players/kill` | `Player`, `[KeepItems]`, `[Cause]`, `[Attacker]` |
| `reports/take`, `reports/reopen` | `Report`（编号） |
| `reports/close` | `Report`, `[Text]` |
| `whitelist/add`, `whitelist/remove` | `Entry`：UserId、IP 地址或匹配模式 |
| `whitelist/switch` | `On` |

`Cause` 可以是 `Attack`、`Fall`、`Poison`、`Burn`、`Drown` 或 `Temperature`。

## 消息 {#messages}

| 地址 | 字段 |
| --- | --- |
| `messages/broadcast` | `Text`：在聊天中向所有人发送一行文字 |
| `messages/alert` | `Text`：向所有人显示醒目的大字公告 |
| `messages/send` | `Player`、`Text`、`[AsNotice]` 或 `[AsAlert]` |
| `messages/send-as` | `UserIDs`, `Message`, `SendType` |
| `staff-chat/write` | `Text` |

`SendType` 可以是 `PlayerChat`、`PlayerGuildChat`、`PlayerGlobalChat`、`PlayerLogNormal`、`PlayerLogImportant`、`PlayerLogVeryImportant` 或 `PlayerAlert`。

![游戏中的警报消息](../../assets/server/alert.webp)

## 传送 {#teleport}

| 地址 | 字段 |
| --- | --- |
| `players/teleport-to`, `players/bring` | `Player`, `By` |
| `map/teleport-to-base` | `Base`, `By` |
| `map/teleport-to-point` | `Where`：`[x, y]` 或 `[x, y, height]`、`By` |
| `map/go-back` | `By` |
| `players/watch`, `players/stop-watching` | `Player`（仅观战时需要）、`By` |

## 生成 {#spawn}

| 地址 | 字段 |
| --- | --- |
| `creative/spawn-pal` | `NewPal`、`Amount`、`Spawn`；如果 `Spawn` 中没有 `Where`，还需要 `By` |
| `creative/spawn-npc` | `Npc`、`Level`、`Amount`、`Spawn`；如果 `Spawn` 中没有 `Where`，还需要 `By` |
| `creative/summon` | `Summon`（文件） |
| `creative/save-kit` | `Kit`: `{"Name", "Items", "Pals"}` |
| `creative/delete-kit` | `Kit` |
| `oilrigs/reset` | `Rig` (`Lv30`, `Lv55`, `Lv60`, `All`), `[Part]` (`Everything`, `Cannons`, `GasTanks`, `Enemies`, `Helicopter`), `[Object]` |
| `oilrigs/restore-launchers` | |

`Spawn` 支持 `Where`、`Scale`、`Uncapturable`、`NoDrops`、`StandsStill`、`BossBattle` 和 `BossName`。

## 公会和据点 {#guilds}

| 地址 | 字段 |
| --- | --- |
| `guilds/create` | `Player`（公会会长）、`Name` |
| `guilds/rename` | `Guild`, `Name` |
| `guilds/set-rank` | `Player`, `Guild`, `Rank` (`Master`, `SubMaster`, `Member`, `Guest`) |
| `guilds/join`, `guilds/leave` | `Player`, `Guild` |
| `guilds/add-item` | `Guild`, `Container`, `Item`, `Amount`, `By` |
| `guilds/delete-item` | `Guild`, `Container`, `Slot`, `Item`, `Amount` |
| `map/destroy-base` | `Base` |
| `map/destroy-building` | `Building` |
| `bases/store` | `Base`、`[Distance]`（周围的距离，单位为米，最大 500） |
| `bases/put-back` | `Stored`（它的 `Id`）、`[Force]` |
| `bases/place-copy` | `Stored`、`Guild`、`Where` 或 `By`、`[Turn]`（角度）、`[WithItems]`、`[Force]` |
| `bases/delete-stored` | `Stored` |
| `bases/destroy-inactive` | `Bases`（最多 200 个 id）、`Days` |
| `bases/stop-cleanup` | |

## 服务器 {#server}

| 地址 | 字段 |
| --- | --- |
| `zones/save`, `rules/save` | [区域或规则](../server/zones-and-rules.md)。不带编号则新建一个。 |
| `zones/delete`, `zones/switch` | `Zone`，开关时加上 `On` |
| `rules/delete`, `rules/switch` | `Rule`，开关时加上 `On` |
| `events/save` | `Name`、`Enabled`、`Schedule`、`MinPlayers`、`Steps`，修改已有活动时加上 `[Event]` |
| `events/delete`, `events/run` | `Event` |
| `events/switch` | `Event`, `On` |
| `settings/change` | `Changes`：由 `Key`、`Now` 和 `[Was]` 组成的列表 |
| `server/reload-config` | |
| `admins/invite` | `Role`, `UserId`, `Lifetime` |
| `admins/cancel-invite` | `InviteId` |
| `admins/revoke` | `Key` |
| `roles/assign` | `UserId`, `Role`, `[Name]` |
| `roles/remove-account`, `roles/reset-password` | `UserId` |
| `roles/create` | `Role`, `Grants`, `[Denies]`, `[AsksPassword]` |
| `roles/change` | `Role`, `Grants`, `[NewName]`, `[Denies]`, `[AsksPassword]` |
| `roles/delete` | `Role` |
