# 帕鲁模板

模板用一个文件描述一只帕鲁：种类、等级、技能、被动技能等。你可以用它来给予或生成帕鲁、把帕鲁放进蛋里，或作为[召唤](summons.md)的首领。

!!! tip "比手动编写更简单"
    [paldeck.cc/creator](https://paldeck.cc/creator) 可以为你生成这些文件。在窗口中，*给予帕鲁* 对话框也能做到同样的事，不需要任何文件。

## 使用方法 {#use}

1. 将文件保存在 `PalDefender/Pals/Templates` 中，例如 `ArenaAnubis.json`。也可以放在其中的子文件夹里。
2. 试一试：`/givemepal_j ArenaAnubis`
3. 使用它：`/givepal_j`、`/spawnpal_j`、`/giveegg_j`、召唤或 [REST API](../api/index.md)。

`/exportpals <player>` 会将玩家的帕鲁保存为模板，很适合作为你自己制作模板的起点。

## 一个简单的示例 {#example}

```json
{
    "PalID": "Anubis",
    "Nickname": "Arena Anubis",
    "Level": 50,
    "PartnerSkillLevel": 1,
    "HP": 3500,
    "SAN": 100,
    "PalSouls": { "Health": 10, "Attack": 10, "Defense": 10, "CraftSpeed": 0 },
    "IVs": { "Health": 80, "AttackMelee": 80, "AttackShot": 80, "Defense": 80 },
    "ActiveSkills": ["SandTornado", "Unique_Anubis_GroundPunch", "RockLance"],
    "Passives": ["Legend", "CraftSpeed_up3"],
    "ExtraWorkSuitabilities": { "Mining": 2 }
}
```

只有 `PalID` 是必填的。省略的内容会使用游戏的默认值。

## 所有字段 {#fields}

| 字段 | 说明 |
| --- | --- |
| `PalID` | [帕鲁的 id](https://paldeck.cc/pals)。它往往与名称不同。 |
| `UniqueNPCID` | NPC 的 id，用于生成 NPC |
| `Nickname` | 自定义名字 |
| `SkinId` | 外观。`/getskinids` 会列出所有外观。 |
| `Gender` | `Male`、`Female` 或 `None` |
| `Level`, `Exp` | 等级和经验值 |
| `Shiny` | `true` 会让它成为稀有帕鲁 |
| `PartnerSkillLevel` | 伙伴技能的等级，至少为 1 |
| `CondensedPals` | 用于浓缩它的帕鲁数量 |
| `FriendshipPoints` | 它的信赖度 |
| `HP`, `SP`, `MP`, `Shield` | 生命值、耐力、法力和护盾。`HP` 同时也是生成的帕鲁的最大生命值。 |
| `Hunger`, `MaxHunger`, `SAN` | 饱食度和 SAN 值 |
| `CraftSpeed`, `Support` | 工作速度和支援 |
| `PalSouls` | 帕鲁之魂：`Health`、`Attack`、`Defense`、`CraftSpeed` |
| `IVs` | 天赋：`Health`、`AttackMelee`、`AttackShot`、`Defense` |
| `ActiveSkills` | 它使用的[技能](https://paldeck.cc/skills) |
| `LearntSkills` | 它还会的其他技能 |
| `Passives` | 它的[被动技能](https://paldeck.cc/passives)，正常游戏中为四个 |
| `ExtraWorkSuitabilities` | 额外的工作等级，例如 `"Mining": 2` |
| `DisableWorkPreferences` | 它不做的工作列表 |
| `PhysicalHealth` | `Healthful`, `MinorInjury`, `Severe`, `Dying` |
| `WorkerSick` | `None`, `Cold`, `Sprain`, `Bulimia`, `GastricUlcer`, `Fracture`, `Weakness`, `DepressionSprain`, `DisturbingElement` |

工作类型包括 `EmitFlame`、`Watering`、`Seeding`、`GenerateElectricity`、`Handcraft`、`Collection`、`Deforest`、`Mining`、`OilExtraction`、`ProductMedicine`、`Cool`、`Transport`、`MonsterFarm`。

## 不起作用？ {#help}

- 文件必须是有效的 JSON：不能有注释，最后一项后面也不能有逗号。
- 逐个字母检查 id。
- 日志会指出文件哪里有错。
