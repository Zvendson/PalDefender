# Commands

Write commands in the game's chat, or send them over [RCON](rcon.md) without the slash.

- `<this>` is needed, `[this]` can be left out.
- **Player** means a UserId such as `steam_76561190000000000` or `gdk_2535400000000000`, or a PlayerUId. `/iwantplayerlist` shows them in the game's player list, and so does a profile in the window.
- **RCON** says whether a command works there too. RCON has no character in the game, so it always needs a place or a player.
- **Permission** is what a [role](roles.md) needs for the command.

!!! tip "Where do I find the ids?"
    [paldeck.cc](https://paldeck.cc/) lists the ids of [items](https://paldeck.cc/items), [Pals](https://paldeck.cc/pals), [technologies](https://paldeck.cc/technology), [buildings](https://paldeck.cc/buildings), [passives](https://paldeck.cc/passives) and [skills](https://paldeck.cc/skills). In the window you pick everything by its name.

![Answers of PalDefender in the chat](../../assets/server/chat.png)

## For every player {#players}

| Command | What it does |
| --- | --- |
| `/w <player> <message>`, `/whisper` | Writes to one player alone. The name works here too. |
| `/r <message>`, `/reply` | Answers the last one who wrote to you. |
| `/report <player> <reason>` | Reports a player to the admins. |
| `/setlogin <password>` | For players with a role: chooses the password. |
| `/login <password>` | For players with a role: logs in. |
| `/adminlogin <password>` | Logs in with the admin password of the server, like `/AdminPassword`. |

## Moderation {#moderation}

| Command | What it does | RCON | Permission |
| --- | --- | :-: | --- |
| `/kick <player> [reason]` | Kicks a player. | ✓ | `Players.Kick` |
| `/ban <player> [reason]` | Bans a player for good. | ✓ | `Players.Ban` |
| `/tempban <player> <length> [reason]` | Bans for a time, such as `30m`, `12h`, `7d` or `2w`. | ✓ | `Players.Ban` |
| `/ipban <player> [reason]` | Bans the IP address of a player who is online. | ✓ | `Players.Ban` |
| `/banip <address>` | Bans an IP address. | ✓ | `Players.Ban` |
| `/unban <player> [reason]` | Lifts a ban. | ✓ | `Players.Unban` |
| `/unbanip <address>` | Lifts the ban of an IP address. | ✓ | `Players.Unban` |
| `/getip <player>` | Shows the IP address of a player. | ✓ | `Players.ViewIdentity` |
| `/whitelist_add <player>` | Puts a player on the whitelist. | ✓ | `Whitelist.Add` |
| `/whitelist_remove <player>` | Takes a player off the whitelist. | ✓ | `Whitelist.Remove` |
| `/whitelist_get` | Shows the whitelist. | ✓ | `Whitelist.View` |
| `/spectate` | Turns the game's spectator mode on. | | `Commands.UseOthers` |
| `/imcheater` | Tries out on yourself what happens to cheaters. | | `Commands.UseOthers` |

## Players {#characters}

| Command | What it does | RCON | Permission |
| --- | --- | :-: | --- |
| `/tp …` | Teleports, see [below](#tp). | ✓ | `Players.TeleportTo`, `Players.Bring`, `Map.TeleportToPoint` |
| `/getpos [player]` | Shows where you or a player stand. | ✓ | `Map.View` |
| `/hurt <player> <amount> [attacker]` | Takes health: points such as `50`, or a share such as `25%`. | ✓ | `Players.Hurt` |
| `/kill <player> [attacker]` | Kills a player. | ✓ | `Players.Kill` |
| `/give_exp <player> <amount>` | Gives experience. | ✓ | `Players.GiveExp` |
| `/givestats <player> [amount]` | Gives unused status points. A negative number takes them away. | ✓ | `Players.ChangeStatusPoints` |
| `/givetechpoints <player> [amount]` | Gives technology points. | ✓ | `Players.ChangeTechnologyPoints` |
| `/givebosstechpoints <player> [amount]` | Gives ancient technology points. | ✓ | `Players.ChangeAncientPoints` |
| `/learntech <player> <technology>` | Teaches a technology, or `all` of them. | ✓ | `Players.LearnTechnology` |
| `/unlearntech <player> <technology>` | Takes a technology away, or `all` of them. | ✓ | `Players.ForgetTechnology` |
| `/renameplayer <player> <name>` | Gives a player another name. | ✓ | `Commands.UseOthers` |
| `/setguildleader <player>` | Makes a player the master of their guild. | ✓ | `Guilds.SetRank` |

These do the same for yourself and need no player: `/giveme_exp`, `/givemestats`, `/givemetechpoints`, `/givemebosstechpoints`.

## Items {#items}

| Command | What it does | RCON | Permission |
| --- | --- | :-: | --- |
| `/give <player> <item> [amount]` | Gives an item. | ✓ | `Players.GiveItem` |
| `/giveitems <player> <item>[:<amount>] …` | Gives several items, such as `Wood:50 Stone:20`. | ✓ | `Players.GiveItem` |
| `/giveme <item> [amount]` | Gives yourself an item. | | `Players.GiveItem` |
| `/delitem <player> <item> [amount]` | Deletes an item. `all` deletes every one. | ✓ | `Players.DeleteItem` |
| `/delitems <player> <item>[:<amount>] …` | Deletes several items. | ✓ | `Players.DeleteItem` |
| `/clearinv <player> <container> …` | Empties `items`, `keyitems`, `armor`, `weapons`, `food`, `dropslot` or `all`. | ✓ | `Players.DeleteItem` |
| `/give_relic <player> <type> [amount]` | Gives effigies of a [type](#relics). | ✓ | `Players.SetRelic` |
| `/giveme_relic <type> [amount]` | Gives yourself effigies. | | `Players.SetRelic` |

## Pals {#pals}

| Command | What it does | RCON | Permission |
| --- | --- | :-: | --- |
| `/givepal <player> <Pal> [level]` | Gives a Pal. | ✓ | `Players.GivePal` |
| `/givemepal <Pal> [level]` | Gives yourself a Pal. | | `Players.GivePal` |
| `/givepal_j <player> <template>` | Gives a Pal from a [template](pal-templates.md). | ✓ | `Players.GivePal` |
| `/givemepal_j <template>` | Gives yourself a Pal from a template. | | `Players.GivePal` |
| `/giveegg <player> <egg> <Pal> [level]` | Gives an [egg](#eggs) with that Pal in it. | ✓ | `Players.GiveEgg` |
| `/givemeegg <egg> <Pal> [level]` | Gives yourself such an egg. | | `Players.GiveEgg` |
| `/giveegg_j <player> <egg> <template> [level]` | Gives an egg with a Pal from a template. | ✓ | `Players.GiveEgg` |
| `/givemeegg_j <egg> <template> [level]` | Gives yourself such an egg. | | `Players.GiveEgg` |
| `/jetragon`, `/catwaifu` | Gives yourself a very strong Jetragon, or a Pal that makes your character stronger. | | `Players.GivePal` |
| `/exportpals [player]` | Saves all Pals of a player as templates. | ✓ | `Commands.UseOthers` |
| `/deletepals <player> [filter]` | Deletes Pals, see [below](#deletepals). | ✓ | `Players.DeletePal` |

## Spawning {#spawning}

| Command | What it does | RCON | Permission |
| --- | --- | :-: | --- |
| `/spawnpal <Pal> [X Y Z] [level]` | Spawns a Pal near you or at a place. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex <Pal> [X Y Z] [level]` | The same, and counts who does how much damage. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_j <template> [X Y Z]` | Spawns a Pal from a [template](pal-templates.md). | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex_j <template> [X Y Z]` | The same, and counts the damage. | ✓ | `Creative.SpawnPal` |
| `/spawnnpc <NPC> [X Y Z] [level]` | Spawns an NPC. | ✓ | `Creative.SpawnNpc` |
| `/summon <file>` | Runs a [summon](summons.md) with its rewards. | ✓ | `Creative.Summon` |
| `/resetoilrig <rig> [part]` | Resets oil rigs, see [below](#resetoilrig). | | `Creative.ResetOilrig` |

## Bases {#bases}

| Command | What it does | RCON | Permission |
| --- | --- | :-: | --- |
| `/getnearestbase [X Y Z]` | Says whose base is the nearest. | ✓ | `Bases.View` |
| `/gotonearestbase [X Y Z]` | Teleports you to it. | | `Map.TeleportToBase` |
| `/killnearestbase [X Y Z]` | Destroys it. PalDefender stores it first. | ✓ | `Bases.DestroyBase` |
| `/storebase [meters] [X Y]` | [Stores](bases.md) the nearest base. | ✓ | `Bases.Store` |
| `/storedbases` | Lists the 10 newest stored bases. | ✓ | `Bases.ViewStored` |
| `/putbackbase <number or last> [force]` | Puts a stored base back. | ✓ | `Bases.PutBack` |
| `/placebase <number or last> [degrees] [items] [force]` | Puts up a copy where you stand, for your guild. | | `Bases.PlaceCopy` |
| `/findbases …` | Finds bases nobody uses, see [below](#findbases). | ✓ | `Commands.UseOthers` |
| `/exportguilds` | Writes all guilds to `PalDefender/guildexport.json`. | ✓ | `Commands.UseOthers` |

## Server {#server}

| Command | What it does | RCON | Permission |
| --- | --- | :-: | --- |
| `/version` | Shows the versions of the game and PalDefender. | ✓ | `Server.View` |
| `/reloadcfg` | Reads the settings, the whitelist and the bans again. | ✓ | `Commands.UseOthers` |
| `/pgbroadcast <message>` | Writes to everyone in the chat. | ✓ | `Messages.Broadcast` |
| `/alert <message>` | Shows a large notice to everyone. | ✓ | `Messages.Alert` |
| `/send <type> <player> <message>` | Writes to one player: `msg`, `log`, `ilog`, `vilog` or `alert`. | ✓ | `Messages.SendToPlayer` |
| `/settime <hour>` | Sets the time: `0` to `23`, `day` or `night`. | ✓ | `Commands.UseOthers` |
| `/togglepvp` | Turns PvP on or off until the server restarts. | | `Commands.UseOthers` |
| `/setting …` | Reads and changes settings of the running game, see [below](#setting). | ✓ | `Commands.UseOthers` |
| `/setadmin <player>` | Makes a player an admin of the game, or takes it back. It ends when they leave. | ✓ | `Commands.UseOthers` |
| `/addadminip <address>` | Adds an address to `adminIPs`. | ✓ | `Commands.UseOthers` |
| `/iwantplayerlist` | Shows the ids of all players in the game's menu. | ✓ | `Commands.UseOthers` |
| `/gettechids`, `/getskinids` | Lists the ids of technologies or skins. | ✓ | `Commands.UseOthers` |
| `/getrconcmds` | Lists the commands for RCON. | only | |

![An alert](../../assets/server/alert.webp)

## Yourself {#self}

| Command | What it does | Permission |
| --- | --- | --- |
| `/godmode [on or off]` | Nothing hurts you, and you need no food. | `Cheats.GodMode` |
| `/admingun`, `/agun` | Gives a gun that destroys whatever it hits. It goes when you die or leave. Crouch while you shoot a chest to delete what is in it as well. | `Commands.UseOthers` |
| `/bypass [on or off]` | Turns the [rules of zones and player rules](zones-and-rules.md#bypass) off for you. | `Zones.Bypass`, `Rules.Bypass` |
| `/adminlogout` | Ends your admin rights. | |

## More about some commands

### /tp {#tp}

| Command | Who goes where |
| --- | --- |
| `/tp <player>` | You, to the player |
| `/tp <player> <player>` | The first player, to the second |
| `/tp <X> <Y> [Z]` | You, to that place on the map |
| `/tp <player> <X> <Y> [Z]` | The player, to that place |
| `/tp home` | You, to the nearest base of your guild |
| `/tp oilrig`, `/tp oilrig:Lv60` | You, to an oil rig: `Lv30`, `Lv55` or `Lv60` |

Without `Z`, PalDefender looks for the ground.

### /deletepals {#deletepals}

!!! danger "Without a filter, all Pals of the player are deleted"
    A filter that PalDefender does not understand deletes nothing.

| Filter | Example |
| --- | --- |
| `ID` | `ID Anubis, PinkLizard` |
| `Nick` | `Nick Fluffy` |
| `Gender` | `Gender male` |
| `Level`, `Rank` | `Level>10`, `Rank<=3`, `Level!=50` |
| `Lucky` | `Lucky true` |
| `Passives` | `Passives CraftSpeed_up1,Rare` |
| `Limit` | `Limit 3` deletes three at most |

```text
/deletepals steam_76561190000000000 ID Anubis Level<20 Limit 3
```

### /resetoilrig {#resetoilrig}

`<rig>` is `lv30`, `lv55`, `lv60` or `all`. `[part]` is `cannons`, `gastanks`, `enemies` or `helicopter`; without it the whole rig starts over. `/resetoilrig launchers` puts up the destroyed missile launchers of the open world again, which the game never does.

Players who are at the rig see a new gas tank only after they were away.

### /findbases {#findbases}

```text
/findbases [empty|inactive|unused|all] [days=30] [builds<=5]
/findbases visit inactive days=14
/findbases next
/findbases kill next
```

`visit` takes you to the first base it found, `next` to the next one, and `kill` destroys the one you look at. The window does the same with a list, see [inactive bases](bases.md#inactive).

### /setting {#setting}

```text
/setting list death
/setting PalDeathPenaltyTime get
/setting PalDeathPenaltyTime set 10
```

It changes the running game only and is gone after a restart. Players' games may show the old value. For lasting changes, use `PalWorldSettings.ini`.

### Eggs {#eggs}

An egg is called `PalEgg_`, its element and its size from `01` to `05`, such as `PalEgg_Dragon_05`. The elements are `Normal`, `Fire`, `Water`, `Leaf`, `Electricity`, `Ice`, `Earth`, `Dark` and `Dragon`.

### Effigies {#relics}

`CapturePower`, `HungerReduction`, `SwimSpeed`, `FoodDecayReduction`, `JumpPower`, `GliderSpeed`, `ClimbSpeed`, `StatusAilmentResist`, `StaminaReduction`, `SphereHoming`, `ExpBonus`, `RainbowPassiveRate`, `MoveSpeed`
