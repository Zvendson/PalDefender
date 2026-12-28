# 设置

所有设置都在 `PalDefender/Config.json` 中。PalDefender 会在首次启动时创建该文件，并在更新后以默认值加入新设置。它绝不会更改你设置过的值。

- **在游戏中**：使用窗口中的 *服务器设置*。更改会立即生效。
- **在文件中**：保存文件，然后在聊天中或通过 RCON 发送 `/reloadcfg`。服务器可以继续运行。

![窗口中的设置](../../assets/client/server-settings.png)

!!! note "表格中的图标"
    :material-key: 最初只有所有者可以更改。:material-restart: 需要重启服务器。

如果 PalDefender 无法读取文件，例如因为少了一个逗号，它会在日志中说明，保留之前的设置，并且不会改动文件。请改正后输入 `/reloadcfg`。JSON 不允许注释，最后一项后面也不能有逗号。

## 处罚与警告 {#punishments}

| 设置 | 默认值 | 执行内容 |
| --- | --- | --- |
| `shouldWarnCheaters` | `true` | 在聊天中告知玩家其作弊已被发现。 |
| `shouldWarnCheatersReason` | `false` | 同时告诉对方是因何被抓的。 |
| `shouldKickCheaters` | `true` | 踢出作弊被抓的玩家。 |
| `shouldBanCheaters` | `false` | 封禁作弊被抓的玩家。 |
| `shouldIPBanCheaters` | `false` | 封禁作弊被抓玩家的 IP 地址。使用同一地址的其他人也会被一并封禁。 |
| `allowPlayerReports` | `true` | 允许玩家在聊天中用 /report 向管理员举报他人。 |
| `warningsUntilKick` | `0` | 管理员警告达到此次数后，每次新增警告还会踢出该玩家。0 表示从不。 |
| `warningsUntilBan` | `0` | 管理员警告达到此次数后，每次新增警告还会封禁该玩家。0 表示从不。 |
| `warningBanMinutes` | `0` | 警告过多导致的封禁时长（分钟）。0 表示永久。 |

## 作弊检查 {#checks}

| 设置 | 默认值 | 执行内容 |
| --- | --- | --- |
| `itemSpawnDetectionEnabled` | `true` | 检测凭空制造道具的玩家。 |
| `itemDupeDetectionEnabled` | `true` | 禁止移动或购买负数数量的道具，这样做会复制道具。 |
| `inventoryProtectionEnabled` | `true` | 阻止玩家拿走或销毁其他玩家的道具。 |
| `containerAccessDetectionEnabled` | `true` | 检测伸手进入不属于自己的容器的玩家。 |
| `fleaMarketDetectionEnabled` | `true` | 检测跳蚤市场中的作弊行为。 |
| `fishingDetectionEnabled` | `true` | 禁止不钓鱼就获得鱼，以及消耗他人的鱼饵。 |
| `palAccessDetectionEnabled` | `true` | 禁止拿取、移动、放生或出售其他玩家的帕鲁。 |
| `impersonationDetectionEnabled` | `true` | 禁止以其他玩家的名义发送请求，以及非公会会长任命公会会长。 |
| `malformedRequestDetectionEnabled` | `true` | 禁止发送含有可能导致服务器崩溃的数值的请求。 |
| `rewardDetectionEnabled` | `true` | 禁止领取没有任何 NPC 会给的表情奖励，以及不付费就订购鱼。 |
| `attackSkillDetectionEnabled` | `true` | 禁止给帕鲁装备未学会的攻击技能，或超出数量上限的技能。 |
| `baseCampDupeDetectionEnabled` | `true` | 禁止在据点最边缘建造，这样做会复制道具。 |
| `flyDetectionEnabled` | `true` | 检测没有可供骑乘飞行的帕鲁却在飞行的玩家。 |
| `interactionDistanceDetectionEnabled` | `true` | 检测拾取或使用距离过远物品的玩家。 |
| `lockedRecipeDetectionEnabled` | `true` | 禁止制作玩家尚未解锁的物品。 |
| `workbenchRecipeDetectionEnabled` | `true` | 禁止制作工作台上没有的配方。 |
| `techPointDetectionEnabled` | `true` | 禁止在点数不足时解锁科技。 |
| `palSphereDetectionEnabled` | `true` | 检测投掷自己没有的帕鲁球的玩家。 |
| `illegalSphereDetectionEnabled` | `true` | 检测使用游戏中无法获得的帕鲁球的玩家。 |
| `palStatsDetectionEnabled` | `true` | 检测以游戏不允许的方式提升帕鲁属性的玩家。 |
| `punishIllegalPalStats` | `true` | 同时处罚。关闭则只记录到日志。 |
| `surgeryDetectionEnabled` | `true` | 禁止不与医生对话就给帕鲁做手术。 |
| `punishSurgeryExploit` | `true` | 同时处罚不经医生尝试手术的玩家。关闭则只记录到日志。 |
| `debugFunctionDetectionEnabled` | `true` | 检测使用游戏开发者功能的玩家。 |
| `forgedDamageDetectionEnabled` | `true` | 检测玩家声称但未实际造成的伤害和击杀。 |
| `pvpDetectionEnabled` | `true` | 检测服务器不允许对其他玩家及其帕鲁造成的伤害。 |
| `liftDetectionEnabled` | `true` | 阻止玩家举起其他玩家及其帕鲁。 |
| `dismantleDetectionEnabled` | `true` | 阻止玩家拆除他人的建筑。 |
| `renameDetectionEnabled` | `true` | 阻止玩家给其他玩家改名。 |
| `doubleLoginDetectionEnabled` | `true` | 拒绝已在服务器上的账号重复加入。 |

