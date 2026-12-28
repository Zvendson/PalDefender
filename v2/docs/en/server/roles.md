# Roles and permissions

A role says what an admin may do: in the window and with commands in the chat. The server checks every single action.

![The admins and roles of a server](../../assets/client/admins.png)

## The roles {#roles}

| Role | For |
| --- | --- |
| `Owner` | You. May do everything. It cannot be changed, and the server always keeps one owner. |
| `Admin` | People you trust. Almost everything, but not inviting admins, editing roles and using cheats. |
| `Moderator` | Helpers. Watch, warn, kick, ban, teleport and answer reports, but give nothing. |
| `Viewer` | Only looks: players, map, guilds and statistics. |
| `Game admin` | Whoever logs in with the game's admin password and has no other role, see [below](#game-admin). |

*New role* on the *Admins* page makes a role of your own: a name and a list of ticked actions. A change works at once, also for admins who are online.

![Making a role](../../assets/client/role-editor.png)

- Nobody can give a permission they do not have, or change a role that may do more than they may.
- Only the owner may edit roles at first. `Roles.Manage` lets another role do it too.
- A role that somebody has cannot be deleted.

## Giving a role to someone {#giving}

There are two ways. Both are on the *Admins* page.

**With a one-time password** (works for everyone who has the client): *Invite someone*, pick the role, and pass the password on. The other player joins, presses `Insert` and enters it. It works once, and only as long as you chose.

**To an account** (Steam players, also without the client): *Give an account a role*, and pick a player or type a UserId. They have the role as soon as they join.

!!! warning "Roles for accounts need the account check"
    PalDefender only gives such a role after the game has confirmed the account. That is not so for players of the Xbox app, and on servers that run with `-NoSteam` or `bUseAuth=False`, where anyone could pretend to be somebody else. Use a one-time password there, or a password of their own. Nobody is kept from playing by this.

## A password of their own {#passwords}

*Asks everyone who has it for a password of their own* makes a role safer: its admins log in each time they join, and until then the role allows nothing.

- With the client, the window asks for it.
- Without the client: `/setlogin <password>` the first time, `/login <password>` from then on.
- After five wrong passwords, the player has to join again.
- Forgotten? *Reset password* on the *Admins* page. The server keeps only a salted Argon2id hash and cannot show it to anybody.

## Admins of the game {#game-admin}

Who logs in with `/AdminPassword` or `/adminlogin` and has no role of their own gets the role `Game admin`. You can change what it allows, but not rename or delete it. It is only for commands: the admin password does not open the window.

Who has a role of their own gets only what that role allows, also with the admin password. `useAdminWhitelist` and `adminIPs` say from which addresses the password works.

## Cheats of admins {#cheats}

An admin is never kicked or banned by the cheat checks. The cheat is still stopped, and the other admins are told. To let a role really use a cheat, tick it under *Cheats PalDefender lets them use*. Then the check leaves them alone and nobody is told.

Nobody can switch off the checks for requests that crash the server or that come in the name of another player.

## Never allowed {#denied}

*Never allowed* in the role editor wins over everything the role grants. A role that has all of *Players* but must never give items: tick *Players*, and deny *Give items*.

## In the file {#file}

Roles are in `PalDefender/AdminClient.json`. `Players.*` means everything that starts with `Players.`, and `*` means everything.

```json
"Roles": {
    "Event team": ["Creative.*", "Events.Manage", "Messages.*"]
},
"DeniedPermissions": {
    "Event team": ["Creative.DeleteKit"]
}
```

`"Enabled": false` in this file turns the window off for everyone on this server.

## All permissions {#permissions}

The ticks show what the roles have on a new server. The owner has all of them. Some include another one: who may ban may also unban, and who may change something may also see it.

