# 命令

在游戏聊天中输入命令，或通过 [RCON](rcon.md) 发送，此时不要加斜杠。

- `<this>` 为必填，`[this]` 可以省略。
- **玩家**指 UserId，例如 `steam_76561190000000000` 或 `gdk_2535400000000000`，也可以是 PlayerUId。`/iwantplayerlist` 会在游戏的玩家列表中显示它们，窗口的个人资料中也能看到。
- **RCON** 表示该命令是否也能通过 RCON 使用。RCON 在游戏中没有角色，所以必须指定位置或玩家。
- **权限**是[身份组](roles.md)使用该命令所需的权限。

!!! tip "在哪里可以找到 id？"
    [paldeck.cc](https://paldeck.cc/) 列出了[道具](https://paldeck.cc/items)、[帕鲁](https://paldeck.cc/pals)、[科技](https://paldeck.cc/technology)、[建筑](https://paldeck.cc/buildings)、[被动技能](https://paldeck.cc/passives)和[技能](https://paldeck.cc/skills)的 id。在窗口中，所有内容都可以按名称选择。

![PalDefender 在聊天中的回复](../../assets/server/chat.png)

## 所有玩家可用 {#players}

| 指令 | 执行内容 |
| --- | --- |
| `/w <player> <message>`, `/whisper` | 只给一名玩家发消息。这里也可以使用名字。 |
| `/r <message>`, `/reply` | 回复上一个给你发消息的人。 |
| `/report <player> <reason>` | 向管理员举报玩家。 |
| `/setlogin <password>` | 供有身份组的玩家使用：设置密码。 |
| `/login <password>` | 供有身份组的玩家使用：登录。 |
| `/adminlogin <password>` | 用服务器的管理员密码登录，与 `/AdminPassword` 相同。 |

## 处罚管理 {#moderation}

| 指令 | 执行内容 | RCON | 权限 |
| --- | --- | :-: | --- |
| `/kick <player> [reason]` | 踢出玩家。 | ✓ | `Players.Kick` |
| `/ban <player> [reason]` | 永久封禁玩家。 | ✓ | `Players.Ban` |
| `/tempban <player> <length> [reason]` | 限时封禁，例如 `30m`、`12h`、`7d` 或 `2w`。 | ✓ | `Players.Ban` |
| `/ipban <player> [reason]` | 封禁在线玩家的 IP 地址。 | ✓ | `Players.Ban` |
| `/banip <address>` | 封禁 IP 地址。 | ✓ | `Players.Ban` |
| `/unban <player> [reason]` | 解除封禁。 | ✓ | `Players.Unban` |
| `/unbanip <address>` | 解除对 IP 地址的封禁。 | ✓ | `Players.Unban` |
| `/getip <player>` | 显示玩家的 IP 地址。 | ✓ | `Players.ViewIdentity` |
| `/whitelist_add <player>` | 将玩家加入白名单。 | ✓ | `Whitelist.Add` |
| `/whitelist_remove <player>` | 将玩家移出白名单。 | ✓ | `Whitelist.Remove` |
| `/whitelist_get` | 显示白名单。 | ✓ | `Whitelist.View` |
| `/spectate` | 开启游戏的观战模式。 | | `Commands.UseOthers` |
| `/imcheater` | 在你自己身上演示作弊者会受到什么处理。 | | `Commands.UseOthers` |

## 玩家 {#characters}

| 指令 | 执行内容 | RCON | 权限 |
| --- | --- | :-: | --- |
| `/tp …` | 传送，见[下文](#tp)。 | ✓ | `Players.TeleportTo`, `Players.Bring`, `Map.TeleportToPoint` |
| `/getpos [player]` | 显示你或某名玩家所在的位置。 | ✓ | `Map.View` |
| `/hurt <player> <amount> [attacker]` | 扣除生命值：可以是数值，例如 `50`，也可以是百分比，例如 `25%`。 | ✓ | `Players.Hurt` |
| `/kill <player> [attacker]` | 击杀玩家。 | ✓ | `Players.Kill` |
| `/give_exp <player> <amount>` | 给予经验值。 | ✓ | `Players.GiveExp` |
| `/givestats <player> [amount]` | 给予未使用的属性点。负数表示扣除。 | ✓ | `Players.ChangeStatusPoints` |
| `/givetechpoints <player> [amount]` | 给予科技点。 | ✓ | `Players.ChangeTechnologyPoints` |
| `/givebosstechpoints <player> [amount]` | 给予古代科技点数。 | ✓ | `Players.ChangeAncientPoints` |
| `/learntech <player> <technology>` | 解锁一项科技，或用 `all` 解锁全部。 | ✓ | `Players.LearnTechnology` |
| `/unlearntech <player> <technology>` | 移除一项科技，或用 `all` 移除全部。 | ✓ | `Players.ForgetTechnology` |
| `/renameplayer <player> <name>` | 更改玩家的名字。 | ✓ | `Commands.UseOthers` |
| `/setguildleader <player>` | 让玩家成为其公会的会长。 | ✓ | `Guilds.SetRank` |

以下命令对你自己执行相同的操作，不需要指定玩家：`/giveme_exp`、`/givemestats`、`/givemetechpoints`、`/givemebosstechpoints`。

## 道具 {#items}

| 指令 | 执行内容 | RCON | 权限 |
| --- | --- | :-: | --- |
| `/give <player> <item> [amount]` | 给予一种道具。 | ✓ | `Players.GiveItem` |
| `/giveitems <player> <item>[:<amount>] …` | 给予多种道具，例如 `Wood:50 Stone:20`。 | ✓ | `Players.GiveItem` |
| `/giveme <item> [amount]` | 给予自己一种道具。 | | `Players.GiveItem` |
| `/delitem <player> <item> [amount]` | 删除一种道具。`all` 会删除该道具的全部数量。 | ✓ | `Players.DeleteItem` |
| `/delitems <player> <item>[:<amount>] …` | 删除多种道具。 | ✓ | `Players.DeleteItem` |
| `/clearinv <player> <container> …` | 清空 `items`、`keyitems`、`armor`、`weapons`、`food`、`dropslot` 或 `all`。 | ✓ | `Players.DeleteItem` |
| `/give_relic <player> <type> [amount]` | 给予某种[类型](#relics)的雕像。 | ✓ | `Players.SetRelic` |
| `/giveme_relic <type> [amount]` | 给予自己雕像。 | | `Players.SetRelic` |

## 帕鲁 {#pals}

| 指令 | 执行内容 | RCON | 权限 |
| --- | --- | :-: | --- |
| `/givepal <player> <Pal> [level]` | 给予一只帕鲁。 | ✓ | `Players.GivePal` |
| `/givemepal <Pal> [level]` | 给予自己一只帕鲁。 | | `Players.GivePal` |
| `/givepal_j <player> <template>` | 根据[模板](pal-templates.md)给予一只帕鲁。 | ✓ | `Players.GivePal` |
| `/givemepal_j <template>` | 根据模板给予自己一只帕鲁。 | | `Players.GivePal` |
| `/giveegg <player> <egg> <Pal> [level]` | 给予一个装有指定帕鲁的[蛋](#eggs)。 | ✓ | `Players.GiveEgg` |
| `/givemeegg <egg> <Pal> [level]` | 给予自己一个这样的蛋。 | | `Players.GiveEgg` |
| `/giveegg_j <player> <egg> <template> [level]` | 给予一个蛋，里面的帕鲁来自模板。 | ✓ | `Players.GiveEgg` |
| `/givemeegg_j <egg> <template> [level]` | 给予自己一个这样的蛋。 | | `Players.GiveEgg` |
| `/jetragon`, `/catwaifu` | 给予自己一只非常强大的 Jetragon，或一只能强化你角色的帕鲁。 | | `Players.GivePal` |
| `/exportpals [player]` | 将玩家的所有帕鲁保存为模板。 | ✓ | `Commands.UseOthers` |
| `/deletepals <player> [filter]` | 删除帕鲁，见[下文](#deletepals)。 | ✓ | `Players.DeletePal` |

## 生成 {#spawning}

| 指令 | 执行内容 | RCON | 权限 |
| --- | --- | :-: | --- |
| `/spawnpal <Pal> [X Y Z] [level]` | 在你附近或指定地点生成一只帕鲁。 | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex <Pal> [X Y Z] [level]` | 同上，并统计每个人造成的伤害。 | ✓ | `Creative.SpawnPal` |
| `/spawnpal_j <template> [X Y Z]` | 根据[模板](pal-templates.md)生成一只帕鲁。 | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex_j <template> [X Y Z]` | 同上，并统计伤害。 | ✓ | `Creative.SpawnPal` |
| `/spawnnpc <NPC> [X Y Z] [level]` | 生成一个 NPC。 | ✓ | `Creative.SpawnNpc` |
| `/summon <file>` | 执行带奖励的[召唤](summons.md)。 | ✓ | `Creative.Summon` |
| `/resetoilrig <rig> [part]` | 重置油田要塞，见[下文](#resetoilrig)。 | | `Creative.ResetOilrig` |

## 据点 {#bases}

| 指令 | 执行内容 | RCON | 权限 |
| --- | --- | :-: | --- |
| `/getnearestbase [X Y Z]` | 显示最近的据点属于谁。 | ✓ | `Bases.View` |
| `/gotonearestbase [X Y Z]` | 将你传送到该据点。 | | `Map.TeleportToBase` |
| `/killnearestbase [X Y Z]` | 摧毁该据点。PalDefender 会先保存它。 | ✓ | `Bases.DestroyBase` |
| `/storebase [meters] [X Y]` | [保存](bases.md)最近的据点。 | ✓ | `Bases.Store` |
| `/storedbases` | 列出最新的 10 个已保存的据点。 | ✓ | `Bases.ViewStored` |
| `/putbackbase <number or last> [force]` | 恢复一个已保存的据点。 | ✓ | `Bases.PutBack` |
| `/placebase <number or last> [degrees] [items] [force]` | 在你所在的位置为你的公会放置一个副本。 | | `Bases.PlaceCopy` |
| `/findbases …` | 查找没人使用的据点，见[下文](#findbases)。 | ✓ | `Commands.UseOthers` |
| `/exportguilds` | 将所有公会写入 `PalDefender/guildexport.json`。 | ✓ | `Commands.UseOthers` |

## 服务器 {#server}

| 指令 | 执行内容 | RCON | 权限 |
| --- | --- | :-: | --- |
| `/version` | 显示游戏和 PalDefender 的版本。 | ✓ | `Server.View` |
| `/reloadcfg` | 重新读取设置、白名单和封禁。 | ✓ | `Commands.UseOthers` |
| `/pgbroadcast <message>` | 在聊天中向所有人发消息。 | ✓ | `Messages.Broadcast` |
| `/alert <message>` | 向所有人显示醒目的大字公告。 | ✓ | `Messages.Alert` |
| `/send <type> <player> <message>` | 给一名玩家发消息：`msg`、`log`、`ilog`、`vilog` 或 `alert`。 | ✓ | `Messages.SendToPlayer` |
| `/settime <hour>` | 设置时间：`0` 到 `23`、`day` 或 `night`。 | ✓ | `Commands.UseOthers` |
| `/togglepvp` | 开启或关闭 PvP，在服务器重启前有效。 | | `Commands.UseOthers` |
| `/setting …` | 读取和更改运行中游戏的设置，见[下文](#setting)。 | ✓ | `Commands.UseOthers` |
| `/setadmin <player>` | 将玩家设为游戏的管理员，或取消其管理员身份。玩家离开后即失效。 | ✓ | `Commands.UseOthers` |
| `/addadminip <address>` | 将地址加入 `adminIPs`。 | ✓ | `Commands.UseOthers` |
| `/iwantplayerlist` | 在游戏菜单中显示所有玩家的 id。 | ✓ | `Commands.UseOthers` |
| `/gettechids`, `/getskinids` | 列出科技或外观的 id。 | ✓ | `Commands.UseOthers` |
| `/getrconcmds` | 列出可用于 RCON 的命令。 | 仅 RCON | |

![警报消息](../../assets/server/alert.webp)

## 自己 {#self}

| 指令 | 执行内容 | 权限 |
| --- | --- | --- |
| `/godmode [on or off]` | 你不会受到任何伤害，也不需要进食。 | `Cheats.GodMode` |
| `/admingun`, `/agun` | 给予一把能摧毁任何命中目标的枪。你死亡或离开后，它就会消失。蹲下射击箱子时，箱子里的物品也会一并删除。 | `Commands.UseOthers` |
| `/bypass [on or off]` | 让[区域规则和玩家规则](zones-and-rules.md#bypass)对你失效。 | `Zones.Bypass`, `Rules.Bypass` |
| `/adminlogout` | 结束你的管理员权限。 | |

## 部分命令的详细说明 {#more-about-some-commands}

### /tp {#tp}

| 指令 | 谁去哪里 |
| --- | --- |
| `/tp <player>` | 你，前往该玩家身边 |
| `/tp <player> <player>` | 第一名玩家，前往第二名玩家身边 |
| `/tp <X> <Y> [Z]` | 你，前往地图上的该位置 |
| `/tp <player> <X> <Y> [Z]` | 该玩家，前往该位置 |
| `/tp home` | 你，前往你的公会最近的据点 |
| `/tp oilrig`, `/tp oilrig:Lv60` | 你，前往油田要塞：`Lv30`、`Lv55` 或 `Lv60` |

不填 `Z` 时，PalDefender 会自动寻找地面。

### /deletepals {#deletepals}

!!! danger "不加筛选条件会删除玩家的所有帕鲁"
    如果 PalDefender 无法识别筛选条件，就不会删除任何内容。

| 筛选条件 | 示例 |
| --- | --- |
| `ID` | `ID Anubis, PinkLizard` |
| `Nick` | `Nick Fluffy` |
| `Gender` | `Gender male` |
| `Level`, `Rank` | `Level>10`, `Rank<=3`, `Level!=50` |
| `Lucky` | `Lucky true` |
| `Passives` | `Passives CraftSpeed_up1,Rare` |
| `Limit` | `Limit 3` 最多删除三只 |

```text
/deletepals steam_76561190000000000 ID Anubis Level<20 Limit 3
```

### /resetoilrig {#resetoilrig}

`<rig>` 可以是 `lv30`、`lv55`、`lv60` 或 `all`。`[part]` 可以是 `cannons`、`gastanks`、`enemies` 或 `helicopter`；不填则重置整座要塞。`/resetoilrig launchers` 会重建开放世界中被摧毁的导弹发射器，游戏本身从不会这样做。

正在要塞上的玩家，需要先离开再回来，才能看到新的燃气罐。

### /findbases {#findbases}

```text
/findbases [empty|inactive|unused|all] [days=30] [builds<=5]
/findbases visit inactive days=14
/findbases next
/findbases kill next
```

`visit` 会带你前往找到的第一个据点，`next` 前往下一个，`kill` 会摧毁你正在查看的据点。窗口也能通过列表完成同样的操作，参见[不活跃的据点](bases.md#inactive)。

### /setting {#setting}

```text
/setting list death
/setting PalDeathPenaltyTime get
/setting PalDeathPenaltyTime set 10
```

它只更改正在运行的游戏，重启后就会失效。玩家的游戏中可能仍显示旧的数值。如需永久更改，请使用 `PalWorldSettings.ini`。

### 蛋 {#eggs}

蛋的名称由 `PalEgg_`、属性以及从 `01` 到 `05` 的大小组成，例如 `PalEgg_Dragon_05`。属性包括 `Normal`、`Fire`、`Water`、`Leaf`、`Electricity`、`Ice`、`Earth`、`Dark` 和 `Dragon`。

### 雕像 {#relics}

`CapturePower`, `HungerReduction`, `SwimSpeed`, `FoodDecayReduction`, `JumpPower`, `GliderSpeed`, `ClimbSpeed`, `StatusAilmentResist`, `StaminaReduction`, `SphereHoming`, `ExpBonus`, `RainbowPassiveRate`, `MoveSpeed`
