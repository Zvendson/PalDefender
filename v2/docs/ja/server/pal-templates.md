# パルテンプレート

テンプレートは、1 体のパルの種類、レベル、スキル、パッシブスキルなどを書いたファイルです。配布や出現に使えるほか、タマゴに入れたり、[召喚](summons.md)のボスにしたりできます。

!!! tip "手で書くより簡単な方法"
    [paldeck.cc/creator](https://paldeck.cc/creator) でこのファイルを作れます。ウィンドウの*パルを配布*ダイアログなら、ファイルなしで同じことができます。

## 使い方 {#use}

1. ファイルを `PalDefender/Pals/Templates` に保存します。例：`ArenaAnubis.json`。その中にフォルダーを作っても構いません。
2. 試してみます：`/givemepal_j ArenaAnubis`
3. 実際に使います：`/givepal_j`、`/spawnpal_j`、`/giveegg_j`、召喚、または [REST API](../api/index.md)。

`/exportpals <player>` は、プレイヤーのパルをテンプレートとして保存します。自分で作るときの出発点に便利です。

## 簡単な例 {#example}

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

必須なのは `PalID` だけです。省略したものは、ゲームの初期値になります。

## すべてのフィールド {#fields}

| フィールド | 内容 |
| --- | --- |
| `PalID` | [パルの ID](https://paldeck.cc/pals)。名前とは違うことがよくあります。 |
| `UniqueNPCID` | NPC を出現させるときの、NPC の ID |
| `Nickname` | 個別に付ける名前 |
| `SkinId` | スキン。`/getskinids` で一覧を表示できます。 |
| `Gender` | `Male`、`Female`、または `None` |
| `Level`, `Exp` | レベルと経験値 |
| `Shiny` | `true` にすると希少パルになります |
| `PartnerSkillLevel` | パートナースキルのレベル（1 以上） |
| `CondensedPals` | 濃縮に使ったパルの数 |
| `FriendshipPoints` | 信頼度 |
| `HP`, `SP`, `MP`, `Shield` | HP、スタミナ、マナ、シールド。`HP` は、出現させたパルの最大 HP にもなります。 |
| `Hunger`, `MaxHunger`, `SAN` | 満腹度と SAN 値 |
| `CraftSpeed`, `Support` | 作業速度とサポート |
| `PalSouls` | ソウル強化：`Health`、`Attack`、`Defense`、`CraftSpeed` |
| `IVs` | 個体値：`Health`、`AttackMelee`、`AttackShot`、`Defense` |
| `ActiveSkills` | 使用する[スキル](https://paldeck.cc/skills) |
| `LearntSkills` | そのほかに覚えているスキル |
| `Passives` | [パッシブスキル](https://paldeck.cc/passives)（通常のゲームでは 4 つまで） |
| `ExtraWorkSuitabilities` | 追加の作業レベル（`"Mining": 2` など） |
| `DisableWorkPreferences` | 行わない作業のリスト |
| `PhysicalHealth` | `Healthful`, `MinorInjury`, `Severe`, `Dying` |
| `WorkerSick` | `None`, `Cold`, `Sprain`, `Bulimia`, `GastricUlcer`, `Fracture`, `Weakness`, `DepressionSprain`, `DisturbingElement` |

作業の種類は `EmitFlame`、`Watering`、`Seeding`、`GenerateElectricity`、`Handcraft`、`Collection`、`Deforest`、`Mining`、`OilExtraction`、`ProductMedicine`、`Cool`、`Transport`、`MonsterFarm` です。

## うまく動かないとき {#help}

- ファイルは正しい JSON である必要があります。コメントは書けません。最後の項目の後にコンマを付けてはいけません。
- ID を 1 文字ずつ確認してください。
- ファイルのどこが間違っているかは、ログに書かれます。
