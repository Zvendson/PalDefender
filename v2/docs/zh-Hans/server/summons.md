# 召唤

召唤是指带有地点、特殊能力和奖励的首领。PalDefender 会统计每个人造成的伤害，并向最佳战斗者发放你承诺的奖励。

![根据文件执行的召唤](../../assets/client/summon.mp4)

## 三个步骤 {#steps}

1. 在 `PalDefender/Pals/Templates` 中为首领制作[模板](pal-templates.md)。
2. 将召唤保存在 `PalDefender/Pals/Summons` 中，例如 `ArenaBoss.json`。
3. 用 `/summon ArenaBoss`、窗口的 *创造 > 召唤* 页面或[活动](events.md)来启动它。

```json
{
    "PalTemplate": "ArenaAnubis",
    "BossBattleName": "Arena Anubis",
    "X": 230,
    "Y": -486,
    "Z": 4097,
    "SpawnScale": 1.5,
    "DamageTakenMultiplier": 0.75,
    "DisableStatuses": ["Poison", "Burn", "Freeze"],
    "Rewards": {
        "1": { "Drops": [ { "ItemID": "Money", "Count": 50000 }, { "AncientTechnologyPoints": 3 } ] },
        "2": { "Drops": [ { "EXP": { "Min": 10000, "Max": 20000 } } ] },
        "Default": { "Drops": [ { "ItemID": "Money", "Count": 1000, "Chance": 75 } ] }
    }
}
```

`/getpos` 会显示你所在位置的坐标。

## 首领 {#boss}

| 字段 | 默认值 | 执行内容 |
| --- | --- | --- |
| `PalTemplate` | 必填 | 首领的模板。其中的 `HP` 就是首领的生命值。 |
| `X`, `Y`, `Z` | 必填 | 出现的位置 |
| `BossBattleName` | 帕鲁的名称 | 在消息、日志和 Discord 中显示的名字 |
| `Uncapturable` | `false` | 任何人都无法捕捉它。 |
| `CapturableAtHealthPercent` | `15` | 只有生命值降到此百分比或更低时，才能捕捉它。 |
| `DisableAI` | `false` | 它会站着不动。 |
| `SpawnScale` | `1` | 它的大小 |
| `DamageTakenMultiplier` | `1` | 它受到多少伤害。`0.5` 表示一半。 |
| `DamageDealtMultiplier` | `1` | 它造成多少伤害 |
| `DisableStatuses` | 无 | 对它无效的状态，例如 `Poison`、`Burn`、`Freeze`、`Electrical`、`Stun`、`Sleep` |
| `DisableDamageMeter` | `false` | 不统计伤害。此时 `Default` 会发给所有在线玩家。 |
| `Rewards` | 无 | 玩家得到的内容 |

## 奖励 {#rewards}

首领死亡或被捕捉后，每名造成过伤害的玩家都会获得名次。PalDefender 会查找该名次的奖励，例如 `"1"`，如果没有，则使用 `"Default"`。此时已经离开的玩家什么也得不到。

![一场首领战开始](../../assets/client/boss-battle.mp4)

每个条目只给予一种内容：

| 条目 | 示例 |
| --- | --- |
| 道具 | `{ "ItemID": "Money", "Count": 5000 }` |
| 帕鲁蛋 | `{ "EggID": "PalEgg_Dark_05", "PalTemplate": "RaidReward", "Level": 50 }` |
| 经验值 | `{ "EXP": 15000 }` |
| 科技点 | `{ "TechnologyPoints": 2 }` |
| 古代科技点 | `{ "AncientTechnologyPoints": 1 }` |

- 除了固定数字，也可以使用范围：`{ "Min": 100, "Max": 250 }`。
- `"Chance": 30` 表示有 30% 的几率给予该条目，每名玩家单独计算。

## 随机战利品 {#pools}

`Drops` 会单独计算每个条目的几率。使用 `Pools` 时，奖励还可以从一组条目中抽取：

```json
"1": {
    "Drops": [ { "ItemID": "Money", "Count": 10000 } ],
    "Pools": [
        {
            "Mode": "OneOf",
            "Chance": 35,
            "Entries": [
                { "ItemID": "AncientArmor", "Weight": 5 },
                { "ItemID": "AncientHelmet", "Weight": 5 },
                { "EggID": "PalEgg_Dark_05", "PalTemplate": "RaidReward", "Weight": 1 }
            ]
        },
        {
            "Mode": "Pick",
            "Rolls": 2,
            "Unique": false,
            "Entries": [
                { "ItemID": "Money", "Count": 5000, "Weight": 3 },
                { "ItemID": "AssaultRifleBullet", "Count": 100, "Weight": 1 }
            ]
        }
    ]
}
```

| `Mode` | 给予的内容 |
| --- | --- |
| `OneOf` | 一个条目。`Weight` 表示每个条目的权重：权重为 5 的出现几率是权重为 1 的五倍。 |
| `Pick` | 按 `Weight` 抽取 `Rolls` 个条目。设置 `"Unique": false` 后，同一条目可以出现多次。 |
| `All` | 所有条目 |
| `Independent` | 每个条目按各自的 `Chance` 计算 |

整组的 `Chance` 决定这一组给予内容的几率。不填则必定给予。条目也可以有自己的 `Unique`，例如让金币可以出现两次，而同组的其他条目不会重复。

## 检查 {#check}

- 先试一下模板：`/givemepal_j ArenaAnubis`
- 日志会指出错误，也会指出写在那里不起作用的字段，例如 `Drops` 中的 `Weight`。
- `HealthMultiplier` 和 `HPMultiplier` 已经移除。请在模板中设置 `HP`。
- 首领太快就被击败？先提高 `HP`，再降低 `DamageTakenMultiplier`。
