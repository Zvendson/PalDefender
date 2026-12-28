# Działania

Te adresy coś wykonują. Użyj `POST` i wyślij pola jako JSON. Pola w nawiasach kwadratowych możesz pominąć.

- `Player` to UserId, PlayerUId albo nazwa kogoś, kto jest online.
- Zamiast `Player` większość działań na graczach przyjmuje `Players`: listę do 100 graczy albo `"Online"`, czyli wszystkich online. Odpowiedź zawiera w `Results` osobny wiersz dla każdego z nich.
- `By` to gracz online, w którego miejscu działanie się odbywa. Potrzebują go działania, które wymagają miejsca.
- `"WhenTheyJoin": true` zamienia to, co dajesz, w prezent dla gracza, który jest offline.

## Dawanie i zabieranie {#give}

| Adres | Pola |
| --- | --- |
| `players/give-item` | `Player`, `Item`, `Amount` |
| `players/give-items` | `Player`, `Items`: `[{"Item": "Wood", "Count": 5}]` |
| `players/give-pal` | `Player`, `NewPal` |
| `players/give-egg` | `Player`, `Item` (jajo), `NewPal` |
| `players/give-pal-templates` | `Player`, `PalTemplates` (lista nazw plików) |
| `players/give-kit` | `Player`, `Kit` |
| `players/give-exp`, `players/set-money` | `Player`, `Amount` |
| `players/set-relic` | `Player`, `Relic`, `Amount` |
| `players/change-status-points`, `players/change-technology-points`, `players/change-ancient-points` | `Player`, `Amount` (wartość ujemna zabiera) |
| `players/learn-technology`, `players/forget-technology` | `Player`, `Technology` |
| `players/delete-item` | `Player`, `Container`, `Slot`, `Item`, `Amount`, tak jak w profilu |
| `players/delete-items` | `Player`, `Slots`: lista takich samych wpisów, najwyżej 200 |
| `players/delete-pal` | `Player`, `Pal` (jego id z profilu) |
| `undo/apply` | `Undo` (numer wpisu) |
| `gifts/cancel` | `Gift` (numer prezentu) |

`NewPal` wymaga tylko `Species`. Przyjmuje też `Level`, `Rank`, `Gender`, `Souls`, `Talents`, `Lucky` i `Nickname`.

## Moderacja {#moderation}

| Adres | Pola |
| --- | --- |
| `players/kick` | `Player`, `Reason` |
| `players/ban` | `Player`, `Reason`, `[Minutes]` (bez tego pola na stałe) |
| `players/unban` | `Player`, `Reason` |
| `bans/add`, `bans/remove` | `UserId`, `[Minutes]` przy dodawaniu |
| `bans/add-ip`, `bans/remove-ip` | `Address`, `[Minutes]` przy dodawaniu |
| `bans/lift` | `UserId` lub `Address`, `[Reason]` |
| `bans/save-reason`, `bans/delete-reason` | `Reason` |
| `players/warn`, `players/add-note` | `Player`, `Text` |
| `players/delete-note` | `Player`, `Note` (numer notatki) |
| `players/hurt` | `Player`, `Amount`, `[Percent]`, `[IgnoreShield]`, `[LeaveAlive]`, `[Cause]`, `[Attacker]` |
| `players/kill` | `Player`, `[KeepItems]`, `[Cause]`, `[Attacker]` |
| `reports/take`, `reports/reopen` | `Report` (numer zgłoszenia) |
| `reports/close` | `Report`, `[Text]` |
| `whitelist/add`, `whitelist/remove` | `Entry`: UserId, adres IP lub wzorzec |
| `whitelist/switch` | `On` |

`Cause` to `Attack`, `Fall`, `Poison`, `Burn`, `Drown` lub `Temperature`.

## Wiadomości {#messages}

| Adres | Pola |
| --- | --- |
| `messages/broadcast` | `Text`: wiadomość na czacie dla wszystkich |
| `messages/alert` | `Text`: duże ogłoszenie dla wszystkich |
| `messages/send` | `Player`, `Text`, `[AsNotice]` lub `[AsAlert]` |
| `messages/send-as` | `UserIDs`, `Message`, `SendType` |
| `staff-chat/write` | `Text` |

