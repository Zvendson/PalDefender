# Pal templates

A template describes one Pal in a file: its species, level, skills, passives and more. Use it to give it, to spawn it, to put it into an egg, or as the boss of a [summon](summons.md).

!!! tip "Easier than by hand"
    [paldeck.cc/creator](https://paldeck.cc/creator) makes these files for you. In the window, the dialog *Give a Pal* does the same without any file.

## How to use it {#use}

1. Save the file in `PalDefender/Pals/Templates`, for example as `ArenaAnubis.json`. Folders in it work too.
2. Try it out: `/givemepal_j ArenaAnubis`
3. Use it: `/givepal_j`, `/spawnpal_j`, `/giveegg_j`, a summon or the [REST API](../api/index.md).

`/exportpals <player>` saves the Pals of a player as templates, a good start for your own.

## A small example {#example}

```json
{
    "PalID": "Anubis",
    "Nickname": "Arena Anubis",
    "Level": 50,
    "PartnerSkillLevel": 1,
    "HP": 3500,
    "SAN": 100,
    "PalSouls": { "Health": 10, "Attack": 10, "Defense": 10, "CraftSpeed": 0 },
    "IVs": { "Health": 80, "AttackMelee": 80, "AttackShot": 80, "Defense": 80 },
    "ActiveSkills": ["SandTornado", "Unique_Anubis_GroundPunch", "RockLance"],
    "Passives": ["Legend", "CraftSpeed_up3"],
    "ExtraWorkSuitabilities": { "Mining": 2 }
}
```

Only `PalID` is needed. Whatever you leave out gets the default of the game.

## All fields {#fields}

| Field | What it is |
| --- | --- |
| `PalID` | The [id of the Pal](https://paldeck.cc/pals). It often differs from its name. |
| `UniqueNPCID` | The id of an NPC, to spawn one |
| `Nickname` | A name of its own |
| `SkinId` | A skin. `/getskinids` lists them. |
| `Gender` | `Male`, `Female` or `None` |
| `Level`, `Exp` | Level and experience |
| `Shiny` | `true` makes it lucky |
| `PartnerSkillLevel` | Level of the partner skill, at least 1 |
| `CondensedPals` | How many Pals were condensed into it |
| `FriendshipPoints` | Its trust |
| `HP`, `SP`, `MP`, `Shield` | Health, stamina, mana and shield. `HP` is also the most health of a spawned Pal. |
| `Hunger`, `MaxHunger`, `SAN` | Food and sanity |
| `CraftSpeed`, `Support` | Work speed and support |
| `PalSouls` | Souls: `Health`, `Attack`, `Defense`, `CraftSpeed` |
| `IVs` | Talents: `Health`, `AttackMelee`, `AttackShot`, `Defense` |
| `ActiveSkills` | The [skills](https://paldeck.cc/skills) it uses |
| `LearntSkills` | More skills it knows |
| `Passives` | Its [passives](https://paldeck.cc/passives), four in the normal game |
| `ExtraWorkSuitabilities` | More work levels, such as `"Mining": 2` |
| `DisableWorkPreferences` | A list of work it does not do |
| `PhysicalHealth` | `Healthful`, `MinorInjury`, `Severe`, `Dying` |
| `WorkerSick` | `None`, `Cold`, `Sprain`, `Bulimia`, `GastricUlcer`, `Fracture`, `Weakness`, `DepressionSprain`, `DisturbingElement` |

The kinds of work are `EmitFlame`, `Watering`, `Seeding`, `GenerateElectricity`, `Handcraft`, `Collection`, `Deforest`, `Mining`, `OilExtraction`, `ProductMedicine`, `Cool`, `Transport`, `MonsterFarm`.

## It does not work? {#help}

- The file must be valid JSON: no comments, no comma after the last entry.
- Check the ids letter by letter.
- The log says what is wrong with the file.
