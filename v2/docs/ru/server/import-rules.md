# Правила импорта

Эти правила определяют, каких Палов игроки могут переносить на ваш сервер из глобального палбокса и насколько сильными они могут быть.

| Файл в `PalDefender/Pals/ImportRules` | Для чего |
| --- | --- |
| `Default.json` | Правила для всех Палов |
| `Anubis.json` | Правила для одного Пала. Имя файла — это [id этого Пала](https://paldeck.cc/pals). |
| `ExampleDefault.json`, `ExampleOverride.json` | Примеры. PalDefender их не читает. |

## Пример {#example}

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

Здесь можно переносить всех, кроме Jetragon. Слишком высокие значения снижаются, а два пассивных навыка убираются.

## Все поля {#fields}

| Поле | Что делает |
| --- | --- |
| `PalSelectionMode` | `AllowAllExceptBanned` разрешает всех, кроме `BannedPalIDs`. `AllowOnlyListed` разрешает только `AllowedPalIDs`. Только в `Default.json`. |
| `AllowedPalIDs`, `BannedPalIDs` | Списки для этого режима. Только в `Default.json`. |
| `MaxValueLimitAction` | Что происходит с Палом, который превышает пределы: `BlockImport` не пропускает его, `ClampToMaxValues` снижает значения. |
| `MaxLevel`, `MaxRank`, `PalSouls`, `IVs` | Пределы, не больше 255 |
| `DisallowedPassives` | Нежелательные пассивные навыки |
| `DisallowedPassivesAction` | `BlockImport` не пропускает Пала, `RemoveFromPal` убирает эти пассивные навыки. |
| `ConditionMode` | `RequirePalCaptureCount` позволяет перенести Пала, только если игрок уже поймал достаточно таких же. `None` ничего не требует. |
| `RequiredCaptureCount` | Сколько именно |
| `AllowGenderNone` | Можно ли переносить Палов без пола |
| `BanIfPalIsImpossible` | Считает читом Пала, которого не может существовать |
| `Disabled` | `true` отключает эти правила |

Новый сервер не запрещает ни одного Пала. Файл от старой версии сохраняет свои запреты.
