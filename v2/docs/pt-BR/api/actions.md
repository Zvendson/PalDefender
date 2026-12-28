# Ações

Estes endereços fazem alguma coisa. Use `POST` e envie os campos em JSON. Os campos entre colchetes são opcionais.

- `Player` é um UserId, um PlayerUId ou o nome de alguém que está online.
- Em vez de `Player`, a maioria das ações sobre jogadores aceita `Players`: uma lista de até 100, ou `"Online"` para todos que estão online. A resposta traz uma linha para cada um em `Results`.
- `By` é um jogador online em cuja posição a ação é feita, para as ações que precisam de um local.
- `"WhenTheyJoin": true` transforma o que você dá em um presente para um jogador que está offline.

## Dar e tirar {#give}

| Endereço | Campos |
| --- | --- |
| `players/give-item` | `Player`, `Item`, `Amount` |
| `players/give-items` | `Player`, `Items`: `[{"Item": "Wood", "Count": 5}]` |
| `players/give-pal` | `Player`, `NewPal` |
| `players/give-egg` | `Player`, `Item` (o ovo), `NewPal` |
| `players/give-pal-templates` | `Player`, `PalTemplates` (uma lista de nomes de arquivos) |
| `players/give-kit` | `Player`, `Kit` |
| `players/give-exp`, `players/set-money` | `Player`, `Amount` |
| `players/set-relic` | `Player`, `Relic`, `Amount` |
| `players/change-status-points`, `players/change-technology-points`, `players/change-ancient-points` | `Player`, `Amount` (um valor negativo tira) |
| `players/learn-technology`, `players/forget-technology` | `Player`, `Technology` |
| `players/delete-item` | `Player`, `Container`, `Slot`, `Item`, `Amount`, como no perfil |
| `players/delete-items` | `Player`, `Slots`: uma lista com os mesmos campos, no máximo 200 |
| `players/delete-pal` | `Player`, `Pal` (o id dele no perfil) |
| `undo/apply` | `Undo` (o número) |
| `gifts/cancel` | `Gift` (o número) |

`NewPal` só precisa de `Species`. Também aceita `Level`, `Rank`, `Gender`, `Souls`, `Talents`, `Lucky` e `Nickname`.

## Moderação {#moderation}

| Endereço | Campos |
| --- | --- |
| `players/kick` | `Player`, `Reason` |
| `players/ban` | `Player`, `Reason`, `[Minutes]` (sem ele, é para sempre) |
| `players/unban` | `Player`, `Reason` |
| `bans/add`, `bans/remove` | `UserId`, `[Minutes]` ao adicionar |
| `bans/add-ip`, `bans/remove-ip` | `Address`, `[Minutes]` ao adicionar |
| `bans/lift` | `UserId` ou `Address`, `[Reason]` |
| `bans/save-reason`, `bans/delete-reason` | `Reason` |
| `players/warn`, `players/add-note` | `Player`, `Text` |
| `players/delete-note` | `Player`, `Note` (o número) |
| `players/hurt` | `Player`, `Amount`, `[Percent]`, `[IgnoreShield]`, `[LeaveAlive]`, `[Cause]`, `[Attacker]` |
| `players/kill` | `Player`, `[KeepItems]`, `[Cause]`, `[Attacker]` |
| `reports/take`, `reports/reopen` | `Report` (o número) |
| `reports/close` | `Report`, `[Text]` |
| `whitelist/add`, `whitelist/remove` | `Entry`: um UserId, um endereço IP ou um padrão |
| `whitelist/switch` | `On` |

`Cause` é `Attack`, `Fall`, `Poison`, `Burn`, `Drown` ou `Temperature`.

## Mensagens {#messages}

| Endereço | Campos |
| --- | --- |
| `messages/broadcast` | `Text`: uma linha no chat para todos |
| `messages/alert` | `Text`: um aviso grande para todos |
| `messages/send` | `Player`, `Text`, `[AsNotice]` ou `[AsAlert]` |
| `messages/send-as` | `UserIDs`, `Message`, `SendType` |
| `staff-chat/write` | `Text` |

