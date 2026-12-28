# Membaca

Alamat-alamat ini hanya membaca. Pakai `GET`, dan taruh kolomnya di dalam alamat: `players/profile?Player=steam_76561190000000000&Part=Items`

`Player` adalah UserId, PlayerUId, atau nama pemain yang sedang online.

## Pemain {#players}

| Alamat | Kolom | Isi jawabannya |
| --- | --- | --- |
| `players/list` | | Semua pemain yang pernah terlihat |
| `players/find` | `Text`, `Key`, `Limit` | Pemain di dalam riwayat |
| `players/profile` | `Player`, `Part`, `Offset`, `Limit` | Sebuah profil, juga saat offline. `Part` adalah `Overview`, `Items`, `Pals`, `Bases`, atau `Statistics`. |
| `players/inventory` | `Player` | Item milik pemain yang online |
| `players/pals` | `Player` | Pal miliknya |
| `players/technologies` | `Player` | Teknologinya |
| `players/progression` | `Player` | Level, poin, dan patung |
| `players/notes` | `Player` | Catatan dan peringatan |
| `bans/overview`, `bans/list` | | Ban dan alasan tersimpan, atau hanya ban |
| `gifts/list` | | Hadiah yang menunggu |
| `reports/list` | | Laporan |

## Dunia {#world}

| Alamat | Kolom | Isi jawabannya |
| --- | --- | --- |
| `map/overview` | `Offline` | Pemain dan markas beserta tempatnya |
| `map/buildings` | `Base`, atau `Near` (`x,y`) dan `Radius` | Bangunan |
| `map/trail` | `Player`, `Since`, `Until`, `Limit` | Ke mana seorang pemain pergi |
| `map/heat` | `Player`, `Kinds`, `Since`, `Until`, `Limit` | Di mana pemain berada, atau di mana sesuatu terjadi |
| `zones/list`, `rules/list` | | Zona, dan aturan pemain |
| `oilrigs/list` | | Apa yang hancur di rig minyak |
| `guilds/list` | | Guild beserta anggota dan markasnya |
| `guilds/details` | `Guild` | Semua tentang satu guild |
| `guilds/storage` | `Guild`, `Container` | Wadah milik sebuah guild, atau isi salah satunya. `GuildChest` adalah Peti Guild. |
| `items/owners` | `Item` | Siapa yang punya sebuah item: pemain online dan wadah |
| `items/offline-owners` | `Item` | Hal yang sama untuk pemain yang offline |
| `bases/inactive` | `Days` | Markas yang sudah selama itu tidak dipakai siapa pun |
| `bases/cleanup` | | Sejauh mana penghapusan markas tidak aktif berjalan |
| `bases/stored` | | Markas yang tersimpan |

## Riwayat dan obrolan {#history}

| Alamat | Kolom | Isi jawabannya |
| --- | --- | --- |
| `history/events` | `Player`, `Text`, `Kinds`, `Since`, `Until`, `Before`, `Limit` | Apa yang terjadi, dari yang terbaru |
| `history/suspects` | | Siapa yang ketahuan curang |
| `messages/chat` | `Before`, `Limit` | Obrolan global |
| `staff-chat/read` | | Obrolan staf |
| `undo/list` | | Apa yang bisa diurungkan |

`Kinds` berisi satu atau beberapa dari ini, dipisahkan koma: `Joined`, `Left`, `Chat`, `Command`, `Capture`, `Craft`, `Build`, `Dismantle`, `TechUnlock`, `Death`, `MarketListed`, `MarketBought`, `MarketCancelled`, `LevelUp`, `Summon`, `OilrigBox`, `HelicopterKill`, `AdminAction`.

Waktu dinyatakan dalam detik sejak 1970.

## Server {#server}

| Alamat | Kolom | Isi jawabannya |
| --- | --- | --- |
| `server/status` | | Pemain, frame rate, hari dan waktu, lama berjalan, versi |
| `server/version` | | Versi PalDefender |
| `server/catalog` | | Id dan nama semua item, Pal, NPC, dan patung |
| `creative/list` | | Kit dan pemanggilan |
| `events/list` | | Event, dan kapan masing-masing berjalan berikutnya |
| `admins/list` | | Admin, peran, dan undangan terbuka |
| `settings/list` | | Pengaturan. Untuk webhook, hanya disebutkan apakah sudah diatur. |
| `whitelist/list` | | Whitelist |