## 耐力、伤害与弹药 {#stamina}

| 设置 | 默认值 | 执行内容 |
| --- | --- | --- |
| `staminaCheatDetectionEnabled` | `true` | 检测耐力从不下降的玩家。 |
| `staminaCheatDetectionThresholdSeconds` | `5` | 该状态持续多少秒后才算作弊。 |
| `damageCheatDetectionEnabled` | `true` | 检测造成超出能力范围伤害的玩家。 |
| `damageCheatDetectionTolerancePercent` | `25` | 超出可能值后仍放行的百分比。 |
| `damageCheatDetectionWeaponBasePowerMultiplier` | `3` | 单次攻击最多可达武器威力的多少倍。 |
| `ammoCheatDetectionEnabled` | `true` | 检测装有不可能弹药的武器。 |

## 远距离拾取 {#picking-up}

| 设置 | 默认值 | 执行内容 |
| --- | --- | --- |
| `antiVacuumEnabled` | `true` | 阻止玩家从远处拾取物品。 |
| `antiVacuumMaxPickupDistance` | `800` | 物品在多远内可以拾取。100 为 1 米。 |
| `antiVacuumBlockAutoPickup` | `true` | 检查地上的道具。 |
| `antiVacuumBlockRelicObtain` | `true` | 检查世界中的翠叶鼠雕像。 |
| `antiVacuumBlockNoteObtain` | `true` | 检查世界中的笔记。 |
| `antiVacuumBlockEggPickup` | `true` | 禁止自动拾取帕鲁蛋。 |
| `antiVacuumShowBlockMessage` | `true` | 告知玩家距离过远。 |
| `antiVacuumBlockMessage` | 一段文字 | 距离过远时看到的内容。 |

## 谁可以加入 {#joining}

