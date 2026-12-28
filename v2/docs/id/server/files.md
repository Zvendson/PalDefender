# Semua berkas

Semua yang disimpan PalDefender ada di folder `PalDefender`: di `Pal/Binaries/Win64` pada Windows, di `Pal/Binaries/Linux` pada Linux.

| Berkas atau folder | Isinya |
| --- | --- |
| `Config.json` | [Pengaturan](settings.md) |
| `AdminClient.json` | [Peran](roles.md), admin, undangan, dan kunci server. Jangan pernah membagikannya. |
| `AdminClientOwnerPassword.txt` | Kata sandi sekali pakai untuk pemilik pertama, sampai dipakai |
| `Banlist.json` | [Daftar ban](moderation.md#bans) |
| `WhiteList.json` | [Whitelist](moderation.md#whitelist) |
| `Moderation.json` | Alasan tersimpan, catatan, dan peringatan |
| `Reports.json`, `StaffChat.json`, `Gifts.json` | Laporan, obrolan staf, dan hadiah untuk pemain yang offline |
| `Players.json` | Setiap pemain yang pernah bergabung, beserta nama, alamat IP, dan waktu bermainnya. Tanpa `savePlayerIPs`, alamat IP tidak disimpan. |
| `Zones.json`, `PlayerRules.json` | [Zona dan aturan pemain](zones-and-rules.md) |
| `Events.json` | [Event](events.md) |
| `Kits.json` | [Kit](../client/creative.md#kits) |
| `Undo.json` | Apa yang diberikan dan dihapus admin belakangan ini |
| `History.db` | [Riwayat](logs-and-discord.md#history) |
| `StoredBases/` | [Markas tersimpan](bases.md) |
| `DeletedBases/` | Isi setiap markas yang dihancurkan, untuk dibaca |
| `Pals/Templates/` | [Templat Pal](pal-templates.md) |
| `Pals/Summons/` | [Pemanggilan](summons.md) |
| `Pals/ImportRules/` | [Aturan impor](import-rules.md) |
| `Pals/Deleted/` | Salinan setiap Pal yang dihapus admin |
| `RESTAPI/` | Pengaturan dan token [REST API](../api/index.md) |
| `Logs/` | [Berkas log](logs-and-discord.md#logs) |
| `Crashes/` | Laporan untuk setiap [crash](logs-and-discord.md#crashes) |

## Mengedit secara manual {#editing}

- Setelah mengubah `Config.json`, `WhiteList.json`, atau `Banlist.json`, tulis `/reloadcfg`.
- `Zones.json`, `PlayerRules.json`, `Events.json`, dan `Moderation.json` dibaca ulang dengan sendirinya.
- Jika ada kesalahan di sebuah berkas, PalDefender menyebutkannya di log, tetap memakai isi sebelumnya, dan tidak menimpa berkasmu.

## Cadangan {#backups}

Salin seluruh folder sesekali, sebaiknya saat server mati. Isinya terikat pada dunia server itu: markas tersimpan, hadiah, dan Urungkan tidak berfungsi di dunia lain, kecuali [salinan markas](bases.md#copy).
