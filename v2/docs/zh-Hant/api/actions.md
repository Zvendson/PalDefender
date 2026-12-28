# 動作

這些位址會執行動作。請用 `POST`，並以 JSON 傳送欄位。方括號裡的欄位可以省略。

- `Player` 可以是 UserId、PlayerUId，或線上玩家的名稱。
- 大多數針對玩家的動作都可以用 `Players` 代替 `Player`：最多 100 人的清單，或用 `"Online"` 代表所有線上玩家。回應的 `Results` 裡，每個人各有一行。
- `By` 是一名線上玩家。需要地點的動作，會以這名玩家的位置執行。
- 加上 `"WhenTheyJoin": true`，給離線玩家的東西就會變成禮物，等對方加入時再送出。

## 給予與拿走 {#give}

| 位址 | 欄位 |
| --- | --- |
| `players/give-item` | `Player`, `Item`, `Amount` |
| `players/give-items` | `Player`, `Items`: `[{"Item": "Wood", "Count": 5}]` |
| `players/give-pal` | `Player`, `NewPal` |
| `players/give-egg` | `Player`、`Item`（蛋）、`NewPal` |
| `players/give-pal-templates` | `Player`、`PalTemplates`（檔案名稱的清單） |
| `players/give-kit` | `Player`, `Kit` |
| `players/give-exp`, `players/set-money` | `Player`, `Amount` |
| `players/set-relic` | `Player`, `Relic`, `Amount` |
| `players/change-status-points`, `players/change-technology-points`, `players/change-ancient-points` | `Player`、`Amount`（負數代表扣除） |
| `players/learn-technology`, `players/forget-technology` | `Player`, `Technology` |
| `players/delete-item` | `Player`、`Container`、`Slot`、`Item`、`Amount`，與個人檔案中的相同 |
| `players/delete-items` | `Player`、`Slots`：由上述欄位組成的清單，最多 200 筆 |
| `players/delete-pal` | `Player`、`Pal`（個人檔案中的 id） |
| `undo/apply` | `Undo`（編號） |
| `gifts/cancel` | `Gift`（編號） |

`NewPal` 只需要 `Species`。另外也接受 `Level`、`Rank`、`Gender`、`Souls`、`Talents`、`Lucky` 和 `Nickname`。

## 管理 {#moderation}

| 位址 | 欄位 |
| --- | --- |
| `players/kick` | `Player`, `Reason` |
| `players/ban` | `Player`、`Reason`、`[Minutes]`（省略則為永久） |
| `players/unban` | `Player`, `Reason` |
| `bans/add`, `bans/remove` | `UserId`，新增時可加 `[Minutes]` |
| `bans/add-ip`, `bans/remove-ip` | `Address`，新增時可加 `[Minutes]` |
| `bans/lift` | `UserId` 或 `Address`、`[Reason]` |
| `bans/save-reason`, `bans/delete-reason` | `Reason` |
| `players/warn`, `players/add-note` | `Player`, `Text` |
| `players/delete-note` | `Player`、`Note`（編號） |
| `players/hurt` | `Player`, `Amount`, `[Percent]`, `[IgnoreShield]`, `[LeaveAlive]`, `[Cause]`, `[Attacker]` |
| `players/kill` | `Player`, `[KeepItems]`, `[Cause]`, `[Attacker]` |
| `reports/take`, `reports/reopen` | `Report`（編號） |
| `reports/close` | `Report`, `[Text]` |
| `whitelist/add`, `whitelist/remove` | `Entry`：UserId、IP 位址或樣式 |
| `whitelist/switch` | `On` |

`Cause` 可以是 `Attack`、`Fall`、`Poison`、`Burn`、`Drown` 或 `Temperature`。

## 訊息 {#messages}

| 位址 | 欄位 |
| --- | --- |
| `messages/broadcast` | `Text`：顯示在聊天中給所有人看的一行文字 |
| `messages/alert` | `Text`：給所有人看的大型公告 |
| `messages/send` | `Player`、`Text`、`[AsNotice]` 或 `[AsAlert]` |
| `messages/send-as` | `UserIDs`, `Message`, `SendType` |
| `staff-chat/write` | `Text` |

