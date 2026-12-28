# Reading

These addresses only read. Use `GET`, and put the fields into the address: `players/profile?Player=steam_76561190000000000&Part=Items`

`Player` is a UserId, a PlayerUId, or the name of someone online.

## Players {#players}

| Address | Fields | What it answers |
| --- | --- | --- |
| `players/list` | | Every player ever seen |
| `players/find` | `Text`, `Key`, `Limit` | Players of the history |
| `players/profile` | `Player`, `Part`, `Offset`, `Limit` | A profile, also offline. `Part` is `Overview`, `Items`, `Pals`, `Bases` or `Statistics`. |
| `players/inventory` | `Player` | The items of a player who is online |
| `players/pals` | `Player` | Their Pals |
| `players/technologies` | `Player` | Their technologies |
| `players/progression` | `Player` | Level, points and effigies |
| `players/notes` | `Player` | Notes and warnings |
| `bans/overview`, `bans/list` | | Bans and saved reasons, or only the bans |
| `gifts/list` | | Gifts that wait |
| `reports/list` | | Reports |

## World {#world}

| Address | Fields | What it answers |
| --- | --- | --- |
| `map/overview` | `Offline` | Players and bases with their places |
| `map/buildings` | `Base`, or `Near` (`x,y`) and `Radius` | Buildings |
| `map/trail` | `Player`, `Since`, `Until`, `Limit` | Where a player went |
| `map/heat` | `Player`, `Kinds`, `Since`, `Until`, `Limit` | Where players were, or where something happened |
| `zones/list`, `rules/list` | | Zones, and player rules |
| `oilrigs/list` | | What is destroyed on the oil rigs |
| `guilds/list` | | Guilds with members and bases |
| `guilds/details` | `Guild` | All about one guild |
| `guilds/storage` | `Guild`, `Container` | The containers of a guild, or what is in one. `GuildChest` is the guild chest. |
| `items/owners` | `Item` | Who has an item: players online, and containers |
| `items/offline-owners` | `Item` | The same for players who are offline |
| `bases/inactive` | `Days` | Bases nobody used for that long |
| `bases/cleanup` | | How the removal of inactive bases goes |
| `bases/stored` | | The stored bases |

## History and chat {#history}

| Address | Fields | What it answers |
| --- | --- | --- |
| `history/events` | `Player`, `Text`, `Kinds`, `Since`, `Until`, `Before`, `Limit` | What happened, newest first |
| `history/suspects` | | Who was caught cheating |
| `messages/chat` | `Before`, `Limit` | The global chat |
| `staff-chat/read` | | The staff chat |
| `undo/list` | | What can be undone |

`Kinds` is one or more of these, separated by commas: `Joined`, `Left`, `Chat`, `Command`, `Capture`, `Craft`, `Build`, `Dismantle`, `TechUnlock`, `Death`, `MarketListed`, `MarketBought`, `MarketCancelled`, `LevelUp`, `Summon`, `OilrigBox`, `HelicopterKill`, `AdminAction`.

Times are in seconds since 1970.

## Server {#server}

| Address | Fields | What it answers |
| --- | --- | --- |
| `server/status` | | Players, frame rate, day and time, uptime, versions |
| `server/version` | | The version of PalDefender |
| `server/catalog` | | Ids and names of all items, Pals, NPCs and effigies |
| `creative/list` | | Kits and summons |
| `events/list` | | Events, and when each runs next |
| `admins/list` | | Admins, roles and open invites |
| `settings/list` | | The settings. Webhooks only say whether they are set. |
| `whitelist/list` | | The whitelist |
