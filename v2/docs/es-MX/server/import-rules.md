# Reglas de importación

Estas reglas dicen qué Pals pueden traer los jugadores a tu servidor desde la Caja Pal global, y qué tan fuertes pueden ser.

| Archivo en `PalDefender/Pals/ImportRules` | Para qué sirve |
| --- | --- |
| `Default.json` | Las reglas para todos los Pals |
| `Anubis.json` | Reglas para un solo Pal. El nombre del archivo es el [ID del Pal](https://paldeck.cc/pals). |
| `ExampleDefault.json`, `ExampleOverride.json` | Ejemplos. PalDefender no los lee. |

## Un ejemplo {#example}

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

Aquí puede entrar todo menos Jetragon. Lo que es demasiado fuerte se reduce, y se quitan dos habilidades pasivas.

## Todos los campos {#fields}

| Campo | Qué hace |
| --- | --- |
| `PalSelectionMode` | `AllowAllExceptBanned` permite todos menos `BannedPalIDs`. `AllowOnlyListed` permite solo `AllowedPalIDs`. Solo en `Default.json`. |
| `AllowedPalIDs`, `BannedPalIDs` | Las listas correspondientes. Solo en `Default.json`. |
| `MaxValueLimitAction` | Lo que pasa con un Pal que supera los límites: `BlockImport` lo rechaza, `ClampToMaxValues` reduce sus valores. |
| `MaxLevel`, `MaxRank`, `PalSouls`, `IVs` | Los límites, 255 como máximo |
| `DisallowedPassives` | Habilidades pasivas que no quieres |
| `DisallowedPassivesAction` | `BlockImport` rechaza el Pal, `RemoveFromPal` quita las habilidades pasivas. |
| `ConditionMode` | `RequirePalCaptureCount` deja que un jugador traiga un Pal solo después de haber capturado suficientes de su especie. `None` no exige nada. |
| `RequiredCaptureCount` | Cuántos son |
| `AllowGenderNone` | Si pueden entrar Pals sin género |
| `BanIfPalIsImpossible` | Trata como trampa a un Pal que no puede existir |
| `Disabled` | `true` desactiva estas reglas |

Un servidor nuevo no prohíbe ningún Pal. Un archivo de una versión anterior conserva lo que prohíbe.
