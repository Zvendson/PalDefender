# Azioni

Questi indirizzi fanno qualcosa. Usa `POST` e invia i campi come JSON. I campi tra parentesi quadre si possono omettere.

- `Player` è uno UserId, un PlayerUId o il nome di qualcuno online.
- Al posto di `Player`, la maggior parte delle azioni sui giocatori accetta `Players`: un elenco di 100 al massimo, oppure `"Online"` per tutti quelli online. La risposta ha una riga per ciascuno in `Results`.
- `By` è un giocatore online: l'azione avviene dove si trova lui, se ha bisogno di un luogo.
- `"WhenTheyJoin": true` trasforma ciò che dai in un regalo per un giocatore offline.

## Dare e togliere {#give}

| Indirizzo | Campi |
| --- | --- |
| `players/give-item` | `Player`, `Item`, `Amount` |
| `players/give-items` | `Player`, `Items`: `[{"Item": "Wood", "Count": 5}]` |
| `players/give-pal` | `Player`, `NewPal` |
| `players/give-egg` | `Player`, `Item` (l'uovo), `NewPal` |
| `players/give-pal-templates` | `Player`, `PalTemplates` (un elenco di nomi di file) |
| `players/give-kit` | `Player`, `Kit` |
| `players/give-exp`, `players/set-money` | `Player`, `Amount` |
| `players/set-relic` | `Player`, `Relic`, `Amount` |
| `players/change-status-points`, `players/change-technology-points`, `players/change-ancient-points` | `Player`, `Amount` (un valore negativo toglie) |
| `players/learn-technology`, `players/forget-technology` | `Player`, `Technology` |
| `players/delete-item` | `Player`, `Container`, `Slot`, `Item`, `Amount`, come nel profilo |
| `players/delete-items` | `Player`, `Slots`: un elenco degli stessi campi, 200 al massimo |
| `players/delete-pal` | `Player`, `Pal` (il suo id nel profilo) |
| `undo/apply` | `Undo` (il suo numero) |
| `gifts/cancel` | `Gift` (il suo numero) |

`NewPal` richiede solo `Species`. Accetta anche `Level`, `Rank`, `Gender`, `Souls`, `Talents`, `Lucky` e `Nickname`.

## Moderazione {#moderation}

| Indirizzo | Campi |
| --- | --- |
| `players/kick` | `Player`, `Reason` |
| `players/ban` | `Player`, `Reason`, `[Minutes]` (se manca, per sempre) |
| `players/unban` | `Player`, `Reason` |
| `bans/add`, `bans/remove` | `UserId`, `[Minutes]` per aggiungere |
| `bans/add-ip`, `bans/remove-ip` | `Address`, `[Minutes]` per aggiungere |
| `bans/lift` | `UserId` o `Address`, `[Reason]` |
| `bans/save-reason`, `bans/delete-reason` | `Reason` |
| `players/warn`, `players/add-note` | `Player`, `Text` |
| `players/delete-note` | `Player`, `Note` (il suo numero) |
| `players/hurt` | `Player`, `Amount`, `[Percent]`, `[IgnoreShield]`, `[LeaveAlive]`, `[Cause]`, `[Attacker]` |
| `players/kill` | `Player`, `[KeepItems]`, `[Cause]`, `[Attacker]` |
| `reports/take`, `reports/reopen` | `Report` (il suo numero) |
| `reports/close` | `Report`, `[Text]` |
| `whitelist/add`, `whitelist/remove` | `Entry`: uno UserId, un indirizzo IP o un modello |
| `whitelist/switch` | `On` |

`Cause` è `Attack`, `Fall`, `Poison`, `Burn`, `Drown` o `Temperature`.

## Messaggi {#messages}

| Indirizzo | Campi |
| --- | --- |
| `messages/broadcast` | `Text`: una riga nella chat per tutti |
| `messages/alert` | `Text`: un avviso grande per tutti |
| `messages/send` | `Player`, `Text`, `[AsNotice]` o `[AsAlert]` |
| `messages/send-as` | `UserIDs`, `Message`, `SendType` |
| `staff-chat/write` | `Text` |

`SendType` è `PlayerChat`, `PlayerGuildChat`, `PlayerGlobalChat`, `PlayerLogNormal`, `PlayerLogImportant`, `PlayerLogVeryImportant` o `PlayerAlert`.

![Un messaggio di allerta nel gioco](../../assets/server/alert.webp)

## Teletrasporto {#teleport}

| Indirizzo | Campi |
| --- | --- |
| `players/teleport-to`, `players/bring` | `Player`, `By` |
| `map/teleport-to-base` | `Base`, `By` |
| `map/teleport-to-point` | `Where`: `[x, y]` o `[x, y, height]`, `By` |
| `map/go-back` | `By` |
| `players/watch`, `players/stop-watching` | `Player` (solo per osservare), `By` |

## Generare {#spawn}

| Indirizzo | Campi |
| --- | --- |
| `creative/spawn-pal` | `NewPal`, `Amount`, `Spawn`, `By`, a meno che `Spawn` non abbia `Where` |
| `creative/spawn-npc` | `Npc`, `Level`, `Amount`, `Spawn`, `By`, a meno che `Spawn` non abbia `Where` |
| `creative/summon` | `Summon` (il file) |
| `creative/save-kit` | `Kit`: `{"Name", "Items", "Pals"}` |
| `creative/delete-kit` | `Kit` |
| `oilrigs/reset` | `Rig` (`Lv30`, `Lv55`, `Lv60`, `All`), `[Part]` (`Everything`, `Cannons`, `GasTanks`, `Enemies`, `Helicopter`), `[Object]` |
| `oilrigs/restore-launchers` | |

`Spawn` accetta `Where`, `Scale`, `Uncapturable`, `NoDrops`, `StandsStill`, `BossBattle` e `BossName`.

## Gilde e basi {#guilds}

| Indirizzo | Campi |
| --- | --- |
| `guilds/create` | `Player` (il suo capo), `Name` |
| `guilds/rename` | `Guild`, `Name` |
| `guilds/set-rank` | `Player`, `Guild`, `Rank` (`Master`, `SubMaster`, `Member`, `Guest`) |
| `guilds/join`, `guilds/leave` | `Player`, `Guild` |
| `guilds/add-item` | `Guild`, `Container`, `Item`, `Amount`, `By` |
| `guilds/delete-item` | `Guild`, `Container`, `Slot`, `Item`, `Amount` |
| `map/destroy-base` | `Base` |
| `map/destroy-building` | `Building` |
| `bases/store` | `Base`, `[Distance]` (metri intorno alla base, 500 al massimo) |
| `bases/put-back` | `Stored` (il suo `Id`), `[Force]` |
| `bases/place-copy` | `Stored`, `Guild`, `Where` o `By`, `[Turn]` (gradi), `[WithItems]`, `[Force]` |
| `bases/delete-stored` | `Stored` |
| `bases/destroy-inactive` | `Bases` (fino a 200 id), `Days` |
| `bases/stop-cleanup` | |

## Server {#server}

| Indirizzo | Campi |
| --- | --- |
| `zones/save`, `rules/save` | La [zona o regola](../server/zones-and-rules.md). Senza un numero ne crea una nuova. |
| `zones/delete`, `zones/switch` | `Zone`, `On` per attivarla o disattivarla |
| `rules/delete`, `rules/switch` | `Rule`, `On` per attivarla o disattivarla |
| `events/save` | `Name`, `Enabled`, `Schedule`, `MinPlayers`, `Steps`, `[Event]` per modificarne uno |
| `events/delete`, `events/run` | `Event` |
| `events/switch` | `Event`, `On` |
| `settings/change` | `Changes`: un elenco di `Key`, `Now` e `[Was]` |
| `server/reload-config` | |
| `admins/invite` | `Role`, `UserId`, `Lifetime` |
| `admins/cancel-invite` | `InviteId` |
| `admins/revoke` | `Key` |
| `roles/assign` | `UserId`, `Role`, `[Name]` |
| `roles/remove-account`, `roles/reset-password` | `UserId` |
| `roles/create` | `Role`, `Grants`, `[Denies]`, `[AsksPassword]` |
| `roles/change` | `Role`, `Grants`, `[NewName]`, `[Denies]`, `[AsksPassword]` |
| `roles/delete` | `Role` |
