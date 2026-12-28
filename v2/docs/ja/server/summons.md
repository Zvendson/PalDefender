# 召喚

召喚は、場所、特別な能力、報酬を決めたボスです。PalDefender は、誰がどれだけダメージを与えたかを集計し、活躍した人に決めておいた報酬を渡します。

![ファイルからの召喚](../../assets/client/summon.mp4)

## 3 つのステップ {#steps}

1. `PalDefender/Pals/Templates` に、ボスの[テンプレート](pal-templates.md)を作ります。
2. 召喚のファイルを `PalDefender/Pals/Summons` に保存します。例：`ArenaBoss.json`。
3. `/summon ArenaBoss`、ウィンドウの*クリエイティブ > 召喚*のページ、または[イベント](events.md)で開始します。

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

`/getpos` は、今いる場所の座標を表示します。

## ボス {#boss}

| フィールド | 初期値 | 実行内容 |
| --- | --- | --- |
| `PalTemplate` | 必須 | ボスのテンプレート。その `HP` がボスの HP になります。 |
| `X`, `Y`, `Z` | 必須 | 現れる場所 |
| `BossBattleName` | そのパルの名前 | メッセージ、ログ、Discord で使われる名前 |
| `Uncapturable` | `false` | 誰も捕獲できません。 |
| `CapturableAtHealthPercent` | `15` | 残り HP がこの割合以下のときだけ捕獲できます。 |
| `DisableAI` | `false` | その場から動きません。 |
| `SpawnScale` | `1` | 大きさ |
| `DamageTakenMultiplier` | `1` | 受けるダメージの倍率。`0.5` なら半分です。 |
| `DamageDealtMultiplier` | `1` | 与えるダメージの倍率 |
| `DisableStatuses` | なし | 効かない状態異常（`Poison`、`Burn`、`Freeze`、`Electrical`、`Stun`、`Sleep` など） |
| `DisableDamageMeter` | `false` | ダメージを集計しません。その場合、`Default` がオンラインの全員に配られます。 |
| `Rewards` | なし | プレイヤーがもらえるもの |

## 報酬 {#rewards}

ボスが倒されるか捕獲されると、ダメージを与えたすべてのプレイヤーに順位が付きます。PalDefender は `"1"` のような順位の報酬を探し、なければ `"Default"` を使います。その時点で退出している人は、何ももらえません。

![ボスバトルの開始](../../assets/client/boss-battle.mp4)

1 つの項目で渡せるものは、必ず 1 種類です：

| 項目 | 例 |
| --- | --- |
| アイテム | `{ "ItemID": "Money", "Count": 5000 }` |
| パルのタマゴ | `{ "EggID": "PalEgg_Dark_05", "PalTemplate": "RaidReward", "Level": 50 }` |
| 経験値 | `{ "EXP": 15000 }` |
| テクノロジーポイント | `{ "TechnologyPoints": 2 }` |
| 古代テクノロジーポイント | `{ "AncientTechnologyPoints": 1 }` |

- 数値の代わりに、範囲も指定できます：`{ "Min": 100, "Max": 250 }`。
- `"Chance": 30` にすると、その項目は 30% の確率で渡されます。抽選はプレイヤーごとに行います。

## 確率で決まる報酬 {#pools}

`Drops` は、項目を 1 つずつ別々に抽選します。`Pools` を使うと、グループの中から選ぶこともできます：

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

| `Mode` | 渡される内容 |
| --- | --- |
| `OneOf` | 1 つの項目。`Weight` は選ばれやすさを表します。5 の項目は、1 の項目の 5 倍選ばれやすくなります。 |
| `Pick` | `Weight` に従って、`Rolls` の数だけ選びます。`"Unique": false` にすると、同じ項目が 2 回以上選ばれることもあります。 |
| `All` | すべての項目 |
| `Independent` | それぞれの `Chance` に従って、項目ごとに抽選 |

グループの `Chance` は、そのグループから何かが渡される確率です。省略すると、必ず渡されます。項目ごとに `Unique` を指定することもできます。たとえば、ほかの項目が重複しないグループで、お金だけを 2 回出るようにできます。

## 確認する {#check}

- まずテンプレートを試します：`/givemepal_j ArenaAnubis`
- 間違いはログに書かれます。`Drops` の中の `Weight` のように、その場所では効果のないフィールドも分かります。
- `HealthMultiplier` と `HPMultiplier` はなくなりました。テンプレートの `HP` で設定してください。
- ボスがすぐに倒されてしまうときは、まず `HP` を上げ、次に `DamageTakenMultiplier` を下げてください。
