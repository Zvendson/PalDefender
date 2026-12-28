# 召喚

召喚是一隻有指定地點、特殊能力和獎勵的頭目。PalDefender 會統計每個人造成多少傷害，並把你承諾的獎勵發給最佳戰士。

![來自檔案的召喚](../../assets/client/summon.mp4)

## 三個步驟 {#steps}

1. 在 `PalDefender/Pals/Templates` 為頭目建立[範本](pal-templates.md)。
2. 把召喚儲存在 `PalDefender/Pals/Summons`，例如命名為 `ArenaBoss.json`。
3. 用 `/summon ArenaBoss`、視窗的 *創造 > 召喚* 頁面，或[活動](events.md)來啟動它。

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

`/getpos` 會顯示你所站位置的座標。

## 頭目 {#boss}

| 欄位 | 預設值 | 執行內容 |
| --- | --- | --- |
| `PalTemplate` | 必填 | 頭目的範本。範本中的 `HP` 就是頭目的生命值。 |
| `X`, `Y`, `Z` | 必填 | 出現的地點 |
| `BossBattleName` | 該帕魯 | 牠在訊息、日誌和 Discord 中的名稱 |
| `Uncapturable` | `false` | 沒有人能捕獲牠。 |
| `CapturableAtHealthPercent` | `15` | 只有在生命值低於或等於這個比例時，才能捕獲牠。 |
| `DisableAI` | `false` | 牠會站著不動。 |
| `SpawnScale` | `1` | 牠的大小 |
| `DamageTakenMultiplier` | `1` | 牠受到多少傷害。`0.5` 代表一半。 |
| `DamageDealtMultiplier` | `1` | 牠造成多少傷害 |
| `DisableStatuses` | 無 | 對牠無效的效果，例如 `Poison`、`Burn`、`Freeze`、`Electrical`、`Stun`、`Sleep` |
| `DisableDamageMeter` | `false` | 不統計傷害。這時 `Default` 會發給所有線上玩家。 |
| `Rewards` | 無 | 玩家會得到什麼 |

## 獎勵 {#rewards}

頭目死亡或被捕獲後，每位造成傷害的玩家都會得到一個名次。PalDefender 會尋找該名次的獎勵，例如 `"1"`，沒有的話就使用 `"Default"`。那時已經離開的人什麼都得不到。

![頭目戰開始](../../assets/client/boss-battle.mp4)

每個項目只會給予一種東西：

| 項目 | 範例 |
| --- | --- |
| 道具 | `{ "ItemID": "Money", "Count": 5000 }` |
| 帕魯蛋 | `{ "EggID": "PalEgg_Dark_05", "PalTemplate": "RaidReward", "Level": 50 }` |
| 經驗值 | `{ "EXP": 15000 }` |
| 科技點 | `{ "TechnologyPoints": 2 }` |
| 古代科技點 | `{ "AncientTechnologyPoints": 1 }` |

- 除了單一數字，也可以使用範圍：`{ "Min": 100, "Max": 250 }`。
- `"Chance": 30` 表示每 100 次有 30 次會給予該項目，並為每位玩家分別擲骰。

## 隨機戰利品 {#pools}

`Drops` 會為每個項目分別擲骰。使用 `Pools`，獎勵也可以從一個群組中挑選：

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

| `Mode` | 給予什麼 |
| --- | --- |
| `OneOf` | 一個項目。`Weight` 決定每個項目出現的機率：5 出現的頻率是 1 的五倍。 |
| `Pick` | 依 `Weight` 給予 `Rolls` 個項目。設定 `"Unique": false` 時，同一個項目可能出現不只一次。 |
| `All` | 所有項目 |
| `Independent` | 每個項目依照自己的 `Chance` |

群組的 `Chance` 決定它有多常給予東西。沒有設定就一定會給。項目也可以有自己的 `Unique`，例如在其他東西都不重複的群組裡，讓金錢可以出現兩次。

## 檢查 {#check}

- 先試試範本：`/givemepal_j ArenaAnubis`
- 日誌會指出錯誤，也會指出放錯位置而沒有作用的欄位，例如 `Drops` 中的 `Weight`。
- `HealthMultiplier` 和 `HPMultiplier` 已經移除。請在範本中設定 `HP`。
- 頭目太快被打倒？先提高 `HP`，再降低 `DamageTakenMultiplier`。
