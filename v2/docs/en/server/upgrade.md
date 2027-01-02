# From version 1 to 2.0

PalDefender 2.0 takes over your settings, bans, whitelist, templates and import rules from version 1.10. Two things may need your hands: tools that use the REST API, and admins who used cheats.

## Before you update

1. If your version is older than 1.10, start 1.10.2 once. Only that one takes over the oldest settings.
2. Make a copy of the folder `PalDefender`. You need it if you want to go back.
3. Update your tools that use the REST API, see below.

## What moves by itself

The first start reads the old names and saves the new ones:

| Was | Is now |
| --- | --- |
| `disableIllegalItemProtection` | `illegalSphereDetectionEnabled` (the other way round) |
| `dontAnnounceAdminConnections` | `announceAdminConnections` (the other way round) |
| `preventUnsupportedWorkbenchRecipes` | `workbenchRecipeDetectionEnabled` |
| `preventDoctorSurgiExploit` | `surgeryDetectionEnabled` |
| `doActionUponDoctorSurgiExploit` | `punishSurgeryExploit` |
| `doActionUponIllegalPalStats` | `punishIllegalPalStats` |
| `steamidProtection` | `doubleLoginDetectionEnabled` |
| `BannedCampWorker` | `bannedBaseWorkers` |
| `OilrigGoalBoxLocktime` | `oilrigChestLockSeconds` |
| `treeLimiter` | `treeHitPauseSeconds` |
| `bannedTechnologies`, `disableButchering`, `disableRenaming`, `disablePalRenaming` | [Player rules](zones-and-rules.md#player-rules) |
| `allowAdminCheats`, `adminCheats` | The role [Game admin](roles.md#game-admin) |

The settings that start with `antiDupe`, and `pvpMaxToPalDamage` and `pveMaxToPalBanThreshold`, did nothing any more and are gone.

## Admins

Players who log in with `/AdminPassword` have the role `Game admin` now. PalDefender fills it from your old settings, so that they may do what they could before. Anyone who has a role of their own may do only what that role allows.

## REST API

The old addresses are gone. Each has a new one, see [moving from version 1](../api/moving.md). A token with `REST.*` may now do much more than before, so check your tokens.

## Going back

Stop the server, put the old files and your copy of the folder `PalDefender` back, and start it. The [wiki of version 1](https://zvendson.github.io/PalDefender/) stays online.
