# Aktionen

Diese Adressen führen etwas aus. Nutze `POST` und sende die Felder als JSON. Felder in eckigen Klammern kannst du weglassen.

- `Player` ist eine UserId, eine PlayerUId oder der Name von jemandem, der online ist.
- Statt `Player` nehmen die meisten Aktionen für Spieler auch `Players`: eine Liste mit bis zu 100 Spielern oder `"Online"` für alle, die online sind. Die Antwort enthält in `Results` eine Zeile für jeden.
- `By` ist ein Spieler, der online ist und an dessen Stelle die Aktion ausgeführt wird. Das brauchen Aktionen, die einen Ort benötigen.
- `"WhenTheyJoin": true` macht aus dem, was du gibst, ein Geschenk für einen Spieler, der offline ist.

## Geben und nehmen {#give}

| Adresse | Felder |
| --- | --- |
| `players/give-item` | `Player`, `Item`, `Amount` |
| `players/give-items` | `Player`, `Items`: `[{"Item": "Wood", "Count": 5}]` |
| `players/give-pal` | `Player`, `NewPal` |
| `players/give-egg` | `Player`, `Item` (das Ei), `NewPal` |
| `players/give-pal-templates` | `Player`, `PalTemplates` (eine Liste von Dateinamen) |
| `players/give-kit` | `Player`, `Kit` |
| `players/give-exp`, `players/set-money` | `Player`, `Amount` |
| `players/set-relic` | `Player`, `Relic`, `Amount` |
| `players/change-status-points`, `players/change-technology-points`, `players/change-ancient-points` | `Player`, `Amount` (negativ zieht ab) |
| `players/learn-technology`, `players/forget-technology` | `Player`, `Technology` |
| `players/delete-item` | `Player`, `Container`, `Slot`, `Item`, `Amount`, wie im Profil |
| `players/delete-items` | `Player`, `Slots`: eine Liste mit denselben Angaben, höchstens 200 |
| `players/delete-pal` | `Player`, `Pal` (seine ID im Profil) |
| `undo/apply` | `Undo` (die Nummer) |
| `gifts/cancel` | `Gift` (die Nummer) |

`NewPal` braucht nur `Species`. Möglich sind außerdem `Level`, `Rank`, `Gender`, `Souls`, `Talents`, `Lucky` und `Nickname`.

## Moderation {#moderation}

| Adresse | Felder |
| --- | --- |
| `players/kick` | `Player`, `Reason` |
| `players/ban` | `Player`, `Reason`, `[Minutes]` (ohne diese Angabe dauerhaft) |
| `players/unban` | `Player`, `Reason` |
| `bans/add`, `bans/remove` | `UserId`, `[Minutes]` beim Hinzufügen |
| `bans/add-ip`, `bans/remove-ip` | `Address`, `[Minutes]` beim Hinzufügen |
| `bans/lift` | `UserId` oder `Address`, `[Reason]` |
| `bans/save-reason`, `bans/delete-reason` | `Reason` |
| `players/warn`, `players/add-note` | `Player`, `Text` |
| `players/delete-note` | `Player`, `Note` (die Nummer) |
| `players/hurt` | `Player`, `Amount`, `[Percent]`, `[IgnoreShield]`, `[LeaveAlive]`, `[Cause]`, `[Attacker]` |
| `players/kill` | `Player`, `[KeepItems]`, `[Cause]`, `[Attacker]` |
| `reports/take`, `reports/reopen` | `Report` (die Nummer) |
| `reports/close` | `Report`, `[Text]` |
| `whitelist/add`, `whitelist/remove` | `Entry`: eine UserId, eine IP-Adresse oder ein Muster |
| `whitelist/switch` | `On` |

`Cause` ist `Attack`, `Fall`, `Poison`, `Burn`, `Drown` oder `Temperature`.

## Nachrichten {#messages}

| Adresse | Felder |
| --- | --- |
| `messages/broadcast` | `Text`: eine Zeile im Chat für alle |
| `messages/alert` | `Text`: ein großer Hinweis für alle |
| `messages/send` | `Player`, `Text`, `[AsNotice]` oder `[AsAlert]` |
| `messages/send-as` | `UserIDs`, `Message`, `SendType` |
| `staff-chat/write` | `Text` |

