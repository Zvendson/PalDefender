# Eylemler

Bu adresler bir işlem yapar. `POST` kullanın ve alanları JSON olarak gönderin. Köşeli parantez içindeki alanlar isteğe bağlıdır.

- `Player` bir UserId, bir PlayerUId veya çevrimiçi birinin adıdır.
- Oyuncularla ilgili çoğu eylem `Player` yerine `Players` alanını da kabul eder: en fazla 100 oyuncudan oluşan bir liste veya çevrimiçi herkes için `"Online"`. Yanıtta `Results` içinde her biri için bir satır bulunur.
- `By`, yer gerektiren eylemlerde işlemin kimin bulunduğu yerde yapılacağını belirten çevrimiçi oyuncudur.
- `"WhenTheyJoin": true`, verdiğiniz şeyi çevrimdışı bir oyuncu için hediyeye dönüştürür.

## Verme ve alma {#give}

| Adres | Alanlar |
| --- | --- |
| `players/give-item` | `Player`, `Item`, `Amount` |
| `players/give-items` | `Player`, `Items`: `[{"Item": "Wood", "Count": 5}]` |
| `players/give-pal` | `Player`, `NewPal` |
| `players/give-egg` | `Player`, `Item` (yumurta), `NewPal` |
| `players/give-pal-templates` | `Player`, `PalTemplates` (dosya adlarından oluşan bir liste) |
| `players/give-kit` | `Player`, `Kit` |
| `players/give-exp`, `players/set-money` | `Player`, `Amount` |
| `players/set-relic` | `Player`, `Relic`, `Amount` |
| `players/change-status-points`, `players/change-technology-points`, `players/change-ancient-points` | `Player`, `Amount` (eksi değer geri alır) |
| `players/learn-technology`, `players/forget-technology` | `Player`, `Technology` |
| `players/delete-item` | `Player`, `Container`, `Slot`, `Item`, `Amount`, profilde göründüğü gibi |
| `players/delete-items` | `Player`, `Slots`: aynı alanlardan oluşan bir liste, en fazla 200 |
| `players/delete-pal` | `Player`, `Pal` (profildeki kimliği) |
| `undo/apply` | `Undo` (numarası) |
| `gifts/cancel` | `Gift` (numarası) |

`NewPal` için yalnızca `Species` gereklidir. `Level`, `Rank`, `Gender`, `Souls`, `Talents`, `Lucky` ve `Nickname` alanlarını da kabul eder.

## Moderasyon {#moderation}

| Adres | Alanlar |
| --- | --- |
| `players/kick` | `Player`, `Reason` |
| `players/ban` | `Player`, `Reason`, `[Minutes]` (yazılmazsa kalıcıdır) |
| `players/unban` | `Player`, `Reason` |
| `bans/add`, `bans/remove` | `UserId`, eklerken `[Minutes]` |
| `bans/add-ip`, `bans/remove-ip` | `Address`, eklerken `[Minutes]` |
| `bans/lift` | `UserId` veya `Address`, `[Reason]` |
| `bans/save-reason`, `bans/delete-reason` | `Reason` |
| `players/warn`, `players/add-note` | `Player`, `Text` |
| `players/delete-note` | `Player`, `Note` (numarası) |
| `players/hurt` | `Player`, `Amount`, `[Percent]`, `[IgnoreShield]`, `[LeaveAlive]`, `[Cause]`, `[Attacker]` |
| `players/kill` | `Player`, `[KeepItems]`, `[Cause]`, `[Attacker]` |
| `reports/take`, `reports/reopen` | `Report` (numarası) |
| `reports/close` | `Report`, `[Text]` |
| `whitelist/add`, `whitelist/remove` | `Entry`: bir UserId, bir IP adresi veya bir kalıp |
| `whitelist/switch` | `On` |

`Cause` şunlardan biridir: `Attack`, `Fall`, `Poison`, `Burn`, `Drown` veya `Temperature`.

## Mesajlar {#messages}

| Adres | Alanlar |
| --- | --- |
| `messages/broadcast` | `Text`: sohbette herkese görünen bir satır |
| `messages/alert` | `Text`: herkese görünen büyük bir duyuru |
| `messages/send` | `Player`, `Text`, `[AsNotice]` veya `[AsAlert]` |
| `messages/send-as` | `UserIDs`, `Message`, `SendType` |
| `staff-chat/write` | `Text` |

