# Summons

A summon is a boss with a place, special powers and rewards. PalDefender counts who does how much damage, and gives the best fighters what you promise them.

![A summon from a file](../../assets/client/summon.mp4)

## In three steps {#steps}

1. Make a [template](pal-templates.md) for the boss in `PalDefender/Pals/Templates`.
2. Save the summon in `PalDefender/Pals/Summons`, for example as `ArenaBoss.json`.
3. Start it with `/summon ArenaBoss`, on the page *Creative > Summons* of the window, or by an [event](events.md).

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

`/getpos` shows the coordinates of the place where you stand.

## The boss {#boss}

| Field | Default | What it does |
| --- | --- | --- |
| `PalTemplate` | needed | The template of the boss. Its `HP` is the health of the boss. |
| `X`, `Y`, `Z` | needed | Where it appears |
| `BossBattleName` | the Pal | Its name in messages, the log and Discord |
| `Uncapturable` | `false` | Nobody can catch it. |
| `CapturableAtHealthPercent` | `15` | It can be caught only at this share of its health or less. |
| `DisableAI` | `false` | It stands still. |
| `SpawnScale` | `1` | Its size |
| `DamageTakenMultiplier` | `1` | How much damage it takes. `0.5` is half. |
| `DamageDealtMultiplier` | `1` | How much damage it does |
| `DisableStatuses` | none | Effects that do not work on it, such as `Poison`, `Burn`, `Freeze`, `Electrical`, `Stun`, `Sleep` |
| `DisableDamageMeter` | `false` | Counts no damage. `Default` then goes to everyone online. |
| `Rewards` | none | What the players get |

## Rewards {#rewards}

When the boss is dead or caught, every player who did damage gets a place. PalDefender looks for the reward of that place, such as `"1"`, else it takes `"Default"`. Who has left by then gets nothing.

![A boss battle starts](../../assets/client/boss-battle.mp4)

One entry gives exactly one thing:

| Entry | Example |
| --- | --- |
| Item | `{ "ItemID": "Money", "Count": 5000 }` |
| Egg | `{ "EggID": "PalEgg_Dark_05", "PalTemplate": "RaidReward", "Level": 50 }` |
| Experience | `{ "EXP": 15000 }` |
| Technology points | `{ "TechnologyPoints": 2 }` |
| Ancient technology points | `{ "AncientTechnologyPoints": 1 }` |

- Instead of a number, a range works too: `{ "Min": 100, "Max": 250 }`.
- `"Chance": 30` gives the entry in 30 of 100 cases, rolled for each player.

## Loot by chance {#pools}

`Drops` rolls each entry on its own. With `Pools`, a reward can also pick from a group:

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

| `Mode` | What it gives |
| --- | --- |
| `OneOf` | One entry. `Weight` says how likely each is: 5 comes up five times as often as 1. |
| `Pick` | `Rolls` entries, by `Weight`. With `"Unique": false` one may come up more than once. |
| `All` | Every entry |
| `Independent` | Each entry by its own `Chance` |

`Chance` of the group says how often it gives anything at all. Without it, always. An entry can also have its own `Unique`, for example for money that may come twice in a group where nothing else does.

## Check it {#check}

- Try the template first: `/givemepal_j ArenaAnubis`
- The log names mistakes, and also fields that do nothing where they stand, such as `Weight` in `Drops`.
- `HealthMultiplier` and `HPMultiplier` are gone. Set `HP` in the template.
- Is the boss too quick to beat? Raise `HP` first, then lower `DamageTakenMultiplier`.
