# Server

PalDefender runs inside your dedicated server. It looks at every request a player's game sends, and stops what the game itself would let through. Players need nothing for it.

- New here? [Install PalDefender](installation.md), then follow the [first steps](first-steps.md).
- Coming from version 1? Read [what changes with 2.0](upgrade.md).

## What happens to cheaters

PalDefender blocks the cheat and writes it to the log. What else happens is up to you: a warning, a kick, a ban or an IP ban. The [settings](settings.md#punishments) decide, and by default a cheater is warned and kicked, not banned.

- Every check has a switch of its own. All are on at first.
- Some checks only block and log, because lag can look like a cheat: stamina, damage above the possible, fishing, Pals of others, forged names, malformed requests, rewards and attack skills.
- Admins are never kicked or banned for a cheat. It is still stopped, and the other admins are told. A role can allow single cheats, see [cheats of admins](roles.md#cheats).
- *Suspicious players* in the window lists who was caught, and with what.

![Suspicious players in the admin window](../../assets/client/suspects.png)

## What PalDefender checks

| Area | What it stops |
| --- | --- |
| Items | Making items out of nothing, copying them, taking them from the inventory or the chests of others |
| Pals | Impossible stats and skills, spawning, taking or selling the Pals of others, forbidden Pal Spheres |
| Damage | Forged damage and kills, impossible ammo, hits on players without PvP |
| Movement | Flying without a Pal, endless stamina, picking things up from far away |
| Building | Taking down the buildings of others, building at the edge of a base to copy items |
| Progress | Technologies without points, recipes that are not unlocked, surgery without the doctor |
| Market | Buying with the items of others, changing the market of another guild |
| Identity | Requests in the name of another player, renaming others, joining twice with one account |
| Stability | Requests with values that crash the server |

The [settings](settings.md#checks) list each check with its switch.

## What else it does

- [Commands](commands.md) in the chat and over RCON
- [Roles](roles.md) that say what each admin may do
- [Bans with an end, warnings, reports, whitelist and names](moderation.md)
- [Zones and player rules](zones-and-rules.md)
- [Events](events.md) that run by themselves
- [Stored bases](bases.md) and a list of inactive ones
- [Pal templates](pal-templates.md) and [summons](summons.md) with rewards for the best fighters
- [Logs, history and Discord](logs-and-discord.md)
- Saving the world before the server stops, also on `Ctrl+C`, `docker stop` and `systemctl stop`

## What PalDefender sends out {#privacy}

Every 10 seconds PalDefender tells `pallink.net` that the server is running: the id of the world, the country of the system language, the versions of PalDefender and Palworld, the platform, the uptime, how many players are online, how many can join at most, and how many it knows. It never sends names, ids or IP addresses of players, chat or saves.

Discord webhooks are only used when you set them. Crash reports stay on your server.
