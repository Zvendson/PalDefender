# Import rules

These rules say which Pals players may bring to your server from the global Palbox, and how strong they may be.

| File in `PalDefender/Pals/ImportRules` | What it is for |
| --- | --- |
| `Default.json` | The rules for all Pals |
| `Anubis.json` | Rules for one Pal. The name of the file is the [id of the Pal](https://paldeck.cc/pals). |
| `ExampleDefault.json`, `ExampleOverride.json` | Examples. PalDefender does not read them. |

## An example {#example}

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

Here everything but Jetragon may come in. What is too strong is lowered, and two passives are taken off.

## All fields {#fields}

| Field | What it does |
| --- | --- |
| `PalSelectionMode` | `AllowAllExceptBanned` allows all but `BannedPalIDs`. `AllowOnlyListed` allows only `AllowedPalIDs`. Only in `Default.json`. |
| `AllowedPalIDs`, `BannedPalIDs` | The lists for it. Only in `Default.json`. |
| `MaxValueLimitAction` | What happens to a Pal above the limits: `BlockImport` refuses it, `ClampToMaxValues` lowers it. |
| `MaxLevel`, `MaxRank`, `PalSouls`, `IVs` | The limits, 255 at most |
| `DisallowedPassives` | Passives you do not want |
| `DisallowedPassivesAction` | `BlockImport` refuses the Pal, `RemoveFromPal` takes the passives off. |
| `ConditionMode` | `RequirePalCaptureCount` lets a player bring a Pal only after they caught enough of its kind. `None` asks for nothing. |
| `RequiredCaptureCount` | How many that are |
| `AllowGenderNone` | Whether Pals without a gender may come in |
| `BanIfPalIsImpossible` | Treats a Pal that cannot exist as a cheat |
| `Disabled` | `true` turns these rules off |

A new server bans no Pal. A file from an older version keeps what it bans.
