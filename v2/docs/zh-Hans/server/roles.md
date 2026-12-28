# 身份组和权限

身份组决定管理员在窗口中以及用聊天命令可以做什么。服务器会检查每一个操作。

![服务器的管理员和身份组](../../assets/client/admins.png)

## 身份组 {#roles}

| 身份组 | 对象 |
| --- | --- |
| `Owner` | 你自己。可以做任何事。此身份组无法更改，而且服务器始终会保留一名所有者。 |
| `Admin` | 你信任的人。几乎可以做任何事，但不能邀请管理员、编辑身份组和使用作弊。 |
| `Moderator` | 协助管理的人。可以观战、警告、踢出、封禁、传送和处理举报，但不能给予任何东西。 |
| `Viewer` | 只能查看：玩家、地图、公会和统计。 |
| `Game admin` | 用游戏的管理员密码登录且没有其他身份组的人，见[下文](#game-admin)。 |

*管理员* 页面上的 *新身份组* 用来创建你自己的身份组：设置名称，并勾选允许的操作。更改会立即生效，对在线的管理员也一样。

![创建身份组](../../assets/client/role-editor.png)

- 任何人都不能授予自己没有的权限，也不能更改权限比自己更多的身份组。
- 最初只有所有者可以编辑身份组。`Roles.Manage` 可以让其他身份组也能编辑。
- 仍有人拥有的身份组无法删除。

## 授予身份组 {#giving}

有两种方式，都在 *管理员* 页面上。

**使用一次性密码**（适用于所有安装了客户端的人）：点击 *邀请他人*，选择身份组，然后把密码告诉对方。对方加入服务器，按 `Insert` 并输入密码。密码只能使用一次，并且只在你选定的期限内有效。

**授予账号**（适用于 Steam 玩家，没有客户端也可以）：点击 *授予账号身份组*，然后选择玩家或输入 UserId。对方一加入就会拥有该身份组。

!!! warning "授予账号的身份组需要账号验证"
    只有在游戏确认账号后，PalDefender 才会给予这类身份组。Xbox 应用版的玩家无法得到确认；在使用 `-NoSteam` 或 `bUseAuth=False` 运行的服务器上也不行，因为任何人都可能冒充他人。在这些情况下，请使用一次性密码，或让对方设置自己的密码。这不会妨碍任何人玩游戏。

## 每个人自己的密码 {#passwords}

*要求拥有该身份组的每个人设置自己的密码* 可以让身份组更安全：其中的管理员每次加入都要登录，在此之前，该身份组不允许任何操作。

- 有客户端时，窗口会提示输入密码。
- 没有客户端时：第一次使用 `/setlogin <password>`，以后使用 `/login <password>`。
- 密码输错五次后，玩家必须重新加入。
- 忘记了？使用 *管理员* 页面上的 *重置密码*。服务器只保存加盐的 Argon2id 哈希，无法向任何人显示密码。

## 游戏的管理员 {#game-admin}

用 `/AdminPassword` 或 `/adminlogin` 登录且没有自己的身份组的人，会得到 `Game admin` 身份组。你可以更改它允许的内容，但不能重命名或删除它。它只用于命令：管理员密码无法打开窗口。

有自己的身份组的人，即使使用管理员密码，也只能做该身份组允许的事。`useAdminWhitelist` 和 `adminIPs` 决定可以从哪些地址使用该密码。

## 管理员的作弊 {#cheats}

作弊检查绝不会踢出或封禁管理员。作弊仍会被阻止，其他管理员也会收到通知。如果要让某个身份组真正使用某种作弊，请在 *PalDefender 允许其使用的作弊* 下勾选它。这样，该检查就不会再干预，也不会通知任何人。

对于会使服务器崩溃的请求，以及以其他玩家的名义发送的请求，任何人都无法关闭相关检查。

## 绝不允许 {#denied}

身份组编辑器中的 *绝不允许* 优先于该身份组授予的所有权限。如果某个身份组应拥有 *玩家* 的全部权限，但绝不能给予道具：勾选 *玩家*，并禁止 *给予道具*。

## 在文件中 {#file}

身份组保存在 `PalDefender/AdminClient.json` 中。`Players.*` 表示所有以 `Players.` 开头的权限，`*` 表示所有权限。

```json
"Roles": {
    "Event team": ["Creative.*", "Events.Manage", "Messages.*"]
},
"DeniedPermissions": {
    "Event team": ["Creative.DeleteKit"]
}
```

在此文件中设置 `"Enabled": false`，会为这台服务器上的所有人关闭窗口。

## 所有权限 {#permissions}

勾选标记表示新服务器上各身份组拥有的权限。所有者拥有全部权限。有些权限包含另一项权限：可以封禁的人也可以解除封禁，可以更改某项内容的人也可以查看它。

[REST API](../api/index.md#permissions) 有自己的权限，都以 `REST.` 开头。

### 玩家 {#p-players}

| 权限 | 允许的操作 | 管理员 | 版主 | 查看者 |
| --- | --- | :-: | :-: | :-: |
| `Players.View` | 查看玩家及其资料 | ✓ | ✓ | ✓ |
| `Players.ViewIdentity` | 查看 ID 和 IP 地址 | ✓ | ✓ | |
| `Players.Kick` | 踢出玩家 | ✓ | ✓ | |
| `Players.Ban` | 封禁玩家 | ✓ | ✓ | |
| `Players.Unban` | 解封玩家 | ✓ | ✓ | |
| `Players.ViewBans` | 查看谁被封禁 | ✓ | ✓ | |
| `Players.Warn` | 警告玩家 | ✓ | ✓ | |
| `Players.ViewNotes` | 查看关于玩家的备注和警告 | ✓ | ✓ | |
| `Players.AddNote` | 写关于玩家的备注 | ✓ | ✓ | |
| `Players.DeleteNote` | 删除备注和撤回警告 | ✓ | | |
| `Players.SaveReason` | 为所有管理员保存原因 | ✓ | | |
| `Players.DeleteReason` | 删除已保存的原因 | ✓ | | |
| `Players.ViewGifts` | 查看离线玩家的礼物 | ✓ | | |
| `Players.CancelGift` | 收回给离线玩家的礼物 | ✓ | | |
| `Players.TeleportTo` | 传送到玩家 | ✓ | ✓ | |
| `Players.Watch` | 观战玩家 | ✓ | ✓ | |
| `Players.Bring` | 将玩家传送到自己身边 | ✓ | ✓ | |
| `Players.Hurt` | 伤害玩家 | ✓ | | |
| `Players.Kill` | 击杀玩家 | ✓ | | |
| `Players.GiveItem` | 给予道具 | ✓ | | |
| `Players.DeleteItem` | 删除物品 | ✓ | | |
| `Players.GivePal` | 给予帕鲁 | ✓ | | |
| `Players.GiveEgg` | 给予帕鲁蛋 | ✓ | | |
| `Players.DeletePal` | 删除帕鲁 | ✓ | | |
| `Players.Undo` | 撤销管理员给予和删除的内容 | ✓ | | |
| `Players.GiveExp` | 给予经验值 | ✓ | | |
| `Players.SetMoney` | 更改金钱 | ✓ | | |
| `Players.SetRelic` | 更改翠叶鼠雕像 | ✓ | | |
| `Players.ChangeStatusPoints` | 更改状态点数 | ✓ | | |
| `Players.ChangeTechnologyPoints` | 更改科技点 | ✓ | | |
| `Players.ChangeAncientPoints` | 更改古代科技点 | ✓ | | |
| `Players.LearnTechnology` | 给予科技 | ✓ | | |
| `Players.ForgetTechnology` | 收回科技 | ✓ | | |

### 实时日志 {#p-log}

| 权限 | 允许的操作 | 管理员 | 版主 | 查看者 |
| --- | --- | :-: | :-: | :-: |
| `Log.Players` | 查看谁加入、离开和作弊 | ✓ | ✓ | ✓ |

### 据点 {#p-bases}

| 权限 | 允许的操作 | 管理员 | 版主 | 查看者 |
| --- | --- | :-: | :-: | :-: |
| `Bases.View` | 查看据点和建筑 | ✓ | ✓ | ✓ |
| `Bases.DestroyBase` | 摧毁整个据点 | ✓ | | |
| `Bases.DestroyInactive` | 摧毁已无人使用的据点 | ✓ | | |
| `Bases.DestroyBuilding` | 摧毁单个建筑 | ✓ | | |
| `Bases.ViewStored` | 查看已保存的据点 | ✓ | | |
| `Bases.Store` | 保存据点 | ✓ | | |
| `Bases.PutBack` | 恢复已保存的据点 | ✓ | | |
| `Bases.PlaceCopy` | 建造已保存据点的副本 | ✓ | | |
| `Bases.DeleteStored` | 删除已保存的据点 | ✓ | | |

### 地图 {#p-map}

| 权限 | 允许的操作 | 管理员 | 版主 | 查看者 |
| --- | --- | :-: | :-: | :-: |
| `Map.View` | 查看地图 | ✓ | ✓ | ✓ |
| `Map.TeleportToBase` | 传送到据点 | ✓ | ✓ | |
| `Map.TeleportToPoint` | 传送到地图任意位置 | ✓ | ✓ | |
| `Map.GoBack` | 传送后返回 | ✓ | ✓ | |

### 历史记录 {#p-history}

| 权限 | 允许的操作 | 管理员 | 版主 | 查看者 |
| --- | --- | :-: | :-: | :-: |
| `History.View` | 查看历史和聊天 | ✓ | ✓ | |

### 统计 {#p-statistics}

| 权限 | 允许的操作 | 管理员 | 版主 | 查看者 |
| --- | --- | :-: | :-: | :-: |
| `Statistics.View` | 查看统计 | ✓ | ✓ | ✓ |

### 创造 {#p-creative}

| 权限 | 允许的操作 | 管理员 | 版主 | 查看者 |
| --- | --- | :-: | :-: | :-: |
| `Creative.SpawnPal` | 生成帕鲁 | ✓ | | |
| `Creative.SpawnNpc` | 生成 NPC | ✓ | | |
| `Creative.Summon` | 执行召唤 | ✓ | | |
| `Creative.GiveKit` | 给予礼包 | ✓ | | |
| `Creative.SaveKit` | 创建和更改礼包 | ✓ | | |
| `Creative.DeleteKit` | 删除礼包 | ✓ | | |
| `Creative.ResetOilrig` | 重置油田要塞及其上被摧毁的内容 | ✓ | | |
| `Creative.RestoreLaunchers` | 重新架设开放世界中被摧毁的导弹发射器 | ✓ | | |

### 公会 {#p-guilds}

| 权限 | 允许的操作 | 管理员 | 版主 | 查看者 |
| --- | --- | :-: | :-: | :-: |
| `Guilds.View` | 查看公会 | ✓ | ✓ | ✓ |
| `Guilds.Create` | 创建公会 | ✓ | | |
| `Guilds.Rename` | 重命名公会 | ✓ | | |
| `Guilds.SetRank` | 更改公会职位 | ✓ | | |
| `Guilds.Join` | 将玩家加入公会 | ✓ | | |
| `Guilds.Leave` | 将玩家移出公会 | ✓ | | |
| `Guilds.ViewStorage` | 查看公会箱子和容器 | ✓ | | |
| `Guilds.AddItem` | 向其中放入物品 | ✓ | | |
| `Guilds.DeleteItem` | 删除其中的物品 | ✓ | | |

### 消息 {#p-messages}

| 权限 | 允许的操作 | 管理员 | 版主 | 查看者 |
| --- | --- | :-: | :-: | :-: |
| `Messages.SendToPlayer` | 给玩家发消息 | ✓ | ✓ | |
| `Messages.Broadcast` | 给所有人发消息 | ✓ | ✓ | |
| `Messages.Alert` | 向所有人显示警报 | ✓ | ✓ | |

### 管理团队聊天 {#p-staffchat}

| 权限 | 允许的操作 | 管理员 | 版主 | 查看者 |
| --- | --- | :-: | :-: | :-: |
| `StaffChat.Read` | 查看管理团队聊天 | ✓ | ✓ | |
| `StaffChat.Write` | 在管理团队聊天中发言 | ✓ | ✓ | |

### 举报 {#p-reports}

| 权限 | 允许的操作 | 管理员 | 版主 | 查看者 |
| --- | --- | :-: | :-: | :-: |
| `Reports.View` | 查看玩家的举报 | ✓ | ✓ | |
| `Reports.Handle` | 受理和关闭举报 | ✓ | ✓ | |

### 活动 {#p-events}

| 权限 | 允许的操作 | 管理员 | 版主 | 查看者 |
| --- | --- | :-: | :-: | :-: |
| `Events.View` | 查看活动（服务器自动执行的内容） | ✓ | | |
| `Events.Manage` | 创建和更改活动，内容限于该身份组的权限 | ✓ | | |

### 区域 {#p-zones}

| 权限 | 允许的操作 | 管理员 | 版主 | 查看者 |
| --- | --- | :-: | :-: | :-: |
| `Zones.View` | 查看地图上的区域 | ✓ | ✓ | ✓ |
| `Zones.Manage` | 绘制、更改和删除区域 | ✓ | | |
| `Zones.Bypass` | 用 /bypass 为自己关闭区域规则 | ✓ | ✓ | |

### 玩家规则 {#p-rules}

| 权限 | 允许的操作 | 管理员 | 版主 | 查看者 |
| --- | --- | :-: | :-: | :-: |
| `Rules.View` | 查看关于玩家不能做什么的规则 | ✓ | ✓ | |
| `Rules.Manage` | 创建、更改和删除这些规则 | ✓ | | |
| `Rules.Bypass` | 用 /bypass 为自己关闭这些规则 | ✓ | ✓ | |

### 服务器 {#p-server}

| 权限 | 允许的操作 | 管理员 | 版主 | 查看者 |
| --- | --- | :-: | :-: | :-: |
| `Server.View` | 查看服务器状态 | ✓ | ✓ | ✓ |

### 服务器设置 {#p-settings}

| 权限 | 允许的操作 | 管理员 | 版主 | 查看者 |
| --- | --- | :-: | :-: | :-: |
| `Settings.View` | 查看 PalDefender 的设置 | ✓ | | |
| `Settings.Change` | 更改 PalDefender 的设置 | ✓ | | |
| `Settings.ChangeBannedNames` | 更改禁止加入的名字 | | | |

### 白名单 {#p-whitelist}

| 权限 | 允许的操作 | 管理员 | 版主 | 查看者 |
| --- | --- | :-: | :-: | :-: |
| `Whitelist.View` | 查看白名单 | ✓ | | |
| `Whitelist.Add` | 将玩家加入白名单 | ✓ | | |
| `Whitelist.Remove` | 将玩家移出白名单 | ✓ | | |
| `Whitelist.Switch` | 开启和关闭白名单 | | | |

### 管理员 {#p-admins}

| 权限 | 允许的操作 | 管理员 | 版主 | 查看者 |
| --- | --- | :-: | :-: | :-: |
| `Admins.View` | 查看管理员 | ✓ | | |
| `Admins.Invite` | 邀请管理员 | | | |
| `Admins.CancelInvite` | 取消邀请 | | | |
| `Admins.Revoke` | 收回管理员的访问权限 | | | |
| `Roles.Manage` | 编辑身份组并授予账号 | | | |
| `Audit.View` | 查看管理员的操作记录 | ✓ | | |

### 聊天命令与作弊 {#p-commands}

| 权限 | 允许的操作 | 管理员 | 版主 | 查看者 |
| --- | --- | :-: | :-: | :-: |
| `Commands.UseOthers` | 使用没有单独权限的管理员命令，例如 /setadmin | | | |
| `Cheats.GodMode` | 为自己开启上帝模式 | | | |

### PalDefender 允许其使用的作弊 {#p-cheats-bypass}

| 权限 | 允许的操作 | 管理员 | 版主 | 查看者 |
| --- | --- | :-: | :-: | :-: |
| `Cheats.Bypass.Give` | 道具作弊 | | | |
| `Cheats.Bypass.Spawn` | 生成帕鲁和开发者功能 | | | |
| `Cheats.Bypass.Spheres` | 被禁止或未拥有的帕鲁球 | | | |
| `Cheats.Bypass.PalStats` | 不可能的帕鲁属性和攻击技能 | | | |
| `Cheats.Bypass.ImportPals` | 导入被禁止的帕鲁 | | | |
| `Cheats.Bypass.Damage` | 伤害作弊 | | | |
| `Cheats.Bypass.Ammo` | 弹药作弊 | | | |
| `Cheats.Bypass.Stamina` | 耐力作弊 | | | |
| `Cheats.Bypass.Fly` | 没有帕鲁也能飞行 | | | |
| `Cheats.Bypass.Distance` | 远距离拾取和打开 | | | |
| `Cheats.Bypass.Craft` | 制作未解锁的物品 | | | |
| `Cheats.Bypass.Technology` | 科技点不足的科技 | | | |
| `Cheats.Bypass.Dupe` | 复制物品 | | | |
| `Cheats.Bypass.Containers` | 其他玩家的容器和物品栏 | | | |
| `Cheats.Bypass.OthersPals` | 举起和移动其他玩家的帕鲁 | | | |
| `Cheats.Bypass.Dismantle` | 拆除其他玩家的建筑 | | | |
| `Cheats.Bypass.Rename` | 给其他玩家改名 | | | |
| `Cheats.Bypass.Surgery` | 没有医生的帕鲁手术 | | | |
| `Cheats.Bypass.Rewards` | 游戏未给予的奖励 | | | |
| `Cheats.Bypass.Fishing` | 钓鱼作弊 | | | |
| `Cheats.Bypass.FleaMarket` | 跳蚤市场作弊 | | | |
