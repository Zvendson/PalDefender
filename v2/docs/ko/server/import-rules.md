# 가져오기 규칙

이 규칙은 플레이어가 글로벌 팰 상자에서 어떤 팰을 서버로 가져올 수 있는지, 그 팰이 얼마나 강할 수 있는지 정합니다.

| `PalDefender/Pals/ImportRules`의 파일 | 용도 |
| --- | --- |
| `Default.json` | 모든 팰에 대한 규칙 |
| `Anubis.json` | 한 팰에 대한 규칙. 파일 이름은 [팰의 ID](https://paldeck.cc/pals)입니다. |
| `ExampleDefault.json`, `ExampleOverride.json` | 예시입니다. PalDefender는 이 파일을 읽지 않습니다. |

## 예시 {#example}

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

이 예시에서는 Jetragon을 뺀 모든 팰을 가져올 수 있습니다. 너무 강한 값은 낮추고, 패시브 스킬 두 개는 제거합니다.

## 모든 필드 {#fields}

| 필드 | 하는 일 |
| --- | --- |
| `PalSelectionMode` | `AllowAllExceptBanned`는 `BannedPalIDs`를 뺀 모두를 허용합니다. `AllowOnlyListed`는 `AllowedPalIDs`만 허용합니다. `Default.json`에서만 쓸 수 있습니다. |
| `AllowedPalIDs`, `BannedPalIDs` | 위 설정에 쓰는 목록입니다. `Default.json`에서만 쓸 수 있습니다. |
| `MaxValueLimitAction` | 제한을 넘는 팰의 처리 방법: `BlockImport`는 거부하고, `ClampToMaxValues`는 값을 낮춥니다. |
| `MaxLevel`, `MaxRank`, `PalSouls`, `IVs` | 제한값, 최대 255 |
| `DisallowedPassives` | 원하지 않는 패시브 스킬 |
| `DisallowedPassivesAction` | `BlockImport`는 팰을 거부하고, `RemoveFromPal`은 해당 패시브 스킬을 제거합니다. |
| `ConditionMode` | `RequirePalCaptureCount`를 쓰면 플레이어가 같은 종을 충분히 포획한 뒤에만 팰을 가져올 수 있습니다. `None`은 아무 조건도 없습니다. |
| `RequiredCaptureCount` | 필요한 포획 수 |
| `AllowGenderNone` | 성별이 없는 팰을 가져올 수 있는지 |
| `BanIfPalIsImpossible` | 존재할 수 없는 팰을 치트로 처리합니다 |
| `Disabled` | `true`이면 이 규칙들을 끕니다 |

새 서버는 어떤 팰도 금지하지 않습니다. 이전 버전의 파일은 금지 목록을 그대로 유지합니다.