`SendType` é `PlayerChat`, `PlayerGuildChat`, `PlayerGlobalChat`, `PlayerLogNormal`, `PlayerLogImportant`, `PlayerLogVeryImportant` ou `PlayerAlert`.

![Um alerta no jogo](../../assets/server/alert.webp)

## Teleporte {#teleport}

| Endereço | Campos |
| --- | --- |
| `players/teleport-to`, `players/bring` | `Player`, `By` |
| `map/teleport-to-base` | `Base`, `By` |
| `map/teleport-to-point` | `Where`: `[x, y]` ou `[x, y, height]`, `By` |
| `map/go-back` | `By` |
| `players/watch`, `players/stop-watching` | `Player` (só para observar), `By` |

## Invocar {#spawn}

| Endereço | Campos |
| --- | --- |
| `creative/spawn-pal` | `NewPal`, `Amount`, `Spawn`, `By`, a menos que `Spawn` tenha `Where` |
| `creative/spawn-npc` | `Npc`, `Level`, `Amount`, `Spawn`, `By`, a menos que `Spawn` tenha `Where` |
| `creative/summon` | `Summon` (o arquivo) |
| `creative/save-kit` | `Kit`: `{"Name", "Items", "Pals"}` |
| `creative/delete-kit` | `Kit` |
| `oilrigs/reset` | `Rig` (`Lv30`, `Lv55`, `Lv60`, `All`), `[Part]` (`Everything`, `Cannons`, `GasTanks`, `Enemies`, `Helicopter`), `[Object]` |
| `oilrigs/restore-launchers` | |

`Spawn` aceita `Where`, `Scale`, `Uncapturable`, `NoDrops`, `StandsStill`, `BossBattle` e `BossName`.

## Guildas e bases {#guilds}

| Endereço | Campos |
| --- | --- |
| `guilds/create` | `Player` (o mestre), `Name` |
| `guilds/rename` | `Guild`, `Name` |
| `guilds/set-rank` | `Player`, `Guild`, `Rank` (`Master`, `SubMaster`, `Member`, `Guest`) |
| `guilds/join`, `guilds/leave` | `Player`, `Guild` |
| `guilds/add-item` | `Guild`, `Container`, `Item`, `Amount`, `By` |
| `guilds/delete-item` | `Guild`, `Container`, `Slot`, `Item`, `Amount` |
| `map/destroy-base` | `Base` |
| `map/destroy-building` | `Building` |
| `bases/store` | `Base`, `[Distance]` (metros ao redor dela, no máximo 500) |
| `bases/put-back` | `Stored` (o `Id`), `[Force]` |
| `bases/place-copy` | `Stored`, `Guild`, `Where` ou `By`, `[Turn]` (graus), `[WithItems]`, `[Force]` |
| `bases/delete-stored` | `Stored` |
| `bases/destroy-inactive` | `Bases` (até 200 ids), `Days` |
| `bases/stop-cleanup` | |

## Servidor {#server}

| Endereço | Campos |
| --- | --- |
| `zones/save`, `rules/save` | A [zona ou regra](../server/zones-and-rules.md). Sem número, uma nova é criada. |
| `zones/delete`, `zones/switch` | `Zone`, `On` para ligar ou desligar |
| `rules/delete`, `rules/switch` | `Rule`, `On` para ligar ou desligar |
| `events/save` | `Name`, `Enabled`, `Schedule`, `MinPlayers`, `Steps`, `[Event]` para alterar um existente |
| `events/delete`, `events/run` | `Event` |
| `events/switch` | `Event`, `On` |
| `settings/change` | `Changes`: uma lista de `Key`, `Now` e `[Was]` |
| `server/reload-config` | |
| `admins/invite` | `Role`, `UserId`, `Lifetime` |
| `admins/cancel-invite` | `InviteId` |
| `admins/revoke` | `Key` |
| `roles/assign` | `UserId`, `Role`, `[Name]` |
| `roles/remove-account`, `roles/reset-password` | `UserId` |
| `roles/create` | `Role`, `Grants`, `[Denies]`, `[AsksPassword]` |
| `roles/change` | `Role`, `Grants`, `[NewName]`, `[Denies]`, `[AsksPassword]` |
| `roles/delete` | `Role` |
