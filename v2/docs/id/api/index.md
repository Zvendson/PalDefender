# REST API

Dengan REST API, programmu sendiri bisa melakukan semua yang bisa dilakukan jendela admin: situs web yang menampilkan siapa yang online, bot Discord yang mem-ban, toko yang memberikan item.

## Menyalakannya {#start}

1. Buka `PalDefender/RESTAPI/RESTConfig.json` dan atur `"Enabled"` ke `true`.
2. Buat token, lihat di bawah.
3. Mulai ulang server. Log akan menampilkan `Running PalDefender RESTAPI on port 17993`.

| Kolom | Bawaan | Yang dilakukannya |
| --- | --- | --- |
| `Enabled` | `false` | Menyalakan API. |
| `Address` | `0.0.0.0` | Dari mana API bisa dijangkau. `127.0.0.1` berarti hanya dari mesin itu sendiri. |
| `Port` | `17993` | Port-nya |
| `LogConsole` | `false` | Menampilkan permintaan di konsol. |
| `DefaultPermissions` | tidak ada | Apa yang boleh dilakukan permintaan tanpa token. Sebaiknya biarkan kosong. |
| `Cors` | semua | Situs web mana yang boleh memakai API dari browser |

!!! danger "Jangan buka port ini ke internet"
    API ini tidak terenkripsi. Atur `Address` ke `127.0.0.1` jika programmu berjalan di mesin yang sama. Jika kamu membutuhkannya dari luar, pasang reverse proxy dengan HTTPS di depannya, misalnya Caddy atau nginx.

## Token {#tokens}

Setiap berkas di `PalDefender/RESTAPI/Tokens` adalah token, kecuali `TokenExample.json`. Salin berkas itu, beri salinannya nama lain, lalu ubah isinya:

```json
{
    "Name": "Website",
    "Token": "a long random text that nobody can guess",
    "Permissions": ["REST.Players.List", "REST.Server.Status"]
}
```

Buat satu token untuk tiap program. Namanya tercatat di riwayat, jadi kamu bisa melihat program mana yang melakukan apa. `/reloadcfg` membaca ulang semua token.

## Izin {#permissions}

Izin untuk sebuah alamat adalah `REST.` ditambah kedua bagian alamatnya: `players/give-item` membutuhkan `REST.Players.GiveItem`, dan `guilds/set-rank` membutuhkan `REST.Guilds.SetRank`. `REST.Players.*` mengizinkan satu kelompok utuh, dan `REST.*` mengizinkan semuanya.

Yang berikut ini punya nama lain:

| Alamat | Izin |
| --- | --- |
| `players/inventory` | `REST.Items.Read` |
| `players/pals` | `REST.Pals.Read` |
| `players/technologies` | `REST.Techs.Read` |
| `players/progression` | `REST.Progression.Read` |
| `players/learn-technology`, `players/forget-technology` | `REST.Techs.Learn`, `REST.Techs.Forget` |
| `players/give-pal-templates` | `REST.PalTemplates.Give` |
| `guilds/details` | `REST.Guild.Read` |
| `bans/list` | `REST.Banlist.Read` |
| `bans/add`, `bans/remove` | `REST.Punishments.Ban`, `REST.Punishments.Unban` |
| `bans/add-ip`, `bans/remove-ip` | `REST.Punishments.BanIP`, `REST.Punishments.UnbanIP` |
| `messages/send-as` | `REST.Messages.Send.` ditambah jenisnya, misalnya `REST.Messages.Send.Alert` |
| `server/version` | `REST.Version.Read` |
| `server/reload-config` | `REST.Reload.Config` |

Untuk pengaturan yang hanya boleh diubah pemilik, token juga membutuhkan `REST.OwnerSettings`. Untuk event, token membutuhkan izin dari setiap langkahnya.

## Sebuah permintaan {#request}

Semua alamat berada di bawah `/v1/pdapi/`. Kirim token bersama setiap permintaan:

```sh
curl -H "Authorization: Bearer YOUR_TOKEN" \
     "http://127.0.0.1:17993/v1/pdapi/server/status"
```

- **Membaca** memakai `GET`, dengan kolom di dalam alamat: `?Player=steam_76561190000000000&Part=Items`. [Semua alamat untuk membaca](reading.md)
- **Melakukan sesuatu** memakai `POST`, dengan kolom sebagai JSON. [Semua alamat untuk tindakan](actions.md)

## Jawabannya {#answer}

Jika berhasil:

```json
{ "Success": true, "Action": "Broadcast", "Done": "Wrote to everyone: Hello." }
```

Jika gagal:

```json
{ "Error": { "Code": "REQUEST_FAILED", "Message": "There is no player nobody, or more than one: use their UserId or PlayerUId." } }
```

Biarkan programmu membaca `Code`. `Message` ditujukan untuk manusia, dan memakai bahasa server.

| Status | Artinya |
| --- | --- |
| `400` | Ada yang salah dalam permintaan, atau tindakannya tidak bisa dilakukan. `Message` menjelaskan apa. |
| `401` | Token tidak dikenal. |
| `403` | Token tidak punya izinnya. `Message` menyebutkan izin itu. |
| `404` | Alamat itu tidak ada. |

`SERVER_STARTING` berarti dunia belum siap. `REQUEST_TIMEOUT` memberi tahu apakah permintaan dibatalkan atau masih mungkin dijalankan.
