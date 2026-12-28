# Pindah dari versi 1

Alamat-alamat versi 1 sudah tidak ada. Hal yang dulu ada di dalam alamat, misalnya id pemain, sekarang menjadi kolom dalam permintaan.

| Versi 1 | Versi 2 |
| --- | --- |
| `players` | `players/list` |
| `player/<id>` | `players/profile` |
| `pals/<id>` | `players/pals` |
| `items/<id>` | `players/inventory` |
| `techs/<id>` | `players/technologies` |
| `progression/<id>` | `players/progression` |
| `version` | `server/version` |
| `guilds` | `guilds/list` |
| `guild/<id>` | `guilds/details` |
| `banlist` | `bans/list` |
| `give/items/<id>` | `players/give-items` |
| `give/pals/<id>` | `players/give-pal` |
| `give/paltemplate/<id>` | `players/give-pal-templates` |
| `give/paleggs/<id>` | `players/give-egg` |
| `give/progression/<id>` | `players/give-exp` |
| `summon/pal` | `creative/spawn-pal` |
| `summon/npc` | `creative/spawn-npc` |
| `learntech/<id>` | `players/learn-technology` |
| `forgettech/<id>` | `players/forget-technology` |
| `deletebase/<id>` | `map/destroy-base` |
| `ban/<id>` | `bans/add` |
| `unban/<id>` | `bans/remove` |
| `banip/<id>` | `bans/add-ip` |
| `unbanip/<id>` | `bans/remove-ip` |
| `kick/<id>` | `players/kick` |
| `SendPlayerMessage` | `messages/send-as` |
| `Broadcast` | `messages/broadcast` |
| `Alert` | `messages/alert` |
| `ReloadConfig` | `server/reload-config` |

## Yang perlu diubah {#change}

1. **Alamatnya**, sesuai tabel di atas.
2. **Pemainnya**: kirim `Player` sebagai kolom.
3. **Yang kamu berikan**: `Item`, bukan `ItemID`; `Species`, bukan `PalID`. Lihat [tindakan](actions.md).
4. **Izin tokennya**: kebanyakan alamat punya izin baru, lihat [izin](index.md#permissions).

Dulu, memberi item terlihat seperti ini:

```text
POST /v1/pdapi/give/items/steam_76561190000000000
{ "Items": [ { "ItemID": "Wood", "Count": 5 } ] }
```

Sekarang terlihat seperti ini:

```text
POST /v1/pdapi/players/give-items
{ "Player": "steam_76561190000000000", "Items": [ { "Item": "Wood", "Count": 5 } ] }
```

!!! warning "Periksa token yang memakai REST.*"
    Token itu juga boleh memakai semua alamat baru, misalnya untuk peran, pengaturan, dan markas tersimpan.
