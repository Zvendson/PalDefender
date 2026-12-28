# Settings

All settings are in `PalDefender/Config.json`. PalDefender makes the file at its first start and adds new settings with their default after an update. It never changes a value you set.

- **In the game**: *Server settings* in the window. A change works at once.
- **In the file**: save it, then write `/reloadcfg` in the chat or over RCON. The server may keep running.

![The settings in the window](../../assets/client/server-settings.png)

!!! note "The signs in the tables"
    :material-key: Only the owner may change it at first. :material-restart: It needs a restart of the server.

If PalDefender cannot read the file, for example because a comma is missing, it says so in the log, keeps the settings from before and does not touch the file. Correct it and write `/reloadcfg`. JSON knows no comments and no comma after the last entry.

## Punishments and warnings {#punishments}

| Setting | Default | What it does |
| --- | --- | --- |
| `shouldWarnCheaters` | `true` | Tells players in the chat that they were caught cheating. |
| `shouldWarnCheatersReason` | `false` | Also tells them what they were caught with. |
| `shouldKickCheaters` | `true` | Kicks players who are caught cheating. |
| `shouldBanCheaters` | `false` | Bans players who are caught cheating. |
| `shouldIPBanCheaters` | `false` | Bans the IP address of players who are caught cheating. Others behind the same address are banned with them. |
| `allowPlayerReports` | `true` | Lets players report others to the admins with /report in the chat. |
| `warningsUntilKick` | `0` | From this many warnings by admins on, each new one also kicks the player. 0 for never. |
| `warningsUntilBan` | `0` | From this many warnings by admins on, each new one also bans the player. 0 for never. |
| `warningBanMinutes` | `0` | How long a ban for too many warnings lasts, in minutes. 0 for good. |

## Cheat checks {#checks}

| Setting | Default | What it does |
| --- | --- | --- |
| `itemSpawnDetectionEnabled` | `true` | Catches players who make items out of nothing. |
| `itemDupeDetectionEnabled` | `true` | Blocks moving or buying a negative number of items, which copies them. |
| `inventoryProtectionEnabled` | `true` | Stops players from taking or destroying items of other players. |
| `containerAccessDetectionEnabled` | `true` | Catches players who reach into containers that are not theirs. |
| `fleaMarketDetectionEnabled` | `true` | Catches cheats at the flea market. |
| `fishingDetectionEnabled` | `true` | Blocks catching fish without fishing for them, and using up the bait of others. |
| `palAccessDetectionEnabled` | `true` | Blocks taking, moving, freeing or selling the Pals of other players. |
| `impersonationDetectionEnabled` | `true` | Blocks requests in the name of another player, and naming a guild master without being the guild master. |
| `malformedRequestDetectionEnabled` | `true` | Blocks requests with values that can crash the server. |
| `rewardDetectionEnabled` | `true` | Blocks taking rewards for emotes that no NPC gives, and ordering fish without paying. |
| `attackSkillDetectionEnabled` | `true` | Blocks giving Pals attack skills they have not learned, or more than fit. |
| `baseCampDupeDetectionEnabled` | `true` | Blocks building at the very edge of a base, which copies items. |
| `flyDetectionEnabled` | `true` | Catches players who fly without a Pal to fly on. |
| `interactionDistanceDetectionEnabled` | `true` | Catches players who pick up or use things that are too far away. |
| `lockedRecipeDetectionEnabled` | `true` | Blocks crafting of what a player has not unlocked yet. |
| `workbenchRecipeDetectionEnabled` | `true` | Blocks recipes at a workbench that does not have them. |
| `techPointDetectionEnabled` | `true` | Blocks unlocking technologies without enough points. |
| `palSphereDetectionEnabled` | `true` | Catches players who throw Pal Spheres they do not have. |
| `illegalSphereDetectionEnabled` | `true` | Catches players who use Pal Spheres that nobody can get in the game. |
| `palStatsDetectionEnabled` | `true` | Catches players who raise the stats of a Pal in ways the game does not allow. |
| `punishIllegalPalStats` | `true` | Also punishes them. Off only writes it to the log. |
| `surgeryDetectionEnabled` | `true` | Blocks surgery on Pals without talking to the doctor. |
| `punishSurgeryExploit` | `true` | Also punishes players who try surgery without the doctor. Off only writes it to the log. |
| `debugFunctionDetectionEnabled` | `true` | Catches players who use the game's functions for developers. |
| `forgedDamageDetectionEnabled` | `true` | Catches damage and kills that a player only claims. |
| `pvpDetectionEnabled` | `true` | Catches damage to other players and their Pals while the server does not allow it. |
| `liftDetectionEnabled` | `true` | Stops players from lifting other players and their Pals. |
| `dismantleDetectionEnabled` | `true` | Stops players from taking down the buildings of others. |
| `renameDetectionEnabled` | `true` | Stops players from renaming other players. |
| `doubleLoginDetectionEnabled` | `true` | Refuses to let an account join that is on the server already. |