`SendType` to `PlayerChat`, `PlayerGuildChat`, `PlayerGlobalChat`, `PlayerLogNormal`, `PlayerLogImportant`, `PlayerLogVeryImportant` lub `PlayerAlert`.

![Alert w grze](../../assets/server/alert.webp)

## Teleportacja {#teleport}

| Adres | Pola |
| --- | --- |
| `players/teleport-to`, `players/bring` | `Player`, `By` |
| `map/teleport-to-base` | `Base`, `By` |
| `map/teleport-to-point` | `Where`: `[x, y]` lub `[x, y, height]`, `By` |
| `map/go-back` | `By` |
| `players/watch`, `players/stop-watching` | `Player` (tylko do obserwowania), `By` |

## Przywoływanie na mapę {#spawn}

| Adres | Pola |
| --- | --- |
| `creative/spawn-pal` | `NewPal`, `Amount`, `Spawn`, `By`, chyba że `Spawn` zawiera `Where` |
| `creative/spawn-npc` | `Npc`, `Level`, `Amount`, `Spawn`, `By`, chyba że `Spawn` zawiera `Where` |
| `creative/summon` | `Summon` (plik) |
| `creative/save-kit` | `Kit`: `{"Name", "Items", "Pals"}` |
| `creative/delete-kit` | `Kit` |
| `oilrigs/reset` | `Rig` (`Lv30`, `Lv55`, `Lv60`, `All`), `[Part]` (`Everything`, `Cannons`, `GasTanks`, `Enemies`, `Helicopter`), `[Object]` |
| `oilrigs/restore-launchers` | |

`Spawn` przyjmuje `Where`, `Scale`, `Uncapturable`, `NoDrops`, `StandsStill`, `BossBattle` i `BossName`.

## Gildie i bazy {#guilds}

| Adres | Pola |
| --- | --- |
| `guilds/create` | `Player` (mistrz gildii), `Name` |
| `guilds/rename` | `Guild`, `Name` |
| `guilds/set-rank` | `Player`, `Guild`, `Rank` (`Master`, `SubMaster`, `Member`, `Guest`) |
| `guilds/join`, `guilds/leave` | `Player`, `Guild` |
| `guilds/add-item` | `Guild`, `Container`, `Item`, `Amount`, `By` |
| `guilds/delete-item` | `Guild`, `Container`, `Slot`, `Item`, `Amount` |
| `map/destroy-base` | `Base` |
| `map/destroy-building` | `Building` |
| `bases/store` | `Base`, `[Distance]` (metry wokół bazy, najwyżej 500) |
| `bases/put-back` | `Stored` (`Id` zachowanej bazy), `[Force]` |
| `bases/place-copy` | `Stored`, `Guild`, `Where` lub `By`, `[Turn]` (stopnie), `[WithItems]`, `[Force]` |
| `bases/delete-stored` | `Stored` |
| `bases/destroy-inactive` | `Bases` (do 200 id), `Days` |
| `bases/stop-cleanup` | |

## Serwer {#server}

| Adres | Pola |
| --- | --- |
| `zones/save`, `rules/save` | [Strefa lub zasada](../server/zones-and-rules.md). Bez numeru powstaje nowa. |
| `zones/delete`, `zones/switch` | `Zone`, `On` do przełączania |
| `rules/delete`, `rules/switch` | `Rule`, `On` do przełączania |
| `events/save` | `Name`, `Enabled`, `Schedule`, `MinPlayers`, `Steps`, `[Event]`, aby zmienić istniejące wydarzenie |
| `events/delete`, `events/run` | `Event` |
| `events/switch` | `Event`, `On` |
| `settings/change` | `Changes`: lista z `Key`, `Now` i `[Was]` |
| `server/reload-config` | |
| `admins/invite` | `Role`, `UserId`, `Lifetime` |
| `admins/cancel-invite` | `InviteId` |
| `admins/revoke` | `Key` |
| `roles/assign` | `UserId`, `Role`, `[Name]` |
| `roles/remove-account`, `roles/reset-password` | `UserId` |
| `roles/create` | `Role`, `Grants`, `[Denies]`, `[AsksPassword]` |
| `roles/change` | `Role`, `Grants`, `[NewName]`, `[Denies]`, `[AsksPassword]` |
| `roles/delete` | `Role` |
