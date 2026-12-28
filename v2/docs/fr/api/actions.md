# Actions

Ces adresses font quelque chose. Utilisez `POST` et envoyez les champs en JSON. Les champs entre crochets sont facultatifs.

- `Player` est un UserId, un PlayerUId ou le nom d'une personne en ligne.
- Au lieu de `Player`, la plupart des actions sur les joueurs acceptent `Players` : une liste de 100 joueurs au plus, ou `"Online"` pour tous les joueurs en ligne. La réponse contient alors une ligne pour chacun dans `Results`.
- `By` est un joueur en ligne à la place duquel l'action est faite, pour les actions qui ont besoin d'un lieu.
- `"WhenTheyJoin": true` transforme ce que vous donnez en cadeau pour un joueur hors ligne.

## Donner et retirer {#give}

| Adresse | Champs |
| --- | --- |
| `players/give-item` | `Player`, `Item`, `Amount` |
| `players/give-items` | `Player`, `Items`: `[{"Item": "Wood", "Count": 5}]` |
| `players/give-pal` | `Player`, `NewPal` |
| `players/give-egg` | `Player`, `Item` (l'œuf), `NewPal` |
| `players/give-pal-templates` | `Player`, `PalTemplates` (une liste de noms de fichiers) |
| `players/give-kit` | `Player`, `Kit` |
| `players/give-exp`, `players/set-money` | `Player`, `Amount` |
| `players/set-relic` | `Player`, `Relic`, `Amount` |
| `players/change-status-points`, `players/change-technology-points`, `players/change-ancient-points` | `Player`, `Amount` (une valeur négative retire) |
| `players/learn-technology`, `players/forget-technology` | `Player`, `Technology` |
| `players/delete-item` | `Player`, `Container`, `Slot`, `Item`, `Amount`, comme dans le profil |
| `players/delete-items` | `Player`, `Slots` : une liste des mêmes champs, 200 au plus |
| `players/delete-pal` | `Player`, `Pal` (son identifiant dans le profil) |
| `undo/apply` | `Undo` (son numéro) |
| `gifts/cancel` | `Gift` (son numéro) |

`NewPal` n'a besoin que de `Species`. Il accepte aussi `Level`, `Rank`, `Gender`, `Souls`, `Talents`, `Lucky` et `Nickname`.

## Modération {#moderation}

| Adresse | Champs |
| --- | --- |
| `players/kick` | `Player`, `Reason` |
| `players/ban` | `Player`, `Reason`, `[Minutes]` (définitif si absent) |
| `players/unban` | `Player`, `Reason` |
| `bans/add`, `bans/remove` | `UserId`, `[Minutes]` pour ajouter |
| `bans/add-ip`, `bans/remove-ip` | `Address`, `[Minutes]` pour ajouter |
| `bans/lift` | `UserId` ou `Address`, `[Reason]` |
| `bans/save-reason`, `bans/delete-reason` | `Reason` |
| `players/warn`, `players/add-note` | `Player`, `Text` |
| `players/delete-note` | `Player`, `Note` (son numéro) |
| `players/hurt` | `Player`, `Amount`, `[Percent]`, `[IgnoreShield]`, `[LeaveAlive]`, `[Cause]`, `[Attacker]` |
| `players/kill` | `Player`, `[KeepItems]`, `[Cause]`, `[Attacker]` |
| `reports/take`, `reports/reopen` | `Report` (son numéro) |
| `reports/close` | `Report`, `[Text]` |
| `whitelist/add`, `whitelist/remove` | `Entry` : un UserId, une adresse IP ou un modèle |
| `whitelist/switch` | `On` |

`Cause` vaut `Attack`, `Fall`, `Poison`, `Burn`, `Drown` ou `Temperature`.

## Messages {#messages}

| Adresse | Champs |
| --- | --- |
| `messages/broadcast` | `Text` : une ligne dans le tchat pour tout le monde |
| `messages/alert` | `Text` : une grande annonce pour tout le monde |
| `messages/send` | `Player`, `Text`, `[AsNotice]` ou `[AsAlert]` |
| `messages/send-as` | `UserIDs`, `Message`, `SendType` |
| `staff-chat/write` | `Text` |

`SendType` vaut `PlayerChat`, `PlayerGuildChat`, `PlayerGlobalChat`, `PlayerLogNormal`, `PlayerLogImportant`, `PlayerLogVeryImportant` ou `PlayerAlert`.

![Une alerte dans le jeu](../../assets/server/alert.webp)

## Téléportation {#teleport}

| Adresse | Champs |
| --- | --- |
| `players/teleport-to`, `players/bring` | `Player`, `By` |
| `map/teleport-to-base` | `Base`, `By` |
| `map/teleport-to-point` | `Where` : `[x, y]` ou `[x, y, height]`, `By` |
| `map/go-back` | `By` |
| `players/watch`, `players/stop-watching` | `Player` (seulement pour observer), `By` |

## Faire apparaître {#spawn}

| Adresse | Champs |
| --- | --- |
| `creative/spawn-pal` | `NewPal`, `Amount`, `Spawn`, `By` sauf si `Spawn` contient `Where` |
| `creative/spawn-npc` | `Npc`, `Level`, `Amount`, `Spawn`, `By` sauf si `Spawn` contient `Where` |
| `creative/summon` | `Summon` (le fichier) |
| `creative/save-kit` | `Kit`: `{"Name", "Items", "Pals"}` |
| `creative/delete-kit` | `Kit` |
| `oilrigs/reset` | `Rig` (`Lv30`, `Lv55`, `Lv60`, `All`), `[Part]` (`Everything`, `Cannons`, `GasTanks`, `Enemies`, `Helicopter`), `[Object]` |
| `oilrigs/restore-launchers` | |

`Spawn` accepte `Where`, `Scale`, `Uncapturable`, `NoDrops`, `StandsStill`, `BossBattle` et `BossName`.

## Guildes et bases {#guilds}

| Adresse | Champs |
| --- | --- |
| `guilds/create` | `Player` (son maître), `Name` |
| `guilds/rename` | `Guild`, `Name` |
| `guilds/set-rank` | `Player`, `Guild`, `Rank` (`Master`, `SubMaster`, `Member`, `Guest`) |
| `guilds/join`, `guilds/leave` | `Player`, `Guild` |
| `guilds/add-item` | `Guild`, `Container`, `Item`, `Amount`, `By` |
| `guilds/delete-item` | `Guild`, `Container`, `Slot`, `Item`, `Amount` |
| `map/destroy-base` | `Base` |
| `map/destroy-building` | `Building` |
| `bases/store` | `Base`, `[Distance]` (en mètres autour d'elle, 500 au plus) |
| `bases/put-back` | `Stored` (son `Id`), `[Force]` |
| `bases/place-copy` | `Stored`, `Guild`, `Where` ou `By`, `[Turn]` (en degrés), `[WithItems]`, `[Force]` |
| `bases/delete-stored` | `Stored` |
| `bases/destroy-inactive` | `Bases` (jusqu'à 200 identifiants), `Days` |
| `bases/stop-cleanup` | |

## Serveur {#server}

| Adresse | Champs |
| --- | --- |
| `zones/save`, `rules/save` | La [zone ou la règle](../server/zones-and-rules.md). Sans numéro, elle est créée. |
| `zones/delete`, `zones/switch` | `Zone`, `On` pour activer ou désactiver |
| `rules/delete`, `rules/switch` | `Rule`, `On` pour activer ou désactiver |
| `events/save` | `Name`, `Enabled`, `Schedule`, `MinPlayers`, `Steps`, `[Event]` pour en modifier un |
| `events/delete`, `events/run` | `Event` |
| `events/switch` | `Event`, `On` |
| `settings/change` | `Changes` : une liste de `Key`, `Now` et `[Was]` |
| `server/reload-config` | |
| `admins/invite` | `Role`, `UserId`, `Lifetime` |
| `admins/cancel-invite` | `InviteId` |
| `admins/revoke` | `Key` |
| `roles/assign` | `UserId`, `Role`, `[Name]` |
| `roles/remove-account`, `roles/reset-password` | `UserId` |
| `roles/create` | `Role`, `Grants`, `[Denies]`, `[AsksPassword]` |
| `roles/change` | `Role`, `Grants`, `[NewName]`, `[Denies]`, `[AsksPassword]` |
| `roles/delete` | `Role` |