## Stamina, damage and ammo {#stamina}

| Setting | Default | What it does |
| --- | --- | --- |
| `staminaCheatDetectionEnabled` | `true` | Catches players whose stamina never goes down. |
| `staminaCheatDetectionThresholdSeconds` | `5` | For how many seconds that must go on before it counts as a cheat. |
| `damageCheatDetectionEnabled` | `true` | Catches players who deal more damage than they can. |
| `damageCheatDetectionTolerancePercent` | `25` | How much more than possible is still let through, in percent. |
| `damageCheatDetectionWeaponBasePowerMultiplier` | `3` | How many times the power of the weapon a hit may have. |
| `ammoCheatDetectionEnabled` | `true` | Catches weapons with impossible ammo. |

## Picking up from afar {#picking-up}

| Setting | Default | What it does |
| --- | --- | --- |
| `antiVacuumEnabled` | `true` | Stops players from picking things up from far away. |
| `antiVacuumMaxPickupDistance` | `800` | How far away something may be to pick it up. 100 is one meter. |
| `antiVacuumBlockAutoPickup` | `true` | Checks items on the ground. |
| `antiVacuumBlockRelicObtain` | `true` | Checks effigies in the world. |
| `antiVacuumBlockNoteObtain` | `true` | Checks notes in the world. |
| `antiVacuumBlockEggPickup` | `true` | Blocks picking up eggs automatically. |
| `antiVacuumShowBlockMessage` | `true` | Tells the player that they were too far away. |
| `antiVacuumBlockMessage` | a text | What they read when they are too far away. |

## Who may join {#joining}

