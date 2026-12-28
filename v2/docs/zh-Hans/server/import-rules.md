# 导入规则

这些规则决定玩家可以把哪些帕鲁从全局帕鲁终端带到你的服务器，以及这些帕鲁最强可以到什么程度。

| `PalDefender/Pals/ImportRules` 中的文件 | 用途 |
| --- | --- |
| `Default.json` | 适用于所有帕鲁的规则 |
| `Anubis.json` | 适用于某一种帕鲁的规则。文件名是该 [帕鲁的 id](https://paldeck.cc/pals)。 |
| `ExampleDefault.json`, `ExampleOverride.json` | 示例。PalDefender 不会读取它们。 |

## 一个示例 {#example}

```json
{
    "PalSelectionMode": "AllowAllExceptBanned",
    "BannedPalIDs": ["JetDragon"],
    "MaxValueLimitAction": "ClampToMaxValues",
    "DisallowedPassivesAction": "RemoveFromPal",
    "DisallowedPassives": ["Legend", "Vampire"],
    "MaxLevel": 50,
    "MaxRank": 5,
    "PalSouls": { "Health": 20, "Attack": 20, "Defense": 20, "CraftSpeed": 20 },
    "IVs": { "Health": 100, "AttackMelee": 100, "AttackShot": 100, "Defense": 100 }
}
```

这里除 Jetragon 外的所有帕鲁都可以导入。过强的数值会降低，两个被动技能会被移除。

## 所有字段 {#fields}

| 字段 | 执行内容 |
| --- | --- |
| `PalSelectionMode` | `AllowAllExceptBanned` 允许除 `BannedPalIDs` 之外的所有帕鲁。`AllowOnlyListed` 只允许 `AllowedPalIDs`。仅用于 `Default.json`。 |
| `AllowedPalIDs`, `BannedPalIDs` | 对应的列表。仅用于 `Default.json`。 |
| `MaxValueLimitAction` | 如何处理超出上限的帕鲁：`BlockImport` 拒绝导入，`ClampToMaxValues` 降低数值。 |
| `MaxLevel`, `MaxRank`, `PalSouls`, `IVs` | 上限，最高 255 |
| `DisallowedPassives` | 你不想要的被动技能 |
| `DisallowedPassivesAction` | `BlockImport` 拒绝导入该帕鲁，`RemoveFromPal` 移除这些被动技能。 |
| `ConditionMode` | `RequirePalCaptureCount` 要求玩家先捕捉足够数量的同种帕鲁，才能导入。`None` 表示没有要求。 |
| `RequiredCaptureCount` | 需要捕捉的数量 |
| `AllowGenderNone` | 是否允许导入没有性别的帕鲁 |
| `BanIfPalIsImpossible` | 将不可能存在的帕鲁视为作弊 |
| `Disabled` | `true` 会关闭这些规则 |

新服务器不会禁止任何帕鲁。旧版本的文件会保留原有的禁止项。
