# Acciones

Estas direcciones hacen algo. Usa `POST` y envía los campos como JSON. Los campos entre corchetes se pueden omitir.

- `Player` es un UserId, un PlayerUId o el nombre de alguien que está en línea.
- En lugar de `Player`, la mayoría de las acciones sobre jugadores aceptan `Players`: una lista de hasta 100, o `"Online"` para todos los que están en línea. La respuesta trae una línea para cada uno en `Results`.
- `By` es un jugador en línea en cuyo lugar se hace la acción, para las acciones que necesitan un lugar.
- `"WhenTheyJoin": true` convierte lo que das en un regalo para un jugador que está desconectado.

## Dar y quitar {#give}

| Dirección | Campos |
| --- | --- |
| `players/give-item` | `Player`, `Item`, `Amount` |
| `players/give-items` | `Player`, `Items`: `[{"Item": "Wood", "Count": 5}]` |
| `players/give-pal` | `Player`, `NewPal` |
| `players/give-egg` | `Player`, `Item` (el huevo), `NewPal` |
| `players/give-pal-templates` | `Player`, `PalTemplates` (una lista de nombres de archivo) |
| `players/give-kit` | `Player`, `Kit` |
| `players/give-exp`, `players/set-money` | `Player`, `Amount` |
| `players/set-relic` | `Player`, `Relic`, `Amount` |
| `players/change-status-points`, `players/change-technology-points`, `players/change-ancient-points` | `Player`, `Amount` (un número negativo quita) |
| `players/learn-technology`, `players/forget-technology` | `Player`, `Technology` |
| `players/delete-item` | `Player`, `Container`, `Slot`, `Item`, `Amount`, como en el perfil |
| `players/delete-items` | `Player`, `Slots`: una lista de lo mismo, 200 como máximo |
| `players/delete-pal` | `Player`, `Pal` (su ID en el perfil) |
| `undo/apply` | `Undo` (su número) |
| `gifts/cancel` | `Gift` (su número) |

`NewPal` solo necesita `Species`. También acepta `Level`, `Rank`, `Gender`, `Souls`, `Talents`, `Lucky` y `Nickname`.

## Moderación {#moderation}

| Dirección | Campos |
| --- | --- |
| `players/kick` | `Player`, `Reason` |
| `players/ban` | `Player`, `Reason`, `[Minutes]` (sin este campo, para siempre) |
| `players/unban` | `Player`, `Reason` |
| `bans/add`, `bans/remove` | `UserId`, `[Minutes]` para agregar |
| `bans/add-ip`, `bans/remove-ip` | `Address`, `[Minutes]` para agregar |
| `bans/lift` | `UserId` o `Address`, `[Reason]` |
| `bans/save-reason`, `bans/delete-reason` | `Reason` |
| `players/warn`, `players/add-note` | `Player`, `Text` |
| `players/delete-note` | `Player`, `Note` (su número) |
| `players/hurt` | `Player`, `Amount`, `[Percent]`, `[IgnoreShield]`, `[LeaveAlive]`, `[Cause]`, `[Attacker]` |
| `players/kill` | `Player`, `[KeepItems]`, `[Cause]`, `[Attacker]` |
| `reports/take`, `reports/reopen` | `Report` (su número) |
| `reports/close` | `Report`, `[Text]` |
| `whitelist/add`, `whitelist/remove` | `Entry`: un UserId, una dirección IP o un patrón |
| `whitelist/switch` | `On` |

`Cause` es `Attack`, `Fall`, `Poison`, `Burn`, `Drown` o `Temperature`.

## Mensajes {#messages}

| Dirección | Campos |
| --- | --- |
| `messages/broadcast` | `Text`: una línea en el chat para todos |
| `messages/alert` | `Text`: un aviso grande para todos |
| `messages/send` | `Player`, `Text`, `[AsNotice]` o `[AsAlert]` |
| `messages/send-as` | `UserIDs`, `Message`, `SendType` |
| `staff-chat/write` | `Text` |

`SendType` es `PlayerChat`, `PlayerGuildChat`, `PlayerGlobalChat`, `PlayerLogNormal`, `PlayerLogImportant`, `PlayerLogVeryImportant` o `PlayerAlert`.

