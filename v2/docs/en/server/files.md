# All files

Everything PalDefender keeps is in the folder `PalDefender`: in `Pal/Binaries/Win64` on Windows, in `Pal/Binaries/Linux` on Linux.

| File or folder | What is in it |
| --- | --- |
| `Config.json` | The [settings](settings.md) |
| `AdminClient.json` | [Roles](roles.md), admins, invites and the key of the server. Never share it. |
| `AdminClientOwnerPassword.txt` | The one-time password for the first owner, until it is used |
| `Banlist.json` | The [bans](moderation.md#bans) |
| `WhiteList.json` | The [whitelist](moderation.md#whitelist) |
| `Moderation.json` | Saved reasons, notes and warnings |
| `Reports.json`, `StaffChat.json`, `Gifts.json` | Reports, the staff chat, and gifts for players who are offline |
| `Players.json` | Every player who ever joined, with names, IP addresses and play time. Without `savePlayerIPs`, the addresses are left out. |
| `Zones.json`, `PlayerRules.json` | [Zones and player rules](zones-and-rules.md) |
| `Events.json` | [Events](events.md) |
| `Kits.json` | [Kits](../client/creative.md#kits) |
| `Undo.json` | What admins gave and deleted lately |
| `History.db` | The [history](logs-and-discord.md#history) |
| `StoredBases/` | [Stored bases](bases.md) |
| `DeletedBases/` | What was in each destroyed base, to read |
| `Pals/Templates/` | [Pal templates](pal-templates.md) |
| `Pals/Summons/` | [Summons](summons.md) |
| `Pals/ImportRules/` | [Import rules](import-rules.md) |
| `Pals/Deleted/` | A copy of every Pal an admin deleted |
| `RESTAPI/` | The settings and tokens of the [REST API](../api/index.md) |
| `Logs/` | The [log files](logs-and-discord.md#logs) |
| `Crashes/` | A report for each [crash](logs-and-discord.md#crashes) |

## Editing by hand {#editing}

- After a change in `Config.json`, `WhiteList.json` or `Banlist.json`, write `/reloadcfg`.
- `Zones.json`, `PlayerRules.json`, `Events.json` and `Moderation.json` are read again by themselves.
- If a file has a mistake, PalDefender says so in the log, keeps what it had and does not write over your file.

## Backups {#backups}

Copy the whole folder now and then, best while the server is off. It fits the world of the server: stored bases, gifts and Undo do not work in another world, except for [copies of bases](bases.md#copy).
