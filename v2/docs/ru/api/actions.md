# Действия

Эти адреса что-то делают. Используйте `POST` и отправляйте поля в формате JSON. Поля в скобках можно не указывать.

- `Player` — это UserId, PlayerUId или имя игрока, который сейчас в сети.
- Вместо `Player` большинство действий с игроками принимает `Players`: список до 100 игроков или `"Online"` для всех, кто в сети. В ответе для каждого есть строка в `Results`.
- `By` — игрок в сети, от лица которого выполняется действие. Нужен для действий, которым требуется место.
- `"WhenTheyJoin": true` превращает выдачу в подарок для игрока, который не в сети.

## Выдать и забрать {#give}

| Адрес | Поля |
| --- | --- |
| `players/give-item` | `Player`, `Item`, `Amount` |
| `players/give-items` | `Player`, `Items`: `[{"Item": "Wood", "Count": 5}]` |
| `players/give-pal` | `Player`, `NewPal` |
| `players/give-egg` | `Player`, `Item` (яйцо), `NewPal` |
| `players/give-pal-templates` | `Player`, `PalTemplates` (список имён файлов) |
| `players/give-kit` | `Player`, `Kit` |
| `players/give-exp`, `players/set-money` | `Player`, `Amount` |
| `players/set-relic` | `Player`, `Relic`, `Amount` |
| `players/change-status-points`, `players/change-technology-points`, `players/change-ancient-points` | `Player`, `Amount` (отрицательное число забирает) |
| `players/learn-technology`, `players/forget-technology` | `Player`, `Technology` |
| `players/delete-item` | `Player`, `Container`, `Slot`, `Item`, `Amount`, как в профиле |
| `players/delete-items` | `Player`, `Slots`: список таких же записей, не больше 200 |
| `players/delete-pal` | `Player`, `Pal` (его id в профиле) |
| `undo/apply` | `Undo` (номер) |
| `gifts/cancel` | `Gift` (номер) |

`NewPal` требует только `Species`. Также принимает `Level`, `Rank`, `Gender`, `Souls`, `Talents`, `Lucky` и `Nickname`.

## Модерация {#moderation}

| Адрес | Поля |
| --- | --- |
| `players/kick` | `Player`, `Reason` |
| `players/ban` | `Player`, `Reason`, `[Minutes]` (без него — навсегда) |
| `players/unban` | `Player`, `Reason` |
| `bans/add`, `bans/remove` | `UserId`, `[Minutes]` при добавлении |
| `bans/add-ip`, `bans/remove-ip` | `Address`, `[Minutes]` при добавлении |
| `bans/lift` | `UserId` или `Address`, `[Reason]` |
| `bans/save-reason`, `bans/delete-reason` | `Reason` |
| `players/warn`, `players/add-note` | `Player`, `Text` |
| `players/delete-note` | `Player`, `Note` (номер) |
| `players/hurt` | `Player`, `Amount`, `[Percent]`, `[IgnoreShield]`, `[LeaveAlive]`, `[Cause]`, `[Attacker]` |
| `players/kill` | `Player`, `[KeepItems]`, `[Cause]`, `[Attacker]` |
| `reports/take`, `reports/reopen` | `Report` (номер) |
| `reports/close` | `Report`, `[Text]` |
| `whitelist/add`, `whitelist/remove` | `Entry`: UserId, IP-адрес или шаблон |
| `whitelist/switch` | `On` |

`Cause` — это `Attack`, `Fall`, `Poison`, `Burn`, `Drown` или `Temperature`.

## Сообщения {#messages}

| Адрес | Поля |
| --- | --- |
| `messages/broadcast` | `Text`: строка в чате для всех |
| `messages/alert` | `Text`: крупное оповещение для всех |
| `messages/send` | `Player`, `Text`, `[AsNotice]` или `[AsAlert]` |
| `messages/send-as` | `UserIDs`, `Message`, `SendType` |
| `staff-chat/write` | `Text` |

`SendType` — это `PlayerChat`, `PlayerGuildChat`, `PlayerGlobalChat`, `PlayerLogNormal`, `PlayerLogImportant`, `PlayerLogVeryImportant` или `PlayerAlert`.