| Setting | Default | What it does |
| --- | --- | --- |
| `useWhitelist` :material-key: | `false` | Only lets players join who are on the whitelist. |
| `whitelistMessage` | a text | What players read who are not on the whitelist. |
| `bannedNames` :material-key: | `anquan666`, `Goldberg` | Refuses to let players join whose name has one of these texts in it. Capital letters matter. |
| `uniquePlayerNames` | `true` | Keeps two players from having the same name, in any case. Whoever joins with one that is taken gets a number behind it. |
| `reservedNames` | [a list](moderation.md#names) | Names no player may have, in any case; * stands for anything. Whoever joins with one is called Player and a number. Nobody can have PalDefender's own name, also without this list. |

## Chat and texts {#texts}

| Setting | Default | What it does |
| --- | --- | --- |
| `language` | `en` | The language PalDefender speaks in the chat and to players. Log files stay in English. |
| `chatSenderName` | `PalDefender` | The name PalDefender writes under in the chat. The game shows SYSTEM in blue and any other name in white, and long messages come in several parts under another name. |
| `MOTD` | three lines | What players read in the chat when they join, line by line. {PlayerName} and {ServerName} are filled in. |
| `bannedChatWords` | `mmoexp`, `mm0exp` | Holds back chat messages that have one of these words in them. Admins of the game may write them. |
| `allowWhispers` | `true` | Lets players write to each other alone with /w and answer with /r. Admins can read it in the history. |
| `hideChatFromOthers` | `true` | Sends guild chat, chat for players nearby and private messages only to the players who may read them. Without it, every player's game gets them all and only hides them. |
| `chatBypassWait` | `true` | Lets players write as fast as they like. Off keeps the pause the game makes. |
| `chatMessageMaxLen` | `128` | How long a line in the chat may be. PalDefender cuts longer ones of its own into several, and does not take longer commands. |

## Announcements in the chat {#announcements}

| Setting | Default | What it does |
| --- | --- | --- |
| `announceConnections` | `false` | Says in the chat who joins and leaves. |
| `announceAdminConnections` | `false` | Says it of admins too. |
| `announcePunishments` | `false` | Says in the chat who was kicked or banned for cheating. |
| `announcePlayerDeaths` | `false` | Says in the chat who died, and how. |
| `announceOpenOilrigBoxes` | `false` | Says in the chat who opened the last chest of an oil rig. |
| `announceHelicopterKills` | `false` | Says in the chat who shot down the helicopter of an oil rig. |
| `announcePlayerSummons` | `false` | Says in the chat which raid bosses players summon. |
| `announceAdminSummons` | `false` | Says in the chat which Pals admins spawn, and where. |
| `announceAdminSummonsKill` | `true` | Says in the chat who killed a Pal that an admin spawned. |

## Rules of the game {#rules}

| Setting | Default | What it does |
| --- | --- | --- |
| `blockEmergencyRespawn` | `true` | Turns off the emergency respawn in the game's menu. |
| `palStatsMaxRank` | `-1` | How far players may raise the stats of a Pal. 0 for not at all, -1 for as far as the game allows. |
| `bannedBaseWorkers` | `KingWhale`, `BOSS_KingWhale`, `BOSS_KingWhale_otomo` | The ids of Pals that cannot work at a base. Variants, such as alphas, need an entry of their own. |
| `oilrigChestLockSeconds` | `300` | For how many seconds only the guild that shot down the helicopter may open the last chest of a large oil rig. 0 for no lock. |
| `droppedPalPickupRange` | `99999` | How far away a Pal that was dropped may be to pick it up. 100 is one meter. |
| `treeHitPauseSeconds` | `0.1` | How many seconds have to pass between two hits on trees. |
| `pvpMaxToBuildingDamage` | `100` | The most damage a hit does to the buildings of others. 0 for none. |

## Player history {#history}

| Setting | Default | What it does |
| --- | --- | --- |
| `keepHistory` :material-key: :material-restart: | `true` | Keeps what players and admins do. |
| `keepHistoryDays` :material-key: :material-restart: | `90` | How many days that is kept; what is older is deleted. 0 for good. |
| `recordPositions` :material-key: | `true` | Keeps where players are, for trails and the heatmap on the map. It needs the history to be on. |
| `keepPositionsDays` :material-key: :material-restart: | `7` | How many days the places of players are kept, but no longer than the rest of the history. 32 players who never rest take 6 MB a day. |
| `shareChatHistory` | `true` | Lets every player with the PalDefender Client read the global chat, not only admins. |
| `shareChatSinceFirstJoin` | `true` | They only read what was written since they first joined. |

## Log files {#logs}

| Setting | Default | What it does |
| --- | --- | --- |
| `logChat` | `true` | Writes the chat to the log. |
| `logPlayerLogins` | `true` | Writes to the log who joins and leaves. |
| `logPlayerDeaths` | `true` | Writes to the log who died, and how. |
| `logPlayerBuildings` | `true` | Writes to the log what players build and take down. |
| `logPlayerSummons` | `true` | Writes to the log which raid bosses players summon. |
| `logPlayerCaptures` | `true` | Writes to the log which Pals players catch. |
| `logCraftings` | `true` | Writes to the log what players craft. |
| `logTechUnlocks` | `true` | Writes to the log which technologies players unlock. |
| `logFleaMarket` | `true` | Writes to the log what is sold and bought at the flea market. |
| `logOpenOilrigBoxes` | `true` | Writes to the log who opens the chests of oil rigs. |
| `logHelicopterKills` | `true` | Writes to the log who shoots down helicopters of oil rigs. |
| `logPlayerDamage` | `false` | Writes the damage players deal to the log. That is a lot. |
| `logSummonDamage` | `true` | Writes every hit on and by a Pal that was spawned to a file of its own. |
| `logAllDamage` | `false` | Writes every hit on anyone to a file of its own. That is a lot on a busy server. |
| `logPlayerIP` | `true` | Writes the IP address of players beside their name. |
| `logPlayerUID` | `false` | Writes the PlayerUId of players beside their name. |
| `savePlayerIPs` | `true` | Keeps the IP addresses of players in Players.json. |
| `logRCON` | `false` | Writes commands that come over RCON to the log. |
| `logNetworking` | `false` | Writes what players' games ask of the server to a file of its own. That is a lot. |
| `logNetworkingToConsole` | `true` | Shows it in the server's console too. |

## Discord webhooks {#webhooks}

| Setting | Default | What it does |
| --- | --- | --- |
| `PalWebhooks.webhookURL_Chat` :material-key: | empty | Where PalDefender posts the chat. |
| `PalWebhooks.webhookURL_GuildChat` :material-key: | empty | Where PalDefender posts the chat of the guilds. |
| `PalWebhooks.webhookURL_Commands` :material-key: | empty | Where PalDefender posts the commands that are used. |
| `PalWebhooks.webhookURL_Deaths` :material-key: | empty | Where PalDefender posts who died. |
| `PalWebhooks.webhookURL_JoinLeave` :material-key: | empty | Where PalDefender posts who joins and leaves. |
| `PalWebhooks.webhookURL_Summons` :material-key: | empty | Where PalDefender posts what is summoned. |
| `PalWebhooks.webhookURL_Oilrig` :material-key: | empty | Where PalDefender posts what happens at oil rigs. |
| `PalWebhooks.webhookURL_AntiCheats` :material-key: | empty | Where PalDefender posts who is caught cheating. |

## Admin commands {#commands}

| Setting | Default | What it does |
| --- | --- | --- |
| `useAdminWhitelist` :material-key: | `true` | Only takes admin commands in the chat from the admin IP addresses. |
| `adminIPs` :material-key: | `127.0.0.1` | The admin IP addresses. |
| `adminAutoLogin` :material-key: | `false` | Makes whoever joins from an admin IP address an admin of the game, without a password. |
| `allowGodmodeOnehit` :material-key: | `false` | Admins in godmode kill with one hit. |
| `preventAdminPasswordInChat` :material-key: | `true` | Holds back chat messages that have the server's admin password in them. |

## Server and RCON {#server}

| Setting | Default | What it does |
| --- | --- | --- |
| `exitServerOnStartupFailure` :material-restart: | `true` | Stops the server when PalDefender cannot start, so that it never runs unprotected. |
| `RCONTimeout` | `31` | After how many seconds without a command an RCON connection is closed. |
| `RCONbase64` | `false` | Takes everything over RCON as Base64 that can be read that way. PalDefender recognizes Base64 also without this, so it is hardly ever needed. |

## The message of the day {#motd}

`MOTD` is a list of lines. PalDefender fills in these words:

`{ServerName}`, `{PlayerName}`, `{Difficulty}`, `{DeathPenalty}`, `{IsPvP}`, `{IsHardcore}`, `{FriendlyFire}`, `{ExpRate}`, `{PalCaptureRate}`, `{PalSpawnNumRate}`, `{EnemyDropItemRate}`, `{PalEggDefaultHatchingTime}`, `{DayTimeSpeedRate}`, `{NightTimeSpeedRate}`, `{PalStomachDecreaceRate}`, `{PalStaminaDecreaceRate}`, `{SupplyDropSpan}`, `{BaseCampMaxNumInGuild}`, `{MaxBuildingLimitNum}`, `{AllowGlobalPalboxExport}`, `{AllowGlobalPalboxImport}`

```json
"MOTD": [
    "Welcome {PlayerName} to {ServerName}!",
    "Experience: x{ExpRate}. Have fun!"
]
```

## Languages {#languages}

`language` takes one of these: `de`, `en`, `es`, `es-MX`, `fr`, `id`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `vi`, `zh-Hans`, `zh-Hant`.

It counts for chat messages, answers to commands, the reasons for kicks and bans, and the REST API. Log files and the console stay in English, and so do the names of items and Pals. PalDefender translates its own default texts, such as `MOTD`, as long as you did not change them.
