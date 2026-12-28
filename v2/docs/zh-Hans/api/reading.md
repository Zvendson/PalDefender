# 读取

这些地址只用于读取。请使用 `GET`，并把字段写在地址中：`players/profile?Player=steam_76561190000000000&Part=Items`

`Player` 可以是 UserId、PlayerUId，也可以是在线玩家的名字。

## 玩家 {#players}

| 地址 | 字段 | 返回内容 |
| --- | --- | --- |
| `players/list` | | 所有曾经出现过的玩家 |
| `players/find` | `Text`, `Key`, `Limit` | 历史记录中的玩家 |
| `players/profile` | `Player`, `Part`, `Offset`, `Limit` | 个人资料，离线玩家也可以查询。`Part` 可以是 `Overview`、`Items`、`Pals`、`Bases` 或 `Statistics`。 |
| `players/inventory` | `Player` | 在线玩家的道具 |
| `players/pals` | `Player` | 玩家的帕鲁 |
| `players/technologies` | `Player` | 玩家的科技 |
| `players/progression` | `Player` | 等级、点数和雕像 |
| `players/notes` | `Player` | 备注和警告 |
| `bans/overview`, `bans/list` | | 封禁和已保存的原因，或仅封禁 |
| `gifts/list` | | 等待领取的礼物 |
| `reports/list` | | 举报 |

## 世界 {#world}

| 地址 | 字段 | 返回内容 |
| --- | --- | --- |
| `map/overview` | `Offline` | 玩家和据点及其位置 |
| `map/buildings` | `Base`，或 `Near`（`x,y`）和 `Radius` | 建筑 |
| `map/trail` | `Player`, `Since`, `Until`, `Limit` | 玩家去过哪里 |
| `map/heat` | `Player`, `Kinds`, `Since`, `Until`, `Limit` | 玩家待过的位置，或事件发生的位置 |
| `zones/list`, `rules/list` | | 区域和玩家规则 |
| `oilrigs/list` | | 油田要塞上被摧毁的设施 |
| `guilds/list` | | 公会及其成员和据点 |
| `guilds/details` | `Guild` | 某个公会的全部信息 |
| `guilds/storage` | `Guild`, `Container` | 公会的容器，或某个容器中的内容。`GuildChest` 是公会箱子。 |
| `items/owners` | `Item` | 谁有某个道具：在线玩家和容器 |
| `items/offline-owners` | `Item` | 同上，但查询离线玩家 |
| `bases/inactive` | `Days` | 达到指定时长无人使用的据点 |
| `bases/cleanup` | | 移除不活跃据点的进度 |
| `bases/stored` | | 已保存的据点 |

## 历史记录和聊天 {#history}

| 地址 | 字段 | 返回内容 |
| --- | --- | --- |
| `history/events` | `Player`, `Text`, `Kinds`, `Since`, `Until`, `Before`, `Limit` | 发生过的事情，最新的在前 |
| `history/suspects` | | 谁被发现作弊 |
| `messages/chat` | `Before`, `Limit` | 全局聊天 |
| `staff-chat/read` | | 管理团队聊天 |
| `undo/list` | | 可以撤销的内容 |

`Kinds` 可填写以下一项或多项，用逗号分隔：`Joined`、`Left`、`Chat`、`Command`、`Capture`、`Craft`、`Build`、`Dismantle`、`TechUnlock`、`Death`、`MarketListed`、`MarketBought`、`MarketCancelled`、`LevelUp`、`Summon`、`OilrigBox`、`HelicopterKill`、`AdminAction`。

时间以 1970 年起的秒数表示。

## 服务器 {#server}

| 地址 | 字段 | 返回内容 |
| --- | --- | --- |
| `server/status` | | 玩家、帧率、游戏内的天数和时间、运行时长、版本 |
| `server/version` | | PalDefender 的版本 |
| `server/catalog` | | 所有道具、帕鲁、NPC 和雕像的 id 与名称 |
| `creative/list` | | 礼包和召唤 |
| `events/list` | | 活动，以及各活动下次执行的时间 |
| `admins/list` | | 管理员、身份组和未使用的邀请 |
| `settings/list` | | 设置。Webhook 只会显示是否已设置。 |
| `whitelist/list` | | 白名单 |
