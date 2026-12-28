# 帕魯範本

範本用一個檔案描述一隻帕魯：種類、等級、技能、被動技能等等。你可以用它來給予帕魯、生成帕魯、把帕魯放進蛋裡，或當作[召喚](summons.md)的頭目。

!!! tip "比手動編寫更簡單"
    [paldeck.cc/creator](https://paldeck.cc/creator) 可以為你產生這些檔案。在視窗中，*給予帕魯* 對話框能做到同樣的事，而且不需要檔案。

## 使用方法 {#use}

1. 把檔案儲存在 `PalDefender/Pals/Templates`，例如命名為 `ArenaAnubis.json`。放在其中的子資料夾也可以。
2. 試試看：`/givemepal_j ArenaAnubis`
3. 使用它：`/givepal_j`、`/spawnpal_j`、`/giveegg_j`、召喚或 [REST API](../api/index.md)。

`/exportpals <player>` 會把玩家的帕魯儲存為範本，很適合當作你自己範本的起點。

## 簡單的範例 {#example}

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

只有 `PalID` 是必填。省略的項目都會使用遊戲的預設值。

## 所有欄位 {#fields}

| 欄位 | 說明 |
| --- | --- |
| `PalID` | [帕魯的 id](https://paldeck.cc/pals)。它常與名稱不同。 |
| `UniqueNPCID` | NPC 的 id，用來生成 NPC |
| `Nickname` | 自訂的名稱 |
| `SkinId` | 造型。`/getskinids` 會列出所有造型。 |
| `Gender` | `Male`、`Female` 或 `None` |
| `Level`, `Exp` | 等級和經驗值 |
| `Shiny` | `true` 會讓牠成為稀有帕魯 |
| `PartnerSkillLevel` | 夥伴技能的等級，至少為 1 |
| `CondensedPals` | 已有多少隻帕魯濃縮到牠身上 |
| `FriendshipPoints` | 牠的信賴度 |
| `HP`, `SP`, `MP`, `Shield` | 生命值、耐力、魔力和護盾。`HP` 同時也是生成的帕魯的最大生命值。 |
| `Hunger`, `MaxHunger`, `SAN` | 飽食度和理智值 |
| `CraftSpeed`, `Support` | 工作速度和支援 |
| `PalSouls` | 帕魯之魂：`Health`、`Attack`、`Defense`、`CraftSpeed` |
| `IVs` | 天賦：`Health`、`AttackMelee`、`AttackShot`、`Defense` |
| `ActiveSkills` | 牠使用的[技能](https://paldeck.cc/skills) |
| `LearntSkills` | 牠會的其他技能 |
| `Passives` | 牠的[被動技能](https://paldeck.cc/passives)，在一般遊戲中為四個 |
| `ExtraWorkSuitabilities` | 額外的工作等級，例如 `"Mining": 2` |
| `DisableWorkPreferences` | 牠不做的工作的清單 |
| `PhysicalHealth` | `Healthful`, `MinorInjury`, `Severe`, `Dying` |
| `WorkerSick` | `None`, `Cold`, `Sprain`, `Bulimia`, `GastricUlcer`, `Fracture`, `Weakness`, `DepressionSprain`, `DisturbingElement` |

工作類型有 `EmitFlame`、`Watering`、`Seeding`、`GenerateElectricity`、`Handcraft`、`Collection`、`Deforest`、`Mining`、`OilExtraction`、`ProductMedicine`、`Cool`、`Transport`、`MonsterFarm`。

## 沒有作用？ {#help}

- 檔案必須是有效的 JSON：不能有註解，最後一個項目後面也不能有逗號。
- 逐字檢查 id。
- 日誌會說明檔案哪裡有錯。
