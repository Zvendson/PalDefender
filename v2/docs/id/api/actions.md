# Tindakan

Alamat-alamat ini melakukan sesuatu. Pakai `POST` dan kirim kolomnya sebagai JSON. Kolom dalam kurung siku boleh dikosongkan.

- `Player` adalah UserId, PlayerUId, atau nama pemain yang sedang online.
- Sebagai ganti `Player`, kebanyakan tindakan pada pemain menerima `Players`: daftar berisi hingga 100 pemain, atau `"Online"` untuk semua yang online. Jawabannya memuat satu baris untuk tiap pemain di `Results`.
- `By` adalah pemain online yang posisinya dipakai, untuk tindakan yang membutuhkan tempat.
- `"WhenTheyJoin": true` mengubah pemberian menjadi hadiah untuk pemain yang sedang offline.

## Memberi dan mengambil {#give}

| Alamat | Kolom |
| --- | --- |
| `players/give-item` | `Player`, `Item`, `Amount` |
| `players/give-items` | `Player`, `Items`: `[{"Item": "Wood", "Count": 5}]` |
| `players/give-pal` | `Player`, `NewPal` |
| `players/give-egg` | `Player`, `Item` (telurnya), `NewPal` |
| `players/give-pal-templates` | `Player`, `PalTemplates` (daftar nama berkas) |
| `players/give-kit` | `Player`, `Kit` |
| `players/give-exp`, `players/set-money` | `Player`, `Amount` |
| `players/set-relic` | `Player`, `Relic`, `Amount` |
| `players/change-status-points`, `players/change-technology-points`, `players/change-ancient-points` | `Player`, `Amount` (angka negatif untuk mengurangi) |
| `players/learn-technology`, `players/forget-technology` | `Player`, `Technology` |
| `players/delete-item` | `Player`, `Container`, `Slot`, `Item`, `Amount`, seperti di profil |
| `players/delete-items` | `Player`, `Slots`: daftar dengan isi yang sama, paling banyak 200 |
| `players/delete-pal` | `Player`, `Pal` (id-nya di profil) |
| `undo/apply` | `Undo` (nomornya) |
| `gifts/cancel` | `Gift` (nomornya) |

`NewPal` hanya membutuhkan `Species`. Bisa juga ditambah `Level`, `Rank`, `Gender`, `Souls`, `Talents`, `Lucky`, dan `Nickname`.

## Moderasi {#moderation}

| Alamat | Kolom |
| --- | --- |
| `players/kick` | `Player`, `Reason` |
| `players/ban` | `Player`, `Reason`, `[Minutes]` (tanpa ini berlaku selamanya) |
| `players/unban` | `Player`, `Reason` |
| `bans/add`, `bans/remove` | `UserId`, `[Minutes]` saat menambahkan |
| `bans/add-ip`, `bans/remove-ip` | `Address`, `[Minutes]` saat menambahkan |
| `bans/lift` | `UserId` atau `Address`, `[Reason]` |
| `bans/save-reason`, `bans/delete-reason` | `Reason` |
| `players/warn`, `players/add-note` | `Player`, `Text` |
| `players/delete-note` | `Player`, `Note` (nomornya) |
| `players/hurt` | `Player`, `Amount`, `[Percent]`, `[IgnoreShield]`, `[LeaveAlive]`, `[Cause]`, `[Attacker]` |
| `players/kill` | `Player`, `[KeepItems]`, `[Cause]`, `[Attacker]` |
| `reports/take`, `reports/reopen` | `Report` (nomornya) |
| `reports/close` | `Report`, `[Text]` |
| `whitelist/add`, `whitelist/remove` | `Entry`: UserId, alamat IP, atau pola |
| `whitelist/switch` | `On` |

`Cause` adalah `Attack`, `Fall`, `Poison`, `Burn`, `Drown`, atau `Temperature`.

## Pesan {#messages}

| Alamat | Kolom |
| --- | --- |
| `messages/broadcast` | `Text`: satu baris di obrolan untuk semua orang |
| `messages/alert` | `Text`: pengumuman besar untuk semua orang |
| `messages/send` | `Player`, `Text`, `[AsNotice]` atau `[AsAlert]` |
| `messages/send-as` | `UserIDs`, `Message`, `SendType` |
| `staff-chat/write` | `Text` |

