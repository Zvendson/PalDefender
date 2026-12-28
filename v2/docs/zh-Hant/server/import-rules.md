# 匯入規則

這些規則決定玩家可以從全域帕魯終端帶哪些帕魯到你的伺服器，以及這些帕魯可以有多強。

| `PalDefender/Pals/ImportRules` 中的檔案 | 用途 |
| --- | --- |
| `Default.json` | 適用於所有帕魯的規則 |
| `Anubis.json` | 適用於單一帕魯的規則。檔案名稱就是該 [帕魯的 id](https://paldeck.cc/pals)。 |
| `ExampleDefault.json`, `ExampleOverride.json` | 範例。PalDefender 不會讀取它們。 |

## 範例 {#example}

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

在這個例子中，除了 Jetragon 以外都可以帶進來。太強的數值會被調低，並會移除兩個被動技能。

## 所有欄位 {#fields}

| 欄位 | 執行內容 |
| --- | --- |
| `PalSelectionMode` | `AllowAllExceptBanned` 允許 `BannedPalIDs` 以外的所有帕魯。`AllowOnlyListed` 只允許 `AllowedPalIDs`。僅用於 `Default.json`。 |
| `AllowedPalIDs`, `BannedPalIDs` | 上述設定使用的清單。僅用於 `Default.json`。 |
| `MaxValueLimitAction` | 帕魯超過上限時的處理方式：`BlockImport` 會拒絕，`ClampToMaxValues` 會調低數值。 |
| `MaxLevel`, `MaxRank`, `PalSouls`, `IVs` | 上限，最高 255 |
| `DisallowedPassives` | 你不想要的被動技能 |
| `DisallowedPassivesAction` | `BlockImport` 會拒絕該帕魯，`RemoveFromPal` 會移除那些被動技能。 |
| `ConditionMode` | 使用 `RequirePalCaptureCount` 時，玩家必須先捕獲足夠數量的同種帕魯，才能帶進來。`None` 則沒有任何要求。 |
| `RequiredCaptureCount` | 需要捕獲的數量 |
| `AllowGenderNone` | 是否允許沒有性別的帕魯進來 |
| `BanIfPalIsImpossible` | 把不可能存在的帕魯視為作弊 |
| `Disabled` | `true` 會關閉這些規則 |

新伺服器不會禁止任何帕魯。舊版本留下的檔案則會維持原本的禁止名單。