`SendType` 可以是 `PlayerChat`、`PlayerGuildChat`、`PlayerGlobalChat`、`PlayerLogNormal`、`PlayerLogImportant`、`PlayerLogVeryImportant` 或 `PlayerAlert`。

![遊戲中的警示](../../assets/server/alert.webp)

## 傳送 {#teleport}

| 位址 | 欄位 |
| --- | --- |
| `players/teleport-to`, `players/bring` | `Player`, `By` |
| `map/teleport-to-base` | `Base`, `By` |
| `map/teleport-to-point` | `Where`：`[x, y]` 或 `[x, y, height]`、`By` |
| `map/go-back` | `By` |
| `players/watch`, `players/stop-watching` | `Player`（僅觀戰時需要）、`By` |

## 生成 {#spawn}

| 位址 | 欄位 |
| --- | --- |
| `creative/spawn-pal` | `NewPal`、`Amount`、`Spawn`；`Spawn` 沒有 `Where` 時還需要 `By` |
| `creative/spawn-npc` | `Npc`、`Level`、`Amount`、`Spawn`；`Spawn` 沒有 `Where` 時還需要 `By` |
| `creative/summon` | `Summon`（檔案） |
| `creative/save-kit` | `Kit`: `{"Name", "Items", "Pals"}` |
| `creative/delete-kit` | `Kit` |
| `oilrigs/reset` | `Rig` (`Lv30`, `Lv55`, `Lv60`, `All`), `[Part]` (`Everything`, `Cannons`, `GasTanks`, `Enemies`, `Helicopter`), `[Object]` |
| `oilrigs/restore-launchers` | |

`Spawn` 接受 `Where`、`Scale`、`Uncapturable`、`NoDrops`、`StandsStill`、`BossBattle` 和 `BossName`。

## 公會與據點 {#guilds}

| 位址 | 欄位 |
| --- | --- |
| `guilds/create` | `Player`（會長）、`Name` |
| `guilds/rename` | `Guild`, `Name` |
| `guilds/set-rank` | `Player`, `Guild`, `Rank` (`Master`, `SubMaster`, `Member`, `Guest`) |
| `guilds/join`, `guilds/leave` | `Player`, `Guild` |
| `guilds/add-item` | `Guild`, `Container`, `Item`, `Amount`, `By` |
| `guilds/delete-item` | `Guild`, `Container`, `Slot`, `Item`, `Amount` |
| `map/destroy-base` | `Base` |
| `map/destroy-building` | `Building` |
| `bases/store` | `Base`、`[Distance]`（周圍的公尺數，最多 500） |
| `bases/put-back` | `Stored`（它的 `Id`）、`[Force]` |
| `bases/place-copy` | `Stored`、`Guild`、`Where` 或 `By`、`[Turn]`（角度）、`[WithItems]`、`[Force]` |
| `bases/delete-stored` | `Stored` |
| `bases/destroy-inactive` | `Bases`（最多 200 個 id）、`Days` |
| `bases/stop-cleanup` | |

## 伺服器 {#server}

| 位址 | 欄位 |
| --- | --- |
| `zones/save`, `rules/save` | [區域或規則](../server/zones-and-rules.md)。沒有編號就會建立新的。 |
| `zones/delete`, `zones/switch` | `Zone`，開關時用 `On` |
| `rules/delete`, `rules/switch` | `Rule`，開關時用 `On` |
| `events/save` | `Name`、`Enabled`、`Schedule`、`MinPlayers`、`Steps`，要修改現有活動時加上 `[Event]` |
| `events/delete`, `events/run` | `Event` |
| `events/switch` | `Event`, `On` |
| `settings/change` | `Changes`：由 `Key`、`Now` 和 `[Was]` 組成的清單 |
| `server/reload-config` | |
| `admins/invite` | `Role`, `UserId`, `Lifetime` |
| `admins/cancel-invite` | `InviteId` |
| `admins/revoke` | `Key` |
| `roles/assign` | `UserId`, `Role`, `[Name]` |
| `roles/remove-account`, `roles/reset-password` | `UserId` |
| `roles/create` | `Role`, `Grants`, `[Denies]`, `[AsksPassword]` |
| `roles/change` | `Role`, `Grants`, `[NewName]`, `[Denies]`, `[AsksPassword]` |
| `roles/delete` | `Role` |