The [REST API](../api/index.md#permissions) has permissions of its own, which start with `REST.`

### Players {#p-players}

| Permission | What it allows | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Players.View` | See players and their profiles | ✓ | ✓ | ✓ |
| `Players.ViewIdentity` | See ids and IP addresses | ✓ | ✓ |  |
| `Players.Kick` | Kick players | ✓ | ✓ |  |
| `Players.Ban` | Ban players | ✓ | ✓ |  |
| `Players.Unban` | Unban players | ✓ | ✓ |  |
| `Players.ViewBans` | See who is banned | ✓ | ✓ |  |
| `Players.Warn` | Warn players | ✓ | ✓ |  |
| `Players.ViewNotes` | Read notes and warnings about players | ✓ | ✓ |  |
| `Players.AddNote` | Write notes about players | ✓ | ✓ |  |
| `Players.DeleteNote` | Delete notes and take warnings back | ✓ |  |  |
| `Players.SaveReason` | Save reasons for all admins | ✓ |  |  |
| `Players.DeleteReason` | Delete saved reasons | ✓ |  |  |
| `Players.ViewGifts` | See gifts for players who are offline | ✓ |  |  |
| `Players.CancelGift` | Take back gifts for players who are offline | ✓ |  |  |
| `Players.TeleportTo` | Teleport to players | ✓ | ✓ |  |
| `Players.Watch` | Watch players | ✓ | ✓ |  |
| `Players.Bring` | Bring players to oneself | ✓ | ✓ |  |
| `Players.Hurt` | Hurt players | ✓ |  |  |
| `Players.Kill` | Kill players | ✓ |  |  |
| `Players.GiveItem` | Give items | ✓ |  |  |
| `Players.DeleteItem` | Delete items | ✓ |  |  |
| `Players.GivePal` | Give Pals | ✓ |  |  |
| `Players.GiveEgg` | Give eggs | ✓ |  |  |
| `Players.DeletePal` | Delete Pals | ✓ |  |  |
| `Players.Undo` | Undo what admins gave and deleted | ✓ |  |  |
| `Players.GiveExp` | Give experience | ✓ |  |  |
| `Players.SetMoney` | Change money | ✓ |  |  |
| `Players.SetRelic` | Change effigies | ✓ |  |  |
| `Players.ChangeStatusPoints` | Change status points | ✓ |  |  |
| `Players.ChangeTechnologyPoints` | Change technology points | ✓ |  |  |
| `Players.ChangeAncientPoints` | Change ancient technology points | ✓ |  |  |
| `Players.LearnTechnology` | Give technologies | ✓ |  |  |
| `Players.ForgetTechnology` | Take technologies away | ✓ |  |  |

### Live log {#p-log}

| Permission | What it allows | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Log.Players` | See who joins, leaves and cheats | ✓ | ✓ | ✓ |

### Bases {#p-bases}

| Permission | What it allows | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Bases.View` | See bases and buildings | ✓ | ✓ | ✓ |
| `Bases.DestroyBase` | Destroy whole bases | ✓ |  |  |
| `Bases.DestroyInactive` | Destroy bases nobody uses any more | ✓ |  |  |
| `Bases.DestroyBuilding` | Destroy single buildings | ✓ |  |  |
| `Bases.ViewStored` | See the stored bases | ✓ |  |  |
| `Bases.Store` | Store bases | ✓ |  |  |
| `Bases.PutBack` | Put stored bases back | ✓ |  |  |
| `Bases.PlaceCopy` | Put up copies of stored bases | ✓ |  |  |
| `Bases.DeleteStored` | Delete stored bases | ✓ |  |  |

### Map {#p-map}

| Permission | What it allows | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Map.View` | See the map | ✓ | ✓ | ✓ |
| `Map.TeleportToBase` | Teleport to bases | ✓ | ✓ |  |
| `Map.TeleportToPoint` | Teleport anywhere on the map | ✓ | ✓ |  |
| `Map.GoBack` | Go back after a teleport | ✓ | ✓ |  |

### History {#p-history}

| Permission | What it allows | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `History.View` | Read the history and the chat | ✓ | ✓ |  |

### Statistics {#p-statistics}

| Permission | What it allows | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Statistics.View` | See statistics | ✓ | ✓ | ✓ |

### Creative {#p-creative}

| Permission | What it allows | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Creative.SpawnPal` | Spawn Pals | ✓ |  |  |
| `Creative.SpawnNpc` | Spawn NPCs | ✓ |  |  |
| `Creative.Summon` | Run summons | ✓ |  |  |
| `Creative.GiveKit` | Give kits | ✓ |  |  |
| `Creative.SaveKit` | Make and change kits | ✓ |  |  |
| `Creative.DeleteKit` | Delete kits | ✓ |  |  |
| `Creative.ResetOilrig` | Reset oil rigs and what is destroyed on them | ✓ |  |  |
| `Creative.RestoreLaunchers` | Put up destroyed missile launchers in the open world again | ✓ |  |  |

### Guilds {#p-guilds}

| Permission | What it allows | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Guilds.View` | See guilds | ✓ | ✓ | ✓ |
| `Guilds.Create` | Make guilds | ✓ |  |  |
| `Guilds.Rename` | Rename guilds | ✓ |  |  |
| `Guilds.SetRank` | Change guild ranks | ✓ |  |  |
| `Guilds.Join` | Put players into guilds | ✓ |  |  |
| `Guilds.Leave` | Take players out of guilds | ✓ |  |  |
| `Guilds.ViewStorage` | See guild chests and containers | ✓ |  |  |
| `Guilds.AddItem` | Put items into them | ✓ |  |  |
| `Guilds.DeleteItem` | Delete items from them | ✓ |  |  |

### Messages {#p-messages}

| Permission | What it allows | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Messages.SendToPlayer` | Write to a player | ✓ | ✓ |  |
| `Messages.Broadcast` | Write to everyone | ✓ | ✓ |  |
| `Messages.Alert` | Show an alert to everyone | ✓ | ✓ |  |

### Staff chat {#p-staffchat}

| Permission | What it allows | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `StaffChat.Read` | Read the staff chat | ✓ | ✓ |  |
| `StaffChat.Write` | Write in the staff chat | ✓ | ✓ |  |

### Reports {#p-reports}

| Permission | What it allows | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Reports.View` | See what players report | ✓ | ✓ |  |
| `Reports.Handle` | Take and close reports | ✓ | ✓ |  |

### Events {#p-events}

| Permission | What it allows | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Events.View` | See the events, what the server does by itself | ✓ |  |  |
| `Events.Manage` | Make and change events that do what the role may do | ✓ |  |  |

### Zones {#p-zones}

| Permission | What it allows | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Zones.View` | See the zones on the map | ✓ | ✓ | ✓ |
| `Zones.Manage` | Draw, change and delete zones | ✓ |  |  |
| `Zones.Bypass` | Turn off the rules of zones for themselves with /bypass | ✓ | ✓ |  |

### Player rules {#p-rules}

| Permission | What it allows | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Rules.View` | See the rules on what players may not do | ✓ | ✓ |  |
| `Rules.Manage` | Make, change and delete those rules | ✓ |  |  |
| `Rules.Bypass` | Turn off those rules for themselves with /bypass | ✓ | ✓ |  |

### Server {#p-server}

| Permission | What it allows | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Server.View` | See how the server is doing | ✓ | ✓ | ✓ |

### Server settings {#p-settings}

| Permission | What it allows | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Settings.View` | See PalDefender's settings | ✓ |  |  |
| `Settings.Change` | Change PalDefender's settings | ✓ |  |  |
| `Settings.ChangeBannedNames` | Change the names nobody may join with |  |  |  |

### Whitelist {#p-whitelist}

| Permission | What it allows | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Whitelist.View` | See the whitelist | ✓ |  |  |
| `Whitelist.Add` | Put players on the whitelist | ✓ |  |  |
| `Whitelist.Remove` | Take players off the whitelist | ✓ |  |  |
| `Whitelist.Switch` | Switch the whitelist on and off |  |  |  |

### Admins {#p-admins}

| Permission | What it allows | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Admins.View` | See the admins | ✓ |  |  |
| `Admins.Invite` | Invite admins |  |  |  |
| `Admins.CancelInvite` | Cancel invites |  |  |  |
| `Admins.Revoke` | Take admins' access away |  |  |  |
| `Roles.Manage` | Edit roles and give them to accounts |  |  |  |
| `Audit.View` | Read what admins did | ✓ |  |  |

### Chat commands and cheats {#p-commands}

| Permission | What it allows | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Commands.UseOthers` | Use the admin commands no other permission is for, such as /setadmin |  |  |  |
| `Cheats.GodMode` | Turn god mode on for themselves |  |  |  |

### Cheats PalDefender lets them use {#p-cheats-bypass}

| Permission | What it allows | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Cheats.Bypass.Give` | Item cheats |  |  |  |
| `Cheats.Bypass.Spawn` | Spawning Pals and developer functions |  |  |  |
| `Cheats.Bypass.Spheres` | Forbidden and missing Pal Spheres |  |  |  |
| `Cheats.Bypass.PalStats` | Impossible Pal stats and attack skills |  |  |  |
| `Cheats.Bypass.ImportPals` | Importing forbidden Pals |  |  |  |
| `Cheats.Bypass.Damage` | Damage cheats |  |  |  |
| `Cheats.Bypass.Ammo` | Ammo cheats |  |  |  |
| `Cheats.Bypass.Stamina` | Stamina cheats |  |  |  |
| `Cheats.Bypass.Fly` | Flying without a Pal |  |  |  |
| `Cheats.Bypass.Distance` | Picking up and opening from far away |  |  |  |
| `Cheats.Bypass.Craft` | Crafting what is not unlocked |  |  |  |
| `Cheats.Bypass.Technology` | Technologies without enough points |  |  |  |
| `Cheats.Bypass.Dupe` | Copying items |  |  |  |
| `Cheats.Bypass.Containers` | Other players' containers and inventories |  |  |  |
| `Cheats.Bypass.OthersPals` | Lifting and moving other players' Pals |  |  |  |
| `Cheats.Bypass.Dismantle` | Dismantling other players' buildings |  |  |  |
| `Cheats.Bypass.Rename` | Renaming other players |  |  |  |
| `Cheats.Bypass.Surgery` | Pal surgery without the doctor |  |  |  |
| `Cheats.Bypass.Rewards` | Rewards the game does not owe |  |  |  |
| `Cheats.Bypass.Fishing` | Fishing cheats |  |  |  |
| `Cheats.Bypass.FleaMarket` | Flea market cheats |  |  |  |
