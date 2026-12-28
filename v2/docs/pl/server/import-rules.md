# Zasady importu

Te zasady mówią, jakie Pale gracze mogą sprowadzić na twój serwer z globalnego Palboxa i jak silne mogą być.

| Plik w `PalDefender/Pals/ImportRules` | Do czego służy |
| --- | --- |
| `Default.json` | Zasady dla wszystkich Pali |
| `Anubis.json` | Zasady dla jednego Pala. Nazwa pliku to [id Pala](https://paldeck.cc/pals). |
| `ExampleDefault.json`, `ExampleOverride.json` | Przykłady. PalDefender ich nie wczytuje. |

## Przykład {#example}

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

Tutaj wejść może wszystko oprócz Jetragon. To, co za silne, zostaje obniżone, a dwie umiejętności pasywne są usuwane.

## Wszystkie pola {#fields}

| Pole | Co robi |
| --- | --- |
| `PalSelectionMode` | `AllowAllExceptBanned` dopuszcza wszystkie oprócz `BannedPalIDs`. `AllowOnlyListed` dopuszcza tylko `AllowedPalIDs`. Tylko w `Default.json`. |
| `AllowedPalIDs`, `BannedPalIDs` | Listy do tego pola. Tylko w `Default.json`. |
| `MaxValueLimitAction` | Co się dzieje z Palem powyżej limitów: `BlockImport` go odrzuca, `ClampToMaxValues` obniża jego wartości. |
| `MaxLevel`, `MaxRank`, `PalSouls`, `IVs` | Limity, najwyżej 255 |
| `DisallowedPassives` | Umiejętności pasywne, których nie chcesz |
| `DisallowedPassivesAction` | `BlockImport` odrzuca Pala, `RemoveFromPal` usuwa te umiejętności pasywne. |
| `ConditionMode` | `RequirePalCaptureCount` pozwala graczowi sprowadzić Pala dopiero wtedy, gdy złapie dość Pali tego gatunku. `None` niczego nie wymaga. |
| `RequiredCaptureCount` | Ile ich potrzeba |
| `AllowGenderNone` | Czy mogą wejść Pale bez płci |
| `BanIfPalIsImpossible` | Traktuje Pala, który nie może istnieć, jako oszustwo |
| `Disabled` | `true` wyłącza te zasady |

Nowy serwer nie blokuje żadnego Pala. Plik ze starszej wersji zachowuje swoje blokady.
