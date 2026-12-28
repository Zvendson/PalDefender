# Actions

These addresses do something. Use `POST` and send the fields as JSON. Fields in brackets can be left out.

- `Player` is a UserId, a PlayerUId, or the name of someone online.
- Instead of `Player`, most actions on players take `Players`: a list of up to 100, or `"Online"` for everyone online. The answer has a line for each in `Results`.
- `By` is an online player in whose place it is done, for actions that need a place.
- `"WhenTheyJoin": true` turns something you give into a gift for a player who is offline.

## Giving and taking {#give}

| Address | Fields |
| --- | --- |
| `players/give-item` | `Player`, `Item`, `Amount` |
| `players/give-items` | `Player`, `Items`: `[{"Item": "Wood", "Count": 5}]` |
| `players/give-pal` | `Player`, `NewPal` |
| `players/give-egg` | `Player`, `Item` (the egg), `NewPal` |
| `players/give-pal-templates` | `Player`, `PalTemplates` (a list of file names) |
| `players/give-kit` | `Player`, `Kit` |
| `players/give-exp`, `players/set-money` | `Player`, `Amount` |
| `players/set-relic` | `Player`, `Relic`, `Amount` |
| `players/change-status-points`, `players/change-technology-points`, `players/change-ancient-points` | `Player`, `Amount` (negative takes away) |
| `players/learn-technology`, `players/forget-technology` | `Player`, `Technology` |
| `players/delete-item` | `Player`, `Container`, `Slot`, `Item`, `Amount`, as in the profile |
| `players/delete-items` | `Player`, `Slots`: a list of the same, 200 at most |
| `players/delete-pal` | `Player`, `Pal` (its id in the profile) |
| `undo/apply` | `Undo` (its number) |
| `gifts/cancel` | `Gift` (its number) |

`NewPal` needs only `Species`. It also takes `Level`, `Rank`, `Gender`, `Souls`, `Talents`, `Lucky` and `Nickname`.

## Moderation {#moderation}

| Address | Fields |
| --- | --- |
| `players/kick` | `Player`, `Reason` |
| `players/ban` | `Player`, `Reason`, `[Minutes]` (without it for good) |
| `players/unban` | `Player`, `Reason` |
| `bans/add`, `bans/remove` | `UserId`, `[Minutes]` for adding |
| `bans/add-ip`, `bans/remove-ip` | `Address`, `[Minutes]` for adding |
| `bans/lift` | `UserId` or `Address`, `[Reason]` |
| `bans/save-reason`, `bans/delete-reason` | `Reason` |
| `players/warn`, `players/add-note` | `Player`, `Text` |
| `players/delete-note` | `Player`, `Note` (its number) |
| `players/hurt` | `Player`, `Amount`, `[Percent]`, `[IgnoreShield]`, `[LeaveAlive]`, `[Cause]`, `[Attacker]` |
| `players/kill` | `Player`, `[KeepItems]`, `[Cause]`, `[Attacker]` |
| `reports/take`, `reports/reopen` | `Report` (its number) |
| `reports/close` | `Report`, `[Text]` |
| `whitelist/add`, `whitelist/remove` | `Entry`: a UserId, an IP address or a pattern |
| `whitelist/switch` | `On` |

`Cause` is `Attack`, `Fall`, `Poison`, `Burn`, `Drown` or `Temperature`.

## Messages {#messages}

| Address | Fields |
| --- | --- |
| `messages/broadcast` | `Text`: a line in the chat for everyone |
| `messages/alert` | `Text`: a large notice for everyone |
| `messages/send` | `Player`, `Text`, `[AsNotice]` or `[AsAlert]` |
| `messages/send-as` | `UserIDs`, `Message`, `SendType` |
| `staff-chat/write` | `Text` |

`SendType` is `PlayerChat`, `PlayerGuildChat`, `PlayerGlobalChat`, `PlayerLogNormal`, `PlayerLogImportant`, `PlayerLogVeryImportant` or `PlayerAlert`.

