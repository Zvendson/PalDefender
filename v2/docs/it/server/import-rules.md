# Regole di importazione

Queste regole dicono quali Pal i giocatori possono portare sul tuo server dal Box per Pal globale, e quanto possono essere forti.

| File in `PalDefender/Pals/ImportRules` | A cosa serve |
| --- | --- |
| `Default.json` | Le regole per tutti i Pal |
| `Anubis.json` | Regole per un solo Pal. Il nome del file è l'[id del Pal](https://paldeck.cc/pals). |
| `ExampleDefault.json`, `ExampleOverride.json` | Esempi. PalDefender non li legge. |

## Un esempio {#example}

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

Qui può entrare tutto tranne Jetragon. Ciò che è troppo forte viene abbassato, e due abilità passive vengono tolte.

## Tutti i campi {#fields}

| Campo | Cosa fa |
| --- | --- |
| `PalSelectionMode` | `AllowAllExceptBanned` consente tutti tranne `BannedPalIDs`. `AllowOnlyListed` consente solo `AllowedPalIDs`. Solo in `Default.json`. |
| `AllowedPalIDs`, `BannedPalIDs` | Gli elenchi corrispondenti. Solo in `Default.json`. |
| `MaxValueLimitAction` | Cosa succede a un Pal oltre i limiti: `BlockImport` lo rifiuta, `ClampToMaxValues` lo abbassa. |
| `MaxLevel`, `MaxRank`, `PalSouls`, `IVs` | I limiti, 255 al massimo |
| `DisallowedPassives` | Le abilità passive che non vuoi |
| `DisallowedPassivesAction` | `BlockImport` rifiuta il Pal, `RemoveFromPal` gli toglie le abilità passive. |
| `ConditionMode` | `RequirePalCaptureCount` consente a un giocatore di portare un Pal solo dopo averne catturati abbastanza della stessa specie. `None` non richiede nulla. |
| `RequiredCaptureCount` | Quanti ne servono |
| `AllowGenderNone` | Se possono entrare i Pal senza genere |
| `BanIfPalIsImpossible` | Tratta come trucco un Pal che non può esistere |
| `Disabled` | `true` disattiva queste regole |

Un server nuovo non vieta nessun Pal. Un file di una versione precedente mantiene i suoi divieti.