`SendType` şunlardan biridir: `PlayerChat`, `PlayerGuildChat`, `PlayerGlobalChat`, `PlayerLogNormal`, `PlayerLogImportant`, `PlayerLogVeryImportant` veya `PlayerAlert`.

![Oyundaki bir uyarı](../../assets/server/alert.webp)

## Işınlama {#teleport}

| Adres | Alanlar |
| --- | --- |
| `players/teleport-to`, `players/bring` | `Player`, `By` |
| `map/teleport-to-base` | `Base`, `By` |
| `map/teleport-to-point` | `Where`: `[x, y]` veya `[x, y, height]`, `By` |
| `map/go-back` | `By` |
| `players/watch`, `players/stop-watching` | `Player` (yalnızca izlemek için), `By` |

## Çağırma {#spawn}

| Adres | Alanlar |
| --- | --- |
| `creative/spawn-pal` | `NewPal`, `Amount`, `Spawn` ve `Spawn` içinde `Where` yoksa `By` |
| `creative/spawn-npc` | `Npc`, `Level`, `Amount`, `Spawn` ve `Spawn` içinde `Where` yoksa `By` |
| `creative/summon` | `Summon` (dosya) |
| `creative/save-kit` | `Kit`: `{"Name", "Items", "Pals"}` |
| `creative/delete-kit` | `Kit` |
| `oilrigs/reset` | `Rig` (`Lv30`, `Lv55`, `Lv60`, `All`), `[Part]` (`Everything`, `Cannons`, `GasTanks`, `Enemies`, `Helicopter`), `[Object]` |
| `oilrigs/restore-launchers` | |

`Spawn` şu alanları kabul eder: `Where`, `Scale`, `Uncapturable`, `NoDrops`, `StandsStill`, `BossBattle` ve `BossName`.

## Loncalar ve üsler {#guilds}

| Adres | Alanlar |
| --- | --- |
| `guilds/create` | `Player` (lonca lideri), `Name` |
| `guilds/rename` | `Guild`, `Name` |
| `guilds/set-rank` | `Player`, `Guild`, `Rank` (`Master`, `SubMaster`, `Member`, `Guest`) |
| `guilds/join`, `guilds/leave` | `Player`, `Guild` |
| `guilds/add-item` | `Guild`, `Container`, `Item`, `Amount`, `By` |
| `guilds/delete-item` | `Guild`, `Container`, `Slot`, `Item`, `Amount` |
| `map/destroy-base` | `Base` |
| `map/destroy-building` | `Building` |
| `bases/store` | `Base`, `[Distance]` (çevresindeki metre, en fazla 500) |
| `bases/put-back` | `Stored` (kaydın `Id` değeri), `[Force]` |
| `bases/place-copy` | `Stored`, `Guild`, `Where` veya `By`, `[Turn]` (derece), `[WithItems]`, `[Force]` |
| `bases/delete-stored` | `Stored` |
| `bases/destroy-inactive` | `Bases` (en fazla 200 kimlik), `Days` |
| `bases/stop-cleanup` | |

## Sunucu {#server}

| Adres | Alanlar |
| --- | --- |
| `zones/save`, `rules/save` | [Bölge veya kural](../server/zones-and-rules.md). Numara yazılmazsa yenisi oluşturulur. |
| `zones/delete`, `zones/switch` | `Zone`, açıp kapatmak için `On` |
| `rules/delete`, `rules/switch` | `Rule`, açıp kapatmak için `On` |
| `events/save` | `Name`, `Enabled`, `Schedule`, `MinPlayers`, `Steps`, var olan birini değiştirmek için `[Event]` |
| `events/delete`, `events/run` | `Event` |
| `events/switch` | `Event`, `On` |
| `settings/change` | `Changes`: `Key`, `Now` ve `[Was]` alanlarından oluşan bir liste |
| `server/reload-config` | |
| `admins/invite` | `Role`, `UserId`, `Lifetime` |
| `admins/cancel-invite` | `InviteId` |
| `admins/revoke` | `Key` |
| `roles/assign` | `UserId`, `Role`, `[Name]` |
| `roles/remove-account`, `roles/reset-password` | `UserId` |
| `roles/create` | `Role`, `Grants`, `[Denies]`, `[AsksPassword]` |
| `roles/change` | `Role`, `Grants`, `[NewName]`, `[Denies]`, `[AsksPassword]` |
| `roles/delete` | `Role` |