![Оповещение в игре](../../assets/server/alert.webp)

## Телепортация {#teleport}

| Адрес | Поля |
| --- | --- |
| `players/teleport-to`, `players/bring` | `Player`, `By` |
| `map/teleport-to-base` | `Base`, `By` |
| `map/teleport-to-point` | `Where`: `[x, y]` или `[x, y, height]`, `By` |
| `map/go-back` | `By` |
| `players/watch`, `players/stop-watching` | `Player` (только для наблюдения), `By` |

## Создание Палов и NPC {#spawn}

| Адрес | Поля |
| --- | --- |
| `creative/spawn-pal` | `NewPal`, `Amount`, `Spawn`, `By`, если в `Spawn` нет `Where` |
| `creative/spawn-npc` | `Npc`, `Level`, `Amount`, `Spawn`, `By`, если в `Spawn` нет `Where` |
| `creative/summon` | `Summon` (файл) |
| `creative/save-kit` | `Kit`: `{"Name", "Items", "Pals"}` |
| `creative/delete-kit` | `Kit` |
| `oilrigs/reset` | `Rig` (`Lv30`, `Lv55`, `Lv60`, `All`), `[Part]` (`Everything`, `Cannons`, `GasTanks`, `Enemies`, `Helicopter`), `[Object]` |
| `oilrigs/restore-launchers` | |

`Spawn` принимает `Where`, `Scale`, `Uncapturable`, `NoDrops`, `StandsStill`, `BossBattle` и `BossName`.

## Гильдии и базы {#guilds}

| Адрес | Поля |
| --- | --- |
| `guilds/create` | `Player` (глава гильдии), `Name` |
| `guilds/rename` | `Guild`, `Name` |
| `guilds/set-rank` | `Player`, `Guild`, `Rank` (`Master`, `SubMaster`, `Member`, `Guest`) |
| `guilds/join`, `guilds/leave` | `Player`, `Guild` |
| `guilds/add-item` | `Guild`, `Container`, `Item`, `Amount`, `By` |
| `guilds/delete-item` | `Guild`, `Container`, `Slot`, `Item`, `Amount` |
| `map/destroy-base` | `Base` |
| `map/destroy-building` | `Building` |
| `bases/store` | `Base`, `[Distance]` (метры вокруг неё, не больше 500) |
| `bases/put-back` | `Stored` (её `Id`), `[Force]` |
| `bases/place-copy` | `Stored`, `Guild`, `Where` или `By`, `[Turn]` (градусы), `[WithItems]`, `[Force]` |
| `bases/delete-stored` | `Stored` |
| `bases/destroy-inactive` | `Bases` (до 200 id), `Days` |
| `bases/stop-cleanup` | |

## Сервер {#server}

| Адрес | Поля |
| --- | --- |
| `zones/save`, `rules/save` | [Зона или правило](../server/zones-and-rules.md). Без номера создаётся новое. |
| `zones/delete`, `zones/switch` | `Zone`, `On` для переключения |
| `rules/delete`, `rules/switch` | `Rule`, `On` для переключения |
| `events/save` | `Name`, `Enabled`, `Schedule`, `MinPlayers`, `Steps`, `[Event]`, чтобы изменить существующее |
| `events/delete`, `events/run` | `Event` |
| `events/switch` | `Event`, `On` |
| `settings/change` | `Changes`: список из `Key`, `Now` и `[Was]` |
| `server/reload-config` | |
| `admins/invite` | `Role`, `UserId`, `Lifetime` |
| `admins/cancel-invite` | `InviteId` |
| `admins/revoke` | `Key` |
| `roles/assign` | `UserId`, `Role`, `[Name]` |
| `roles/remove-account`, `roles/reset-password` | `UserId` |
| `roles/create` | `Role`, `Grants`, `[Denies]`, `[AsksPassword]` |
| `roles/change` | `Role`, `Grants`, `[NewName]`, `[Denies]`, `[AsksPassword]` |
| `roles/delete` | `Role` |
