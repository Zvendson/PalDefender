# インポートルール

グローバルパルボックスからサーバーに持ち込めるパルと、その強さの上限を決めるルールです。

| `PalDefender/Pals/ImportRules` のファイル | 用途 |
| --- | --- |
| `Default.json` | すべてのパルに適用されるルール |
| `Anubis.json` | 1 種類のパル用のルール。ファイル名は [パルの ID](https://paldeck.cc/pals) にします。 |
| `ExampleDefault.json`, `ExampleOverride.json` | 見本です。PalDefender は読み込みません。 |

## 例 {#example}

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

この例では、Jetragon 以外のすべてを持ち込めます。強すぎる値は下げられ、2 つのパッシブスキルは外されます。

## すべてのフィールド {#fields}

| フィールド | 実行内容 |
| --- | --- |
| `PalSelectionMode` | `AllowAllExceptBanned` は `BannedPalIDs` 以外をすべて許可します。`AllowOnlyListed` は `AllowedPalIDs` だけを許可します。`Default.json` でのみ使えます。 |
| `AllowedPalIDs`, `BannedPalIDs` | 上の設定で使うリスト。`Default.json` でのみ使えます。 |
| `MaxValueLimitAction` | 上限を超えたパルの扱い：`BlockImport` は持ち込みを拒否し、`ClampToMaxValues` は値を下げます。 |
| `MaxLevel`, `MaxRank`, `PalSouls`, `IVs` | 上限（最大 255） |
| `DisallowedPassives` | 禁止するパッシブスキル |
| `DisallowedPassivesAction` | `BlockImport` はパルを拒否し、`RemoveFromPal` はパッシブスキルを外します。 |
| `ConditionMode` | `RequirePalCaptureCount` にすると、同じ種類を十分な数だけ捕獲したプレイヤーしか持ち込めません。`None` なら条件はありません。 |
| `RequiredCaptureCount` | 必要な捕獲数 |
| `AllowGenderNone` | 性別のないパルの持ち込みを許可するかどうか |
| `BanIfPalIsImpossible` | 存在するはずのないパルをチートとして扱います |
| `Disabled` | `true` にすると、これらのルールを無効にします |

新しいサーバーでは、どのパルも禁止されていません。古いバージョンのファイルでは、禁止の設定がそのまま残ります。