| 设置 | 默认值 | 执行内容 |
| --- | --- | --- |
| `useWhitelist` :material-key: | `false` | 只允许白名单中的玩家加入。 |
| `whitelistMessage` | 一段文字 | 不在白名单中的玩家看到的内容。 |
| `bannedNames` :material-key: | `anquan666`, `Goldberg` | 拒绝名称中含有这些文本的玩家加入。区分大小写。 |
| `uniquePlayerNames` | `true` | 防止两名玩家同名，不区分大小写。用已被占用的名字加入的人，名字后面会加上数字。 |
| `reservedNames` | [一个列表](moderation.md#names) | 任何玩家都不能使用的名字，不区分大小写；* 代表任意内容。用这些名字加入的人会被命名为 Player 加数字。即使没有此列表，也没有人能使用 PalDefender 自己的名字。 |

## 聊天与文本 {#texts}

| 设置 | 默认值 | 执行内容 |
| --- | --- | --- |
| `language` | `en` | PalDefender 在聊天中及对玩家使用的语言。日志文件保持英文。 |
| `chatSenderName` | `PalDefender` | PalDefender 在聊天中使用的名字。游戏把 SYSTEM 显示为蓝色，其他名字显示为白色；使用其他名字时，长消息会分成几条。 |
| `MOTD` | 三行 | 玩家加入时在聊天中看到的内容，逐行显示。{PlayerName} 和 {ServerName} 会自动填入。 |
| `bannedChatWords` | `mmoexp`, `mm0exp` | 拦截含有这些词语的聊天消息。游戏管理员可以发送。 |
| `allowWhispers` | `true` | 允许玩家用 /w 互相私聊，用 /r 回复。管理员可以在历史记录中查看。 |
| `hideChatFromOthers` | `true` | 公会聊天、附近玩家聊天和私聊只发送给可以阅读的玩家。关闭后，每个玩家的游戏都会收到全部内容，只是不显示。 |
| `chatBypassWait` | `true` | 允许玩家随意快速发言。关闭则保留游戏自带的发言间隔。 |
| `chatMessageMaxLen` | `128` | 聊天中每行的最大长度。PalDefender 会把自己过长的消息分成多行，且不接受更长的指令。 |

## 聊天公告 {#announcements}

| 设置 | 默认值 | 执行内容 |
| --- | --- | --- |
| `announceConnections` | `false` | 在聊天中公告谁加入和离开。 |
| `announceAdminConnections` | `false` | 管理员加入和离开时也会提示。 |
| `announcePunishments` | `false` | 在聊天中公告谁因作弊被踢出或封禁。 |
| `announcePlayerDeaths` | `false` | 在聊天中公告谁死了、怎么死的。 |
| `announceOpenOilrigBoxes` | `false` | 在聊天中公告谁打开了钻井平台的最后一个宝箱。 |
| `announceHelicopterKills` | `false` | 在聊天中公告谁击落了油田要塞的直升机。 |
| `announcePlayerSummons` | `false` | 在聊天中公告玩家召唤了哪些袭击头目。 |
| `announceAdminSummons` | `false` | 在聊天中公告管理员生成了哪些帕鲁、在何处。 |
| `announceAdminSummonsKill` | `true` | 在聊天中公告谁击杀了管理员生成的帕鲁。 |

## 游戏规则 {#rules}

| 设置 | 默认值 | 执行内容 |
| --- | --- | --- |
| `blockEmergencyRespawn` | `true` | 关闭游戏菜单中的紧急复活。 |
| `palStatsMaxRank` | `-1` | 玩家可以将帕鲁属性提升到何种程度。0 表示完全不可，-1 表示游戏允许的上限。 |
| `bannedBaseWorkers` | `KingWhale`, `BOSS_KingWhale`, `BOSS_KingWhale_otomo` | 不能在据点工作的帕鲁 ID。头目等变种需要单独添加。 |
| `oilrigChestLockSeconds` | `300` | 击落大型钻井平台直升机的公会独占最后一个宝箱的秒数。0 表示不锁定。 |
| `droppedPalPickupRange` | `99999` | 掉落的帕鲁在多远内可以拾取。100 为 1 米。 |
| `treeHitPauseSeconds` | `0.1` | 两次砍树之间必须间隔的秒数。 |
| `pvpMaxToBuildingDamage` | `100` | 对他人建筑单次攻击的最大伤害。0 表示无伤害。 |

## 玩家历史记录 {#history}

| 设置 | 默认值 | 执行内容 |
| --- | --- | --- |
| `keepHistory` :material-key: :material-restart: | `true` | 记录玩家和管理员的操作。 |
| `keepHistoryDays` :material-key: :material-restart: | `90` | 保存多少天，更早的会被删除。0 表示永久。 |
| `recordPositions` :material-key: | `true` | 记录玩家所在的位置，用于地图上的轨迹和热力图。需要开启历史记录。 |
| `keepPositionsDays` :material-key: :material-restart: | `7` | 玩家位置保存多少天，但不会超过其余历史记录的保存时间。32 名从不休息的玩家每天约占用 6 MB。 |
| `shareChatHistory` | `true` | 让所有使用 PalDefender Client 的玩家（不只是管理员）查看全局聊天。 |
| `shareChatSinceFirstJoin` | `true` | 他们只能查看首次加入之后发送的内容。 |

## 日志文件 {#logs}

| 设置 | 默认值 | 执行内容 |
| --- | --- | --- |
| `logChat` | `true` | 将聊天记录到日志。 |
| `logPlayerLogins` | `true` | 将谁加入和离开记录到日志。 |
| `logPlayerDeaths` | `true` | 将谁死亡及死因记录到日志。 |
| `logPlayerBuildings` | `true` | 将玩家的建造和拆除记录到日志。 |
| `logPlayerSummons` | `true` | 将玩家召唤的突袭头目记录到日志。 |
| `logPlayerCaptures` | `true` | 将玩家捕捉了哪些帕鲁记录到日志。 |
| `logCraftings` | `true` | 将玩家的制作记录到日志。 |
| `logTechUnlocks` | `true` | 将玩家解锁的科技记录到日志。 |
| `logFleaMarket` | `true` | 将跳蚤市场的买卖记录到日志。 |
| `logOpenOilrigBoxes` | `true` | 将谁打开钻井平台宝箱记录到日志。 |
| `logHelicopterKills` | `true` | 将谁击落钻井平台直升机记录到日志。 |
| `logPlayerDamage` | `false` | 将玩家造成的伤害记录到日志。数量很大。 |
| `logSummonDamage` | `true` | 将生成的帕鲁造成和受到的每次攻击记录到单独的文件。 |
| `logAllDamage` | `false` | 将对任何目标的每次攻击记录到单独的文件。在繁忙的服务器上数量很大。 |
| `logPlayerIP` | `true` | 在玩家名称旁记录 IP 地址。 |
| `logPlayerUID` | `false` | 在玩家名称旁记录 PlayerUId。 |
| `savePlayerIPs` | `true` | 在 Players.json 中保存玩家的 IP 地址。 |
| `logRCON` | `false` | 将经由 RCON 的指令记录到日志。 |
| `logNetworking` | `false` | 将玩家的游戏向服务器发出的请求记录到单独的文件。数量很大。 |
| `logNetworkingToConsole` | `true` | 也在服务器控制台中显示。 |

## Discord Webhook {#webhooks}

| 设置 | 默认值 | 执行内容 |
| --- | --- | --- |
| `PalWebhooks.webhookURL_Chat` :material-key: | 空 | PalDefender 发布聊天内容的位置。 |
| `PalWebhooks.webhookURL_GuildChat` :material-key: | 空 | PalDefender 发布公会聊天的位置。 |
| `PalWebhooks.webhookURL_Commands` :material-key: | 空 | PalDefender 发布所用指令的位置。 |
| `PalWebhooks.webhookURL_Deaths` :material-key: | 空 | PalDefender 发布死亡信息的位置。 |
| `PalWebhooks.webhookURL_JoinLeave` :material-key: | 空 | PalDefender 发布加入和离开信息的位置。 |
| `PalWebhooks.webhookURL_Summons` :material-key: | 空 | PalDefender 发布召唤信息的位置。 |
| `PalWebhooks.webhookURL_Oilrig` :material-key: | 空 | PalDefender 发布钻井平台动态的位置。 |
| `PalWebhooks.webhookURL_AntiCheats` :material-key: | 空 | PalDefender 发布作弊被抓信息的位置。 |

## 管理指令 {#commands}

| 设置 | 默认值 | 执行内容 |
| --- | --- | --- |
| `useAdminWhitelist` :material-key: | `true` | 聊天中的管理指令只接受来自管理员 IP 地址的。 |
| `adminIPs` :material-key: | `127.0.0.1` | 管理员 IP 地址。 |
| `adminAutoLogin` :material-key: | `false` | 从管理员 IP 地址加入的人无需密码即成为游戏管理员。 |
| `allowGodmodeOnehit` :material-key: | `false` | 无敌模式下的管理员一击必杀。 |
| `preventAdminPasswordInChat` :material-key: | `true` | 拦截含有服务器管理员密码的聊天消息。 |

## 服务器与 RCON {#server}

| 设置 | 默认值 | 执行内容 |
| --- | --- | --- |
| `exitServerOnStartupFailure` :material-restart: | `true` | PalDefender 无法启动时停止服务器，使其绝不在无保护状态下运行。 |
| `RCONTimeout` | `31` | 连续多少秒没有指令后关闭 RCON 连接。 |
| `RCONbase64` | `false` | 将通过 RCON 收到的、能按 Base64 读取的内容全部视为 Base64。不开启时 PalDefender 也能识别 Base64，因此几乎不需要。 |

## 每日消息 {#motd}

`MOTD` 是一个由多行文字组成的列表。PalDefender 会替换以下占位符：

`{ServerName}`, `{PlayerName}`, `{Difficulty}`, `{DeathPenalty}`, `{IsPvP}`, `{IsHardcore}`, `{FriendlyFire}`, `{ExpRate}`, `{PalCaptureRate}`, `{PalSpawnNumRate}`, `{EnemyDropItemRate}`, `{PalEggDefaultHatchingTime}`, `{DayTimeSpeedRate}`, `{NightTimeSpeedRate}`, `{PalStomachDecreaceRate}`, `{PalStaminaDecreaceRate}`, `{SupplyDropSpan}`, `{BaseCampMaxNumInGuild}`, `{MaxBuildingLimitNum}`, `{AllowGlobalPalboxExport}`, `{AllowGlobalPalboxImport}`

```json
"MOTD": [
    "Welcome {PlayerName} to {ServerName}!",
    "Experience: x{ExpRate}. Have fun!"
]
```

## 语言 {#languages}

`language` 可以是以下值之一：`de`、`en`、`es`、`es-MX`、`fr`、`id`、`it`、`ja`、`ko`、`pl`、`pt-BR`、`ru`、`th`、`tr`、`vi`、`zh-Hans`、`zh-Hant`。

它适用于聊天消息、命令的回复、踢出和封禁的原因，以及 REST API。日志文件和控制台始终使用英语，道具和帕鲁的名称也一样。PalDefender 会翻译自带的默认文本，例如 `MOTD`，前提是你没有修改过它们。
