# 소환

소환은 정해진 위치, 특별한 힘, 보상이 있는 보스입니다. PalDefender는 누가 피해를 얼마나 주는지 집계해 가장 잘 싸운 플레이어에게 약속한 보상을 줍니다.

![파일로 만든 소환](../../assets/client/summon.mp4)

## 세 단계로 만들기 {#steps}

1. `PalDefender/Pals/Templates`에 보스의 [템플릿](pal-templates.md)을 만드세요.
2. 소환을 `PalDefender/Pals/Summons`에 저장하세요. 예: `ArenaBoss.json`.
3. `/summon ArenaBoss`, 창의 *크리에이티브 > 소환* 페이지, 또는 [이벤트](events.md)로 시작하세요.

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

`/getpos`는 내가 서 있는 곳의 좌표를 표시합니다.

## 보스 {#boss}

| 필드 | 기본값 | 하는 일 |
| --- | --- | --- |
| `PalTemplate` | 필수 | 보스의 템플릿입니다. 템플릿의 `HP`가 보스의 체력입니다. |
| `X`, `Y`, `Z` | 필수 | 나타나는 위치 |
| `BossBattleName` | 해당 팰 | 메시지, 로그, Discord에 나오는 이름 |
| `Uncapturable` | `false` | 아무도 포획할 수 없습니다. |
| `CapturableAtHealthPercent` | `15` | 체력이 이 비율 이하일 때만 포획할 수 있습니다. |
| `DisableAI` | `false` | 가만히 서 있습니다. |
| `SpawnScale` | `1` | 크기 |
| `DamageTakenMultiplier` | `1` | 받는 피해의 배율입니다. `0.5`는 절반입니다. |
| `DamageDealtMultiplier` | `1` | 주는 피해의 배율 |
| `DisableStatuses` | 없음 | 통하지 않는 상태 이상. 예: `Poison`, `Burn`, `Freeze`, `Electrical`, `Stun`, `Sleep` |
| `DisableDamageMeter` | `false` | 피해량을 집계하지 않습니다. 이때 `Default`는 접속 중인 모두에게 지급됩니다. |
| `Rewards` | 없음 | 플레이어가 받는 것 |

## 보상 {#rewards}

보스가 죽거나 포획되면 피해를 준 모든 플레이어에게 순위가 매겨집니다. PalDefender는 `"1"`처럼 그 순위의 보상을 찾고, 없으면 `"Default"`를 씁니다. 그전에 서버를 나간 사람은 아무것도 받지 못합니다.

![보스전이 시작되는 모습](../../assets/client/boss-battle.mp4)

항목 하나는 정확히 한 가지를 줍니다:

| 항목 | 예시 |
| --- | --- |
| 아이템 | `{ "ItemID": "Money", "Count": 5000 }` |
| 알 | `{ "EggID": "PalEgg_Dark_05", "PalTemplate": "RaidReward", "Level": 50 }` |
| 경험치 | `{ "EXP": 15000 }` |
| 기술 포인트 | `{ "TechnologyPoints": 2 }` |
| 고대 기술 포인트 | `{ "AncientTechnologyPoints": 1 }` |

- 숫자 대신 범위도 쓸 수 있습니다: `{ "Min": 100, "Max": 250 }`.
- `"Chance": 30`은 100번 중 30번꼴로 그 항목을 주며, 플레이어마다 따로 추첨합니다.

## 확률로 얻는 전리품 {#pools}

`Drops`는 항목마다 따로 추첨합니다. `Pools`를 쓰면 보상을 묶음에서 고를 수도 있습니다:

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

| `Mode` | 지급 내용 |
| --- | --- |
| `OneOf` | 항목 하나. `Weight`는 각 항목이 나올 가능성입니다. 5는 1보다 다섯 배 자주 나옵니다. |
| `Pick` | `Weight`에 따라 `Rolls`개의 항목. `"Unique": false`이면 같은 항목이 여러 번 나올 수 있습니다. |
| `All` | 모든 항목 |
| `Independent` | 각 항목을 자체 `Chance`에 따라 |

묶음의 `Chance`는 그 묶음이 무언가를 줄 확률입니다. 없으면 항상 줍니다. 항목에도 자체 `Unique`를 넣을 수 있습니다. 예를 들어 다른 것은 겹치지 않는 묶음에서 돈만 두 번 나오게 할 수 있습니다.

## 확인하기 {#check}

- 먼저 템플릿을 시험해 보세요: `/givemepal_j ArenaAnubis`
- 로그에는 오류뿐 아니라 `Drops` 안의 `Weight`처럼 그 자리에서 아무 효과가 없는 필드도 나옵니다.
- `HealthMultiplier`와 `HPMultiplier`는 없어졌습니다. 템플릿에서 `HP`를 설정하세요.
- 보스가 너무 빨리 쓰러지나요? 먼저 `HP`를 올린 다음 `DamageTakenMultiplier`를 낮추세요.