![Una alerta en el juego](../../assets/server/alert.webp)

## Teletransporte {#teleport}

| Dirección | Campos |
| --- | --- |
| `players/teleport-to`, `players/bring` | `Player`, `By` |
| `map/teleport-to-base` | `Base`, `By` |
| `map/teleport-to-point` | `Where`: `[x, y]` o `[x, y, height]`, `By` |
| `map/go-back` | `By` |
| `players/watch`, `players/stop-watching` | `Player` (solo para observar), `By` |

## Hacer aparecer {#spawn}

| Dirección | Campos |
| --- | --- |
| `creative/spawn-pal` | `NewPal`, `Amount`, `Spawn`, `By`, salvo que `Spawn` tenga `Where` |
| `creative/spawn-npc` | `Npc`, `Level`, `Amount`, `Spawn`, `By`, salvo que `Spawn` tenga `Where` |
| `creative/summon` | `Summon` (el archivo) |
| `creative/save-kit` | `Kit`: `{"Name", "Items", "Pals"}` |
| `creative/delete-kit` | `Kit` |
| `oilrigs/reset` | `Rig` (`Lv30`, `Lv55`, `Lv60`, `All`), `[Part]` (`Everything`, `Cannons`, `GasTanks`, `Enemies`, `Helicopter`), `[Object]` |
| `oilrigs/restore-launchers` | |

`Spawn` acepta `Where`, `Scale`, `Uncapturable`, `NoDrops`, `StandsStill`, `BossBattle` y `BossName`.

## Gremios y bases {#guilds}

| Dirección | Campos |
| --- | --- |
| `guilds/create` | `Player` (su maestro), `Name` |
| `guilds/rename` | `Guild`, `Name` |
| `guilds/set-rank` | `Player`, `Guild`, `Rank` (`Master`, `SubMaster`, `Member`, `Guest`) |
| `guilds/join`, `guilds/leave` | `Player`, `Guild` |
| `guilds/add-item` | `Guild`, `Container`, `Item`, `Amount`, `By` |
| `guilds/delete-item` | `Guild`, `Container`, `Slot`, `Item`, `Amount` |
| `map/destroy-base` | `Base` |
| `map/destroy-building` | `Building` |
| `bases/store` | `Base`, `[Distance]` (metros a su alrededor, 500 como máximo) |
| `bases/put-back` | `Stored` (su `Id`), `[Force]` |
| `bases/place-copy` | `Stored`, `Guild`, `Where` o `By`, `[Turn]` (grados), `[WithItems]`, `[Force]` |
| `bases/delete-stored` | `Stored` |
| `bases/destroy-inactive` | `Bases` (hasta 200 ID), `Days` |
| `bases/stop-cleanup` | |

## Servidor {#server}

| Dirección | Campos |
| --- | --- |
| `zones/save`, `rules/save` | La [zona o regla](../server/zones-and-rules.md). Sin número, es una nueva. |
| `zones/delete`, `zones/switch` | `Zone`, `On` para activar o desactivar |
| `rules/delete`, `rules/switch` | `Rule`, `On` para activar o desactivar |
| `events/save` | `Name`, `Enabled`, `Schedule`, `MinPlayers`, `Steps`, `[Event]` para cambiar uno existente |
| `events/delete`, `events/run` | `Event` |
| `events/switch` | `Event`, `On` |
| `settings/change` | `Changes`: una lista de `Key`, `Now` y `[Was]` |
| `server/reload-config` | |
| `admins/invite` | `Role`, `UserId`, `Lifetime` |
| `admins/cancel-invite` | `InviteId` |
| `admins/revoke` | `Key` |
| `roles/assign` | `UserId`, `Role`, `[Name]` |
| `roles/remove-account`, `roles/reset-password` | `UserId` |
| `roles/create` | `Role`, `Grants`, `[Denies]`, `[AsksPassword]` |
| `roles/change` | `Role`, `Grants`, `[NewName]`, `[Denies]`, `[AsksPassword]` |
| `roles/delete` | `Role` |
