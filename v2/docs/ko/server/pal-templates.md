# 팰 템플릿

템플릿은 팰 하나의 종, 레벨, 스킬, 패시브 스킬 등을 파일에 적은 것입니다. 이것으로 팰을 지급하거나, 생성하거나, 알에 넣거나, [소환](summons.md)의 보스로 쓸 수 있습니다.

!!! tip "직접 쓰는 것보다 쉬운 방법"
    [paldeck.cc/creator](https://paldeck.cc/creator)에서 이 파일을 만들 수 있습니다. 창에서는 *팰 지급* 대화 상자가 파일 없이 같은 일을 합니다.

## 사용 방법 {#use}

1. 파일을 `PalDefender/Pals/Templates`에 저장하세요. 예: `ArenaAnubis.json`. 그 안에 폴더를 만들어도 됩니다.
2. 시험해 보세요: `/givemepal_j ArenaAnubis`
3. 사용하세요: `/givepal_j`, `/spawnpal_j`, `/giveegg_j`, 소환 또는 [REST API](../api/index.md).

`/exportpals <player>`는 플레이어의 팰을 템플릿으로 저장합니다. 나만의 템플릿을 만들 때 좋은 출발점입니다.

## 간단한 예시 {#example}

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

`PalID`만 꼭 필요합니다. 나머지는 생략하면 게임의 기본값이 됩니다.

## 모든 필드 {#fields}

| 필드 | 설명 |
| --- | --- |
| `PalID` | [팰의 ID](https://paldeck.cc/pals)입니다. 이름과 다른 경우가 많습니다. |
| `UniqueNPCID` | NPC를 생성할 때 쓰는 NPC의 ID |
| `Nickname` | 별명 |
| `SkinId` | 스킨입니다. `/getskinids`로 목록을 볼 수 있습니다. |
| `Gender` | `Male`, `Female` 또는 `None` |
| `Level`, `Exp` | 레벨과 경험치 |
| `Shiny` | `true`이면 희귀 팰이 됩니다 |
| `PartnerSkillLevel` | 파트너 스킬의 레벨, 최소 1 |
| `CondensedPals` | 농축에 사용한 팰의 수 |
| `FriendshipPoints` | 신뢰도 |
| `HP`, `SP`, `MP`, `Shield` | 체력, 기력, 마나, 실드입니다. `HP`는 생성한 팰의 최대 체력이기도 합니다. |
| `Hunger`, `MaxHunger`, `SAN` | 포만도와 정신력 |
| `CraftSpeed`, `Support` | 작업 속도와 지원 |
| `PalSouls` | 영혼: `Health`, `Attack`, `Defense`, `CraftSpeed` |
| `IVs` | 재능: `Health`, `AttackMelee`, `AttackShot`, `Defense` |
| `ActiveSkills` | 사용하는 [스킬](https://paldeck.cc/skills) |
| `LearntSkills` | 그 밖에 배운 스킬 |
| `Passives` | [패시브 스킬](https://paldeck.cc/passives), 일반 게임에서는 네 개 |
| `ExtraWorkSuitabilities` | 추가 작업 레벨. 예: `"Mining": 2` |
| `DisableWorkPreferences` | 하지 않을 작업의 목록 |
| `PhysicalHealth` | `Healthful`, `MinorInjury`, `Severe`, `Dying` |
| `WorkerSick` | `None`, `Cold`, `Sprain`, `Bulimia`, `GastricUlcer`, `Fracture`, `Weakness`, `DepressionSprain`, `DisturbingElement` |

작업의 종류는 `EmitFlame`, `Watering`, `Seeding`, `GenerateElectricity`, `Handcraft`, `Collection`, `Deforest`, `Mining`, `OilExtraction`, `ProductMedicine`, `Cool`, `Transport`, `MonsterFarm`입니다.

## 작동하지 않나요? {#help}

- 파일은 올바른 JSON이어야 합니다. 주석을 넣거나 마지막 항목 뒤에 쉼표를 붙이면 안 됩니다.
- ID를 한 글자씩 확인하세요.
- 파일의 무엇이 잘못되었는지는 로그에 나옵니다.
