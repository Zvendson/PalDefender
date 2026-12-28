# Invocations

Une invocation est un boss avec un lieu, des pouvoirs spéciaux et des récompenses. PalDefender compte les dégâts de chacun et donne aux meilleurs combattants ce que vous leur promettez.

![Une invocation à partir d'un fichier](../../assets/client/summon.mp4)

## En trois étapes {#steps}

1. Créez un [modèle](pal-templates.md) pour le boss dans `PalDefender/Pals/Templates`.
2. Enregistrez l'invocation dans `PalDefender/Pals/Summons`, par exemple sous le nom `ArenaBoss.json`.
3. Lancez-la avec `/summon ArenaBoss`, sur la page *Créatif > Invocations* de la fenêtre, ou par un [événement](events.md).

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

`/getpos` montre les coordonnées de l'endroit où vous vous trouvez.

## Le boss {#boss}

| Champ | Par défaut | Ce qu'il fait |
| --- | --- | --- |
| `PalTemplate` | obligatoire | Le modèle du boss. Son `HP` est la santé du boss. |
| `X`, `Y`, `Z` | obligatoire | Où il apparaît |
| `BossBattleName` | le Pal | Son nom dans les messages, le journal et Discord |
| `Uncapturable` | `false` | Personne ne peut le capturer. |
| `CapturableAtHealthPercent` | `15` | Il ne peut être capturé qu'à cette part de sa santé ou en dessous. |
| `DisableAI` | `false` | Il reste immobile. |
| `SpawnScale` | `1` | Sa taille |
| `DamageTakenMultiplier` | `1` | Combien de dégâts il subit. `0.5` correspond à la moitié. |
| `DamageDealtMultiplier` | `1` | Combien de dégâts il inflige |
| `DisableStatuses` | aucun | Les effets qui n'agissent pas sur lui, comme `Poison`, `Burn`, `Freeze`, `Electrical`, `Stun`, `Sleep` |
| `DisableDamageMeter` | `false` | Ne compte pas les dégâts. `Default` va alors à tous les joueurs en ligne. |
| `Rewards` | aucun | Ce que reçoivent les joueurs |

## Récompenses {#rewards}

Quand le boss est mort ou capturé, chaque joueur qui a infligé des dégâts obtient un rang au classement. PalDefender cherche la récompense de ce rang, par exemple `"1"`, sinon il prend `"Default"`. Un joueur déjà parti à ce moment-là ne reçoit rien.

![Un combat de boss commence](../../assets/client/boss-battle.mp4)

Une entrée donne exactement une chose :

| Entrée | Exemple |
| --- | --- |
| Objet | `{ "ItemID": "Money", "Count": 5000 }` |
| Œuf | `{ "EggID": "PalEgg_Dark_05", "PalTemplate": "RaidReward", "Level": 50 }` |
| Expérience | `{ "EXP": 15000 }` |
| Points Technologiques | `{ "TechnologyPoints": 2 }` |
| Points Technologiques Antiques | `{ "AncientTechnologyPoints": 1 }` |

- À la place d'un nombre, une plage fonctionne aussi : `{ "Min": 100, "Max": 250 }`.
- `"Chance": 30` donne l'entrée dans 30 cas sur 100, avec un tirage pour chaque joueur.

## Du butin au hasard {#pools}

`Drops` tire chaque entrée séparément. Avec `Pools`, une récompense peut aussi choisir dans un groupe :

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

| `Mode` | Ce que cela donne |
| --- | --- |
| `OneOf` | Une seule entrée. `Weight` indique la probabilité de chacune : 5 sort cinq fois plus souvent que 1. |
| `Pick` | Un nombre d'entrées égal à `Rolls`, selon `Weight`. Avec `"Unique": false`, une entrée peut sortir plus d'une fois. |
| `All` | Toutes les entrées |
| `Independent` | Chaque entrée selon sa propre `Chance` |

La `Chance` du groupe indique à quelle fréquence il donne quelque chose. Sans elle, toujours. Une entrée peut aussi avoir son propre `Unique`, par exemple pour de l'argent qui peut sortir deux fois dans un groupe où rien d'autre ne le peut.

## La vérifier {#check}

- Essayez d'abord le modèle : `/givemepal_j ArenaAnubis`
- Le journal nomme les erreurs, et aussi les champs qui n'ont aucun effet là où ils se trouvent, comme `Weight` dans `Drops`.
- `HealthMultiplier` et `HPMultiplier` n'existent plus. Définissez `HP` dans le modèle.
- Le boss est battu trop vite ? Augmentez d'abord `HP`, puis baissez `DamageTakenMultiplier`.
