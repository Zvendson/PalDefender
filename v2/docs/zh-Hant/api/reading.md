# 讀取

這些位址只會讀取資料。請用 `GET`，並把欄位放在位址裡：`players/profile?Player=steam_76561190000000000&Part=Items`

`Player` 可以是 UserId、PlayerUId，或線上玩家的名稱。

## 玩家 {#players}

| 位址 | 欄位 | 回應內容 |
| --- | --- | --- |
| `players/list` | | 所有曾經出現過的玩家 |
| `players/find` | `Text`, `Key`, `Limit` | 歷史紀錄中的玩家 |
| `players/profile` | `Player`, `Part`, `Offset`, `Limit` | 個人檔案，離線玩家也可以。`Part` 可以是 `Overview`、`Items`、`Pals`、`Bases` 或 `Statistics`。 |
| `players/inventory` | `Player` | 線上玩家的道具 |
| `players/pals` | `Player` | 玩家的帕魯 |
| `players/technologies` | `Player` | 玩家的科技 |
| `players/progression` | `Player` | 等級、點數和翠葉鼠雕像 |
| `players/notes` | `Player` | 備註與警告 |
| `bans/overview`, `bans/list` | | 封鎖和已儲存的原因，或只有封鎖 |
| `gifts/list` | | 等待領取的禮物 |
| `reports/list` | | 檢舉 |

## 世界 {#world}

| 位址 | 欄位 | 回應內容 |
| --- | --- | --- |
| `map/overview` | `Offline` | 玩家和據點及其位置 |
| `map/buildings` | `Base`，或 `Near`（`x,y`）和 `Radius` | 建築 |
| `map/trail` | `Player`, `Since`, `Until`, `Limit` | 玩家去過哪裡 |
| `map/heat` | `Player`, `Kinds`, `Since`, `Until`, `Limit` | 玩家待過哪裡，或哪裡發生過事情 |
| `zones/list`, `rules/list` | | 區域和玩家規則 |
| `oilrigs/list` | | 油田要塞上有什麼被摧毀 |
| `guilds/list` | | 公會及其成員和據點 |
| `guilds/details` | `Guild` | 單一公會的所有資訊 |
| `guilds/storage` | `Guild`, `Container` | 公會的容器，或某個容器的內容。`GuildChest` 是公會箱子。 |
| `items/owners` | `Item` | 誰有某個道具：線上玩家和容器 |
| `items/offline-owners` | `Item` | 同上，但針對離線玩家 |
| `bases/inactive` | `Days` | 超過指定時間沒人使用的據點 |
| `bases/cleanup` | | 移除閒置據點的進度 |
| `bases/stored` | | 已儲存的據點 |

## 歷史紀錄與聊天 {#history}

| 位址 | 欄位 | 回應內容 |
| --- | --- | --- |
| `history/events` | `Player`, `Text`, `Kinds`, `Since`, `Until`, `Before`, `Limit` | 發生過的事，由新到舊 |
| `history/suspects` | | 誰被抓到作弊 |
| `messages/chat` | `Before`, `Limit` | 全域聊天 |
| `staff-chat/read` | | 團隊聊天 |
| `undo/list` | | 可以復原的項目 |

`Kinds` 是以下一或多項，以逗號分隔：`Joined`、`Left`、`Chat`、`Command`、`Capture`、`Craft`、`Build`、`Dismantle`、`TechUnlock`、`Death`、`MarketListed`、`MarketBought`、`MarketCancelled`、`LevelUp`、`Summon`、`OilrigBox`、`HelicopterKill`、`AdminAction`。

時間是從 1970 年起算的秒數。

## 伺服器 {#server}

| 位址 | 欄位 | 回應內容 |
| --- | --- | --- |
| `server/status` | | 玩家、影格率、遊戲日期與時間、運作時間、版本 |
| `server/version` | | PalDefender 的版本 |
| `server/catalog` | | 所有道具、帕魯、NPC 和翠葉鼠雕像的 id 與名稱 |
| `creative/list` | | 禮包和召喚 |
| `events/list` | | 活動，以及各活動下次執行的時間 |
| `admins/list` | | 管理員、身分組和尚未使用的邀請 |
| `settings/list` | | 設定。Webhook 只會顯示是否已設定。 |
| `whitelist/list` | | 白名單 |
