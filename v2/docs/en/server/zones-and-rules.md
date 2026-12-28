# Zones and player rules

A **zone** is a part of the map with rules of its own. A **player rule** forbids players certain things, everywhere or in some zones. The easiest way to make both is the window. The files are for those who like to edit by hand.

## Zones {#zones}

![A zone and its rules](../../assets/client/zones.png)

| Rule | What it does |
| --- | --- |
| *Nobody can build* | What stands there already stays. |
| *Protect the buildings of others* | Players cannot damage the buildings of other guilds. |
| PvP | As on the rest of the server, forbidden here, or allowed only here. It matters only on a server with PvP on. |
| Who may enter | Nobody, or only players of certain levels. Others are warned, and then lose health or are teleported out. |
| Messages | What players read when they enter and leave. |

How to draw one is on the page about the [map](../client/map.md#zones). A server has 100 zones at most. Players in dungeons and arena fights are left out.

Some ideas:

- **A safe spawn**: nobody can build, PvP forbidden.
- **An arena**: PvP only here.
- **A place for beginners**: only up to level 20.
- **A closed event area**: closed until you turn the zone off.

??? note "The file Zones.json"
    PalDefender reads it again within a few seconds after a change. Coordinates are those of the game's map. An area with corners has `"Corners": [[x, y], [x, y], [x, y]]` instead of `Center` and `Radius`.

    ```json
    {
      "Zones": [
        {
          "Zone": 1,
          "Name": "Spawn",
          "Enabled": true,
          "Color": 0,
          "Center": [120, -340],
          "Radius": 60,
          "Rules": {
            "NoBuilding": true,
            "NoRaiding": false,
            "Pvp": "Forbidden",
            "Closed": false,
            "MinLevel": 0,
            "MaxLevel": 20,
            "Penalty": "Damage",
            "Percent": 5,
            "EverySeconds": 2,
            "GraceSeconds": 5,
            "EnterText": "Welcome!",
            "LeaveText": ""
          }
        }
      ]
    }
    ```

    - `Pvp` is `AsServer`, `Forbidden` or `OnlyHere`.
    - `Penalty` is `Damage` (takes `Percent` of the health every `EverySeconds`), `SendOut` (teleports them out) or `Warn`. It starts after `GraceSeconds`.

## Player rules {#player-rules}

![A rule about weapons](../../assets/client/player-rules.png)

A rule forbids one of these:

| What | Good to know |
| --- | --- |
| Building | What players built before stays. |
| Learning technologies | If you want, players also lose what they learned before. They do not get it back when the rule goes. |
| Fighting with weapons | The weapon can still be fired, but does no damage. |
| Butchering Pals | |
| Changing their own name | |
| Renaming Pals | |

For the first three you pick the things from a list, or forbid everything. A rule can hold only in some zones, except for technologies and names. It can also leave out roles: make a role without any permission, only to let some players do more than others.

??? note "The file PlayerRules.json"
    ```json
    {
      "Rules": [
        {
          "Rule": 1,
          "Name": "No rockets at the market",
          "Enabled": true,
          "Forbids": "Attack",
          "Everything": false,
          "Things": ["Launcher*", "SkyGrenadeLauncher*"],
          "Zones": [1],
          "ExceptRoles": ["Sheriff"]
        }
      ]
    }
    ```

    - `Forbids` is `Build`, `Learn`, `Attack`, `Butcher`, `Rename` or `RenamePals`.
    - `Things` are ids, and `*` stands for any letters. A weapon has an id for each of its qualities.
    - `Zones` are the numbers of the zones. Empty means everywhere.
    - `"AlsoLearned": true` also takes technologies away that players learned before. Such a rule has to name its technologies.

## Rules and admins {#bypass}

The rules hold for admins too. With `Zones.Bypass` or `Rules.Bypass`, an admin turns them off for themselves with `/bypass` in the chat, and on again the same way. After joining again, the rules hold for them once more.
