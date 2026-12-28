# Reglas de importación

Estas reglas dicen qué Pals pueden traer los jugadores a tu servidor desde la Caja Pal global y lo fuertes que pueden ser.

| Archivo en `PalDefender/Pals/ImportRules` | Para qué sirve |
| --- | --- |
| `Default.json` | Las reglas para todos los Pals |
| `Anubis.json` | Reglas para un Pal. El nombre del archivo es el [id del Pal](https://paldeck.cc/pals). |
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

Aquí puede entrar todo menos Jetragon. Lo que es demasiado fuerte se rebaja, y se quitan dos técnicas pasivas.

## Todos los campos {#fields}

| Campo | Qué hace |
| --- | --- |
| `PalSelectionMode` | `AllowAllExceptBanned` permite todos menos `BannedPalIDs`. `AllowOnlyListed` permite solo `AllowedPalIDs`. Solo en `Default.json`. |
| `AllowedPalIDs`, `BannedPalIDs` | Las listas correspondientes. Solo en `Default.json`. |
| `MaxValueLimitAction` | Qué pasa con un Pal que supera los límites: `BlockImport` lo rechaza, `ClampToMaxValues` lo rebaja. |
| `MaxLevel`, `MaxRank`, `PalSouls`, `IVs` | Los límites, 255 como máximo |
| `DisallowedPassives` | Técnicas pasivas que no quieres |
| `DisallowedPassivesAction` | `BlockImport` rechaza el Pal, `RemoveFromPal` le quita las técnicas pasivas. |
| `ConditionMode` | `RequirePalCaptureCount` solo deja traer un Pal si el jugador ha capturado suficientes de su especie. `None` no exige nada. |
| `RequiredCaptureCount` | Cuántos son |
| `AllowGenderNone` | Si pueden entrar Pals sin género |
| `BanIfPalIsImpossible` | Trata como trampa un Pal que no puede existir |
| `Disabled` | `true` desactiva estas reglas |

Un servidor nuevo no prohíbe ningún Pal. Un archivo de una versión anterior conserva lo que prohíbe.