`SendType` adalah `PlayerChat`, `PlayerGuildChat`, `PlayerGlobalChat`, `PlayerLogNormal`, `PlayerLogImportant`, `PlayerLogVeryImportant`, atau `PlayerAlert`.

![Peringatan yang tampil di dalam game](../../assets/server/alert.webp)

## Teleportasi {#teleport}

| Alamat | Kolom |
| --- | --- |
| `players/teleport-to`, `players/bring` | `Player`, `By` |
| `map/teleport-to-base` | `Base`, `By` |
| `map/teleport-to-point` | `Where`: `[x, y]` atau `[x, y, height]`, `By` |
| `map/go-back` | `By` |
| `players/watch`, `players/stop-watching` | `Player` (hanya untuk memantau), `By` |

## Memunculkan {#spawn}

| Alamat | Kolom |
| --- | --- |
| `creative/spawn-pal` | `NewPal`, `Amount`, `Spawn`, `By` kecuali jika `Spawn` berisi `Where` |
| `creative/spawn-npc` | `Npc`, `Level`, `Amount`, `Spawn`, `By` kecuali jika `Spawn` berisi `Where` |
| `creative/summon` | `Summon` (berkasnya) |
| `creative/save-kit` | `Kit`: `{"Name", "Items", "Pals"}` |
| `creative/delete-kit` | `Kit` |
| `oilrigs/reset` | `Rig` (`Lv30`, `Lv55`, `Lv60`, `All`), `[Part]` (`Everything`, `Cannons`, `GasTanks`, `Enemies`, `Helicopter`), `[Object]` |
| `oilrigs/restore-launchers` | |

`Spawn` menerima `Where`, `Scale`, `Uncapturable`, `NoDrops`, `StandsStill`, `BossBattle`, dan `BossName`.

## Guild dan markas {#guilds}

| Alamat | Kolom |
| --- | --- |
| `guilds/create` | `Player` (ketuanya), `Name` |
| `guilds/rename` | `Guild`, `Name` |
| `guilds/set-rank` | `Player`, `Guild`, `Rank` (`Master`, `SubMaster`, `Member`, `Guest`) |
| `guilds/join`, `guilds/leave` | `Player`, `Guild` |
| `guilds/add-item` | `Guild`, `Container`, `Item`, `Amount`, `By` |
| `guilds/delete-item` | `Guild`, `Container`, `Slot`, `Item`, `Amount` |
| `map/destroy-base` | `Base` |
| `map/destroy-building` | `Building` |
| `bases/store` | `Base`, `[Distance]` (jarak di sekitarnya dalam meter, paling banyak 500) |
| `bases/put-back` | `Stored` (`Id` miliknya), `[Force]` |
| `bases/place-copy` | `Stored`, `Guild`, `Where` atau `By`, `[Turn]` (derajat), `[WithItems]`, `[Force]` |
| `bases/delete-stored` | `Stored` |
| `bases/destroy-inactive` | `Bases` (hingga 200 id), `Days` |
| `bases/stop-cleanup` | |

## Server {#server}

| Alamat | Kolom |
| --- | --- |
| `zones/save`, `rules/save` | [Zona atau aturan](../server/zones-and-rules.md) itu sendiri. Tanpa nomor, yang dibuat adalah yang baru. |
| `zones/delete`, `zones/switch` | `Zone`, `On` untuk menyalakan dan mematikan |
| `rules/delete`, `rules/switch` | `Rule`, `On` untuk menyalakan dan mematikan |
| `events/save` | `Name`, `Enabled`, `Schedule`, `MinPlayers`, `Steps`, `[Event]` untuk mengubah yang sudah ada |
| `events/delete`, `events/run` | `Event` |
| `events/switch` | `Event`, `On` |
| `settings/change` | `Changes`: daftar berisi `Key`, `Now`, dan `[Was]` |
| `server/reload-config` | |
| `admins/invite` | `Role`, `UserId`, `Lifetime` |
| `admins/cancel-invite` | `InviteId` |
| `admins/revoke` | `Key` |
| `roles/assign` | `UserId`, `Role`, `[Name]` |
| `roles/remove-account`, `roles/reset-password` | `UserId` |
| `roles/create` | `Role`, `Grants`, `[Denies]`, `[AsksPassword]` |
| `roles/change` | `Role`, `Grants`, `[NewName]`, `[Denies]`, `[AsksPassword]` |
| `roles/delete` | `Role` |
