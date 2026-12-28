# Importregeln

Diese Regeln legen fest, welche Pals Spieler aus der globalen Pal-Box auf deinen Server bringen dürfen, und wie stark sie sein dürfen.

| Datei in `PalDefender/Pals/ImportRules` | Wofür sie da ist |
| --- | --- |
| `Default.json` | Die Regeln für alle Pals |
| `Anubis.json` | Regeln für einen Pal. Der Name der Datei ist die [ID des Pals](https://paldeck.cc/pals). |
| `ExampleDefault.json`, `ExampleOverride.json` | Beispiele. PalDefender liest sie nicht ein. |

## Ein Beispiel {#example}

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

Hier darf alles außer Jetragon herein. Was zu stark ist, wird gesenkt, und zwei Passivfähigkeiten werden entfernt.

## Alle Felder {#fields}

| Feld | Was es tut |
| --- | --- |
| `PalSelectionMode` | `AllowAllExceptBanned` erlaubt alle außer `BannedPalIDs`. `AllowOnlyListed` erlaubt nur `AllowedPalIDs`. Nur in `Default.json`. |
| `AllowedPalIDs`, `BannedPalIDs` | Die Listen dafür. Nur in `Default.json`. |
| `MaxValueLimitAction` | Was mit einem Pal über den Grenzen passiert: `BlockImport` lehnt ihn ab, `ClampToMaxValues` senkt ihn. |
| `MaxLevel`, `MaxRank`, `PalSouls`, `IVs` | Die Grenzen, höchstens 255 |
| `DisallowedPassives` | Passivfähigkeiten, die du nicht möchtest |
| `DisallowedPassivesAction` | `BlockImport` lehnt den Pal ab, `RemoveFromPal` entfernt die Passivfähigkeiten. |
| `ConditionMode` | Mit `RequirePalCaptureCount` darf ein Spieler einen Pal erst mitbringen, wenn er genug von dieser Art gefangen hat. `None` verlangt nichts. |
| `RequiredCaptureCount` | Wie viele das sind |
| `AllowGenderNone` | Ob Pals ohne Geschlecht herein dürfen |
| `BanIfPalIsImpossible` | Behandelt einen Pal, den es nicht geben kann, als Cheat |
| `Disabled` | `true` schaltet diese Regeln aus |

Ein neuer Server verbietet keinen Pal. Eine Datei aus einer älteren Version behält ihre Verbote.
