# 指令

在遊戲的聊天中輸入指令，或透過 [RCON](rcon.md) 傳送，不加斜線。

- `<this>` 為必填，`[this]` 可以省略。
- **玩家**指的是 UserId，例如 `steam_76561190000000000` 或 `gdk_2535400000000000`，或是 PlayerUId。`/iwantplayerlist` 會在遊戲的玩家清單中顯示它們，視窗中的個人檔案也看得到。
- **RCON** 表示指令是否也能在 RCON 使用。RCON 在遊戲中沒有角色，所以一定要指定地點或玩家。
- **權限**是[身分組](roles.md)使用該指令所需的權限。

!!! tip "在哪裡可以找到 id？"
    [paldeck.cc](https://paldeck.cc/) 列出了[道具](https://paldeck.cc/items)、[帕魯](https://paldeck.cc/pals)、[科技](https://paldeck.cc/technology)、[建築](https://paldeck.cc/buildings)、[被動技能](https://paldeck.cc/passives)和[技能](https://paldeck.cc/skills)的 id。在視窗中，所有東西都可以直接用名稱選取。

![PalDefender 在聊天中的回應](../../assets/server/chat.png)

## 所有玩家可用 {#players}

| 指令 | 執行內容 |
| --- | --- |
| `/w <player> <message>`, `/whisper` | 只傳訊息給一名玩家。這裡也可以用名稱。 |
| `/r <message>`, `/reply` | 回覆最後傳訊息給你的人。 |
| `/report <player> <reason>` | 向管理員檢舉玩家。 |
| `/setlogin <password>` | 給有身分組的玩家：設定密碼。 |
| `/login <password>` | 給有身分組的玩家：登入。 |
| `/adminlogin <password>` | 用伺服器的管理員密碼登入，與 `/AdminPassword` 相同。 |

## 管理 {#moderation}

| 指令 | 執行內容 | RCON | 權限 |
| --- | --- | :-: | --- |
| `/kick <player> [reason]` | 踢出玩家。 | ✓ | `Players.Kick` |
| `/ban <player> [reason]` | 永久封鎖玩家。 | ✓ | `Players.Ban` |
| `/tempban <player> <length> [reason]` | 封鎖一段時間，例如 `30m`、`12h`、`7d` 或 `2w`。 | ✓ | `Players.Ban` |
| `/ipban <player> [reason]` | 封鎖線上玩家的 IP 位址。 | ✓ | `Players.Ban` |
| `/banip <address>` | 封鎖 IP 位址。 | ✓ | `Players.Ban` |
| `/unban <player> [reason]` | 解除封鎖。 | ✓ | `Players.Unban` |
| `/unbanip <address>` | 解除對 IP 位址的封鎖。 | ✓ | `Players.Unban` |
| `/getip <player>` | 顯示玩家的 IP 位址。 | ✓ | `Players.ViewIdentity` |
| `/whitelist_add <player>` | 把玩家加入白名單。 | ✓ | `Whitelist.Add` |
| `/whitelist_remove <player>` | 把玩家從白名單移除。 | ✓ | `Whitelist.Remove` |
| `/whitelist_get` | 顯示白名單。 | ✓ | `Whitelist.View` |
| `/spectate` | 開啟遊戲的觀戰模式。 | | `Commands.UseOthers` |
| `/imcheater` | 在你自己身上試試作弊者會受到什麼處置。 | | `Commands.UseOthers` |

## 玩家 {#characters}

| 指令 | 執行內容 | RCON | 權限 |
| --- | --- | :-: | --- |
| `/tp …` | 傳送，請見[下文](#tp)。 | ✓ | `Players.TeleportTo`, `Players.Bring`, `Map.TeleportToPoint` |
| `/getpos [player]` | 顯示你或某位玩家所在的位置。 | ✓ | `Map.View` |
| `/hurt <player> <amount> [attacker]` | 扣除生命值：可以是點數，例如 `50`，或比例，例如 `25%`。 | ✓ | `Players.Hurt` |
| `/kill <player> [attacker]` | 擊殺玩家。 | ✓ | `Players.Kill` |
| `/give_exp <player> <amount>` | 給予經驗值。 | ✓ | `Players.GiveExp` |
| `/givestats <player> [amount]` | 給予未使用的能力點數。負數代表扣除。 | ✓ | `Players.ChangeStatusPoints` |
| `/givetechpoints <player> [amount]` | 給予科技點。 | ✓ | `Players.ChangeTechnologyPoints` |
| `/givebosstechpoints <player> [amount]` | 給予古代科技點。 | ✓ | `Players.ChangeAncientPoints` |
| `/learntech <player> <technology>` | 讓玩家學會一項科技，或用 `all` 學會全部。 | ✓ | `Players.LearnTechnology` |
| `/unlearntech <player> <technology>` | 移除一項科技，或用 `all` 移除全部。 | ✓ | `Players.ForgetTechnology` |
| `/renameplayer <player> <name>` | 為玩家改名。 | ✓ | `Commands.UseOthers` |
| `/setguildleader <player>` | 讓玩家成為其公會的會長。 | ✓ | `Guilds.SetRank` |

以下指令對你自己執行相同的動作，不必指定玩家：`/giveme_exp`、`/givemestats`、`/givemetechpoints`、`/givemebosstechpoints`。

## 道具 {#items}

| 指令 | 執行內容 | RCON | 權限 |
| --- | --- | :-: | --- |
| `/give <player> <item> [amount]` | 給予道具。 | ✓ | `Players.GiveItem` |
| `/giveitems <player> <item>[:<amount>] …` | 給予多個道具，例如 `Wood:50 Stone:20`。 | ✓ | `Players.GiveItem` |
| `/giveme <item> [amount]` | 給自己一個道具。 | | `Players.GiveItem` |
| `/delitem <player> <item> [amount]` | 刪除道具。`all` 會刪除全部數量。 | ✓ | `Players.DeleteItem` |
| `/delitems <player> <item>[:<amount>] …` | 刪除多個道具。 | ✓ | `Players.DeleteItem` |
| `/clearinv <player> <container> …` | 清空 `items`、`keyitems`、`armor`、`weapons`、`food`、`dropslot` 或 `all`。 | ✓ | `Players.DeleteItem` |
| `/give_relic <player> <type> [amount]` | 給予某個[類型](#relics)的翠葉鼠雕像。 | ✓ | `Players.SetRelic` |
| `/giveme_relic <type> [amount]` | 給自己翠葉鼠雕像。 | | `Players.SetRelic` |

## 帕魯 {#pals}

| 指令 | 執行內容 | RCON | 權限 |
| --- | --- | :-: | --- |
| `/givepal <player> <Pal> [level]` | 給予帕魯。 | ✓ | `Players.GivePal` |
| `/givemepal <Pal> [level]` | 給自己一隻帕魯。 | | `Players.GivePal` |
| `/givepal_j <player> <template>` | 依[範本](pal-templates.md)給予帕魯。 | ✓ | `Players.GivePal` |
| `/givemepal_j <template>` | 依範本給自己一隻帕魯。 | | `Players.GivePal` |
| `/giveegg <player> <egg> <Pal> [level]` | 給予裝有該帕魯的[蛋](#eggs)。 | ✓ | `Players.GiveEgg` |
| `/givemeegg <egg> <Pal> [level]` | 給自己一顆這樣的蛋。 | | `Players.GiveEgg` |
| `/giveegg_j <player> <egg> <template> [level]` | 給予一顆蛋，裡面是依範本產生的帕魯。 | ✓ | `Players.GiveEgg` |
| `/givemeegg_j <egg> <template> [level]` | 給自己一顆這樣的蛋。 | | `Players.GiveEgg` |
| `/jetragon`, `/catwaifu` | 給自己一隻非常強的 Jetragon，或一隻能強化你角色的帕魯。 | | `Players.GivePal` |
| `/exportpals [player]` | 把玩家的所有帕魯儲存為範本。 | ✓ | `Commands.UseOthers` |
| `/deletepals <player> [filter]` | 刪除帕魯，請見[下文](#deletepals)。 | ✓ | `Players.DeletePal` |

## 生成 {#spawning}

| 指令 | 執行內容 | RCON | 權限 |
| --- | --- | :-: | --- |
| `/spawnpal <Pal> [X Y Z] [level]` | 在你附近或指定地點生成帕魯。 | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex <Pal> [X Y Z] [level]` | 同上，並統計每個人造成多少傷害。 | ✓ | `Creative.SpawnPal` |
| `/spawnpal_j <template> [X Y Z]` | 依[範本](pal-templates.md)生成帕魯。 | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex_j <template> [X Y Z]` | 同上，並統計傷害。 | ✓ | `Creative.SpawnPal` |
| `/spawnnpc <NPC> [X Y Z] [level]` | 生成 NPC。 | ✓ | `Creative.SpawnNpc` |
| `/summon <file>` | 執行[召喚](summons.md)，並發放獎勵。 | ✓ | `Creative.Summon` |
| `/resetoilrig <rig> [part]` | 重設油田要塞，請見[下文](#resetoilrig)。 | | `Creative.ResetOilrig` |

## 據點 {#bases}

| 指令 | 執行內容 | RCON | 權限 |
| --- | --- | :-: | --- |
| `/getnearestbase [X Y Z]` | 告訴你最近的據點屬於誰。 | ✓ | `Bases.View` |
| `/gotonearestbase [X Y Z]` | 把你傳送到那裡。 | | `Map.TeleportToBase` |
| `/killnearestbase [X Y Z]` | 摧毀該據點。PalDefender 會先儲存它。 | ✓ | `Bases.DestroyBase` |
| `/storebase [meters] [X Y]` | [儲存](bases.md)最近的據點。 | ✓ | `Bases.Store` |
| `/storedbases` | 列出最新的 10 個已儲存據點。 | ✓ | `Bases.ViewStored` |
| `/putbackbase <number or last> [force]` | 復原已儲存的據點。 | ✓ | `Bases.PutBack` |
| `/placebase <number or last> [degrees] [items] [force]` | 在你所站的位置為你的公會建立副本。 | | `Bases.PlaceCopy` |
| `/findbases …` | 尋找沒人使用的據點，請見[下文](#findbases)。 | ✓ | `Commands.UseOthers` |
| `/exportguilds` | 把所有公會寫入 `PalDefender/guildexport.json`。 | ✓ | `Commands.UseOthers` |

## 伺服器 {#server}

| 指令 | 執行內容 | RCON | 權限 |
| --- | --- | :-: | --- |
| `/version` | 顯示遊戲和 PalDefender 的版本。 | ✓ | `Server.View` |
| `/reloadcfg` | 重新讀取設定、白名單和封鎖名單。 | ✓ | `Commands.UseOthers` |
| `/pgbroadcast <message>` | 在聊天中傳訊息給所有人。 | ✓ | `Messages.Broadcast` |
| `/alert <message>` | 向所有人顯示大型公告。 | ✓ | `Messages.Alert` |
| `/send <type> <player> <message>` | 傳訊息給一名玩家：`msg`、`log`、`ilog`、`vilog` 或 `alert`。 | ✓ | `Messages.SendToPlayer` |
| `/settime <hour>` | 設定時間：`0` 到 `23`、`day` 或 `night`。 | ✓ | `Commands.UseOthers` |
| `/togglepvp` | 開啟或關閉 PvP，直到伺服器重新啟動為止。 | | `Commands.UseOthers` |
| `/setting …` | 讀取和變更執行中遊戲的設定，請見[下文](#setting)。 | ✓ | `Commands.UseOthers` |
| `/setadmin <player>` | 讓玩家成為遊戲管理員，或收回權限。玩家離開後就會失效。 | ✓ | `Commands.UseOthers` |
| `/addadminip <address>` | 把位址加入 `adminIPs`。 | ✓ | `Commands.UseOthers` |
| `/iwantplayerlist` | 在遊戲的選單中顯示所有玩家的 id。 | ✓ | `Commands.UseOthers` |
| `/gettechids`, `/getskinids` | 列出科技或造型的 id。 | ✓ | `Commands.UseOthers` |
| `/getrconcmds` | 列出 RCON 的指令。 | 僅限 | |

![警示](../../assets/server/alert.webp)

## 你自己 {#self}

| 指令 | 執行內容 | 權限 |
| --- | --- | --- |
| `/godmode [on or off]` | 沒有東西能傷害你，你也不需要食物。 | `Cheats.GodMode` |
| `/admingun`, `/agun` | 給你一把槍，打中什麼就摧毀什麼。你死亡或離開時，槍就會消失。蹲下射擊箱子，會連裡面的東西一起刪除。 | `Commands.UseOthers` |
| `/bypass [on or off]` | 讓[區域規則和玩家規則](zones-and-rules.md#bypass)對你失效。 | `Zones.Bypass`, `Rules.Bypass` |
| `/adminlogout` | 結束你的管理員權限。 | |

## 部分指令的詳細說明 {#more-about-some-commands}

### /tp {#tp}

| 指令 | 誰去哪裡 |
| --- | --- |
| `/tp <player>` | 你到該玩家身邊 |
| `/tp <player> <player>` | 第一名玩家到第二名玩家身邊 |
| `/tp <X> <Y> [Z]` | 你到地圖上的該地點 |
| `/tp <player> <X> <Y> [Z]` | 該玩家到該地點 |
| `/tp home` | 你到自己公會最近的據點 |
| `/tp oilrig`, `/tp oilrig:Lv60` | 你到油田要塞：`Lv30`、`Lv55` 或 `Lv60` |

沒有 `Z` 時，PalDefender 會自動尋找地面。

### /deletepals {#deletepals}

!!! danger "沒有篩選條件時，會刪除該玩家的所有帕魯"
    如果 PalDefender 看不懂篩選條件，就什麼都不會刪除。

| 篩選條件 | 範例 |
| --- | --- |
| `ID` | `ID Anubis, PinkLizard` |
| `Nick` | `Nick Fluffy` |
| `Gender` | `Gender male` |
| `Level`, `Rank` | `Level>10`, `Rank<=3`, `Level!=50` |
| `Lucky` | `Lucky true` |
| `Passives` | `Passives CraftSpeed_up1,Rare` |
| `Limit` | `Limit 3` 最多刪除三隻 |

```text
/deletepals steam_76561190000000000 ID Anubis Level<20 Limit 3
```

### /resetoilrig {#resetoilrig}

`<rig>` 是 `lv30`、`lv55`、`lv60` 或 `all`。`[part]` 是 `cannons`、`gastanks`、`enemies` 或 `helicopter`；省略時會重設整座要塞。`/resetoilrig launchers` 會重新設置開放世界中被摧毀的飛彈發射器，遊戲本身絕不會這麼做。

正在要塞上的玩家，要先離開再回來才會看到新的瓦斯槽。

### /findbases {#findbases}

```text
/findbases [empty|inactive|unused|all] [days=30] [builds<=5]
/findbases visit inactive days=14
/findbases next
/findbases kill next
```

`visit` 會帶你到找到的第一個據點，`next` 到下一個，`kill` 則會摧毀你正在查看的據點。視窗則以清單提供相同的功能，請見[閒置據點](bases.md#inactive)。

### /setting {#setting}

```text
/setting list death
/setting PalDeathPenaltyTime get
/setting PalDeathPenaltyTime set 10
```

它只會變更執行中的遊戲，重新啟動後就會失效。玩家的遊戲可能仍顯示舊的值。要永久變更，請使用 `PalWorldSettings.ini`。

### 蛋 {#eggs}

蛋的 id 由 `PalEgg_`、屬性和 `01` 到 `05` 的大小組成，例如 `PalEgg_Dragon_05`。屬性有 `Normal`、`Fire`、`Water`、`Leaf`、`Electricity`、`Ice`、`Earth`、`Dark` 和 `Dragon`。

### 翠葉鼠雕像 {#relics}

`CapturePower`, `HungerReduction`, `SwimSpeed`, `FoodDecayReduction`, `JumpPower`, `GliderSpeed`, `ClimbSpeed`, `StatusAilmentResist`, `StaminaReduction`, `SphereHoming`, `ExpBonus`, `RainbowPassiveRate`, `MoveSpeed`