`SendType` ist `PlayerChat`, `PlayerGuildChat`, `PlayerGlobalChat`, `PlayerLogNormal`, `PlayerLogImportant`, `PlayerLogVeryImportant` oder `PlayerAlert`.

![Eine Warnmeldung im Spiel](../../assets/server/alert.webp)

## Teleportieren {#teleport}

| Adresse | Felder |
| --- | --- |
| `players/teleport-to`, `players/bring` | `Player`, `By` |
| `map/teleport-to-base` | `Base`, `By` |
| `map/teleport-to-point` | `Where`: `[x, y]` oder `[x, y, height]`, `By` |
| `map/go-back` | `By` |
| `players/watch`, `players/stop-watching` | `Player` (nur beim Zuschauen), `By` |

## Erscheinen lassen {#spawn}

| Adresse | Felder |
| --- | --- |
| `creative/spawn-pal` | `NewPal`, `Amount`, `Spawn`, `By`, außer wenn `Spawn` ein `Where` enthält |
| `creative/spawn-npc` | `Npc`, `Level`, `Amount`, `Spawn`, `By`, außer wenn `Spawn` ein `Where` enthält |
| `creative/summon` | `Summon` (die Datei) |
| `creative/save-kit` | `Kit`: `{"Name", "Items", "Pals"}` |
| `creative/delete-kit` | `Kit` |
| `oilrigs/reset` | `Rig` (`Lv30`, `Lv55`, `Lv60`, `All`), `[Part]` (`Everything`, `Cannons`, `GasTanks`, `Enemies`, `Helicopter`), `[Object]` |
| `oilrigs/restore-launchers` | |

`Spawn` nimmt `Where`, `Scale`, `Uncapturable`, `NoDrops`, `StandsStill`, `BossBattle` und `BossName`.

## Gilden und Lager {#guilds}

| Adresse | Felder |
| --- | --- |
| `guilds/create` | `Player` (ihr Gildenmeister), `Name` |
| `guilds/rename` | `Guild`, `Name` |
| `guilds/set-rank` | `Player`, `Guild`, `Rank` (`Master`, `SubMaster`, `Member`, `Guest`) |
| `guilds/join`, `guilds/leave` | `Player`, `Guild` |
| `guilds/add-item` | `Guild`, `Container`, `Item`, `Amount`, `By` |
| `guilds/delete-item` | `Guild`, `Container`, `Slot`, `Item`, `Amount` |
| `map/destroy-base` | `Base` |
| `map/destroy-building` | `Building` |
| `bases/store` | `Base`, `[Distance]` (Meter im Umkreis, höchstens 500) |
| `bases/put-back` | `Stored` (die `Id`), `[Force]` |
| `bases/place-copy` | `Stored`, `Guild`, `Where` oder `By`, `[Turn]` (Grad), `[WithItems]`, `[Force]` |
| `bases/delete-stored` | `Stored` |
| `bases/destroy-inactive` | `Bases` (bis zu 200 IDs), `Days` |
| `bases/stop-cleanup` | |

## Server {#server}

| Adresse | Felder |
| --- | --- |
| `zones/save`, `rules/save` | Die [Zone oder Regel](../server/zones-and-rules.md). Ohne Nummer wird eine neue angelegt. |
| `zones/delete`, `zones/switch` | `Zone`, `On` zum Umschalten |
| `rules/delete`, `rules/switch` | `Rule`, `On` zum Umschalten |
| `events/save` | `Name`, `Enabled`, `Schedule`, `MinPlayers`, `Steps`, `[Event]`, um ein vorhandenes zu ändern |
| `events/delete`, `events/run` | `Event` |
| `events/switch` | `Event`, `On` |
| `settings/change` | `Changes`: eine Liste aus `Key`, `Now` und `[Was]` |
| `server/reload-config` | |
| `admins/invite` | `Role`, `UserId`, `Lifetime` |
| `admins/cancel-invite` | `InviteId` |
| `admins/revoke` | `Key` |
| `roles/assign` | `UserId`, `Role`, `[Name]` |
| `roles/remove-account`, `roles/reset-password` | `UserId` |
| `roles/create` | `Role`, `Grants`, `[Denies]`, `[AsksPassword]` |
| `roles/change` | `Role`, `Grants`, `[NewName]`, `[Denies]`, `[AsksPassword]` |
| `roles/delete` | `Role` |