![An alert in the game](../../assets/server/alert.webp)

## Teleporting {#teleport}

| Address | Fields |
| --- | --- |
| `players/teleport-to`, `players/bring` | `Player`, `By` |
| `map/teleport-to-base` | `Base`, `By` |
| `map/teleport-to-point` | `Where`: `[x, y]` or `[x, y, height]`, `By` |
| `map/go-back` | `By` |
| `players/watch`, `players/stop-watching` | `Player` (only for watching), `By` |

## Spawning {#spawn}

| Address | Fields |
| --- | --- |
| `creative/spawn-pal` | `NewPal`, `Amount`, `Spawn`, `By` unless `Spawn` has `Where` |
| `creative/spawn-npc` | `Npc`, `Level`, `Amount`, `Spawn`, `By` unless `Spawn` has `Where` |
| `creative/summon` | `Summon` (the file) |
| `creative/save-kit` | `Kit`: `{"Name", "Items", "Pals"}` |
| `creative/delete-kit` | `Kit` |
| `oilrigs/reset` | `Rig` (`Lv30`, `Lv55`, `Lv60`, `All`), `[Part]` (`Everything`, `Cannons`, `GasTanks`, `Enemies`, `Helicopter`), `[Object]` |
| `oilrigs/restore-launchers` | |

`Spawn` takes `Where`, `Scale`, `Uncapturable`, `NoDrops`, `StandsStill`, `BossBattle` and `BossName`.

## Guilds and bases {#guilds}

| Address | Fields |
| --- | --- |
| `guilds/create` | `Player` (its master), `Name` |
| `guilds/rename` | `Guild`, `Name` |
| `guilds/set-rank` | `Player`, `Guild`, `Rank` (`Master`, `SubMaster`, `Member`, `Guest`) |
| `guilds/join`, `guilds/leave` | `Player`, `Guild` |
| `guilds/add-item` | `Guild`, `Container`, `Item`, `Amount`, `By` |
| `guilds/delete-item` | `Guild`, `Container`, `Slot`, `Item`, `Amount` |
| `map/destroy-base` | `Base` |
| `map/destroy-building` | `Building` |
| `bases/store` | `Base`, `[Distance]` (meters around it, 500 at most) |
| `bases/put-back` | `Stored` (its `Id`), `[Force]` |
| `bases/place-copy` | `Stored`, `Guild`, `Where` or `By`, `[Turn]` (degrees), `[WithItems]`, `[Force]` |
| `bases/delete-stored` | `Stored` |
| `bases/destroy-inactive` | `Bases` (up to 200 ids), `Days` |
| `bases/stop-cleanup` | |

## Server {#server}

| Address | Fields |
| --- | --- |
| `zones/save`, `rules/save` | The [zone or rule](../server/zones-and-rules.md). Without a number it is a new one. |
| `zones/delete`, `zones/switch` | `Zone`, `On` for switching |
| `rules/delete`, `rules/switch` | `Rule`, `On` for switching |
| `events/save` | `Name`, `Enabled`, `Schedule`, `MinPlayers`, `Steps`, `[Event]` to change one |
| `events/delete`, `events/run` | `Event` |
| `events/switch` | `Event`, `On` |
| `settings/change` | `Changes`: a list of `Key`, `Now` and `[Was]` |
| `server/reload-config` | |
| `admins/invite` | `Role`, `UserId`, `Lifetime` |
| `admins/cancel-invite` | `InviteId` |
| `admins/revoke` | `Key` |
| `roles/assign` | `UserId`, `Role`, `[Name]` |
| `roles/remove-account`, `roles/reset-password` | `UserId` |
| `roles/create` | `Role`, `Grants`, `[Denies]`, `[AsksPassword]` |
| `roles/change` | `Role`, `Grants`, `[NewName]`, `[Denies]`, `[AsksPassword]` |
| `roles/delete` | `Role` |
