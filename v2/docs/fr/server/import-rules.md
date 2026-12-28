# Règles d'importation

Ces règles disent quels Pals les joueurs peuvent apporter sur votre serveur depuis la Boîte à Pals globale, et quelle puissance ils peuvent avoir.

| Fichier dans `PalDefender/Pals/ImportRules` | À quoi elle sert |
| --- | --- |
| `Default.json` | Les règles pour tous les Pals |
| `Anubis.json` | Les règles pour un seul Pal. Le nom du fichier est l'[identifiant du Pal](https://paldeck.cc/pals). |
| `ExampleDefault.json`, `ExampleOverride.json` | Des exemples. PalDefender ne les lit pas. |

## Un exemple {#example}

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

Ici, tous les Pals sauf Jetragon peuvent entrer. Ce qui est trop puissant est abaissé, et deux compétences passives sont retirées.

## Tous les champs {#fields}

| Champ | Ce qu'il fait |
| --- | --- |
| `PalSelectionMode` | `AllowAllExceptBanned` autorise tout sauf `BannedPalIDs`. `AllowOnlyListed` n'autorise que `AllowedPalIDs`. Seulement dans `Default.json`. |
| `AllowedPalIDs`, `BannedPalIDs` | Les listes correspondantes. Seulement dans `Default.json`. |
| `MaxValueLimitAction` | Ce qui arrive à un Pal au-dessus des limites : `BlockImport` le refuse, `ClampToMaxValues` l'abaisse. |
| `MaxLevel`, `MaxRank`, `PalSouls`, `IVs` | Les limites, 255 au plus |
| `DisallowedPassives` | Les compétences passives dont vous ne voulez pas |
| `DisallowedPassivesAction` | `BlockImport` refuse le Pal, `RemoveFromPal` retire les compétences passives. |
| `ConditionMode` | Avec `RequirePalCaptureCount`, un joueur ne peut apporter un Pal qu'après en avoir capturé assez de la même espèce. `None` n'exige rien. |
| `RequiredCaptureCount` | Combien il en faut |
| `AllowGenderNone` | Si les Pals sans sexe peuvent entrer |
| `BanIfPalIsImpossible` | Traite comme une triche un Pal qui ne peut pas exister |
| `Disabled` | `true` désactive ces règles |

Un nouveau serveur n'interdit aucun Pal. Un fichier d'une version plus ancienne garde ses interdictions.
