# Pemain dan moderasi

Ban, peringatan, laporan, whitelist, nama, dan obrolan. Semuanya bisa dilakukan di [jendela](../client/moderation.md), dengan [perintah](commands.md), dan lewat [REST API](../api/index.md).

## Daftar ban {#bans}

![Siapa yang di-ban, dan sampai kapan](../../assets/client/bans.png)

- Ban berlaku selamanya, atau berakhir setelah waktu yang kamu pilih: `/tempban <player> 7d Griefing`
- Pemain membaca alasan dan waktu berakhirnya saat mencoba bergabung.
- Ban IP juga menghalangi semua orang lain di balik alamat yang sama, misalnya satu keluarga. Sebaiknya ban akunnya saja.
- Daftar ban ada di `PalDefender/Banlist.json`. Ban yang sudah berakhir tetap ada di sana sebagai tidak aktif.

## Peringatan dan catatan {#warnings}

Peringatan ditampilkan kepada pemain, langsung atau saat bergabung berikutnya. Catatan hanya untuk admin. Keduanya tetap ada di profil pemain.

Server bisa bertindak sendiri setelah sejumlah peringatan:

```json
"warningsUntilKick": 2,
"warningsUntilBan": 3,
"warningBanMinutes": 1440
```

Di sini peringatan kedua berakibat kick, dan yang ketiga ban selama satu hari. `0` mematikannya. Peringatan yang kamu tarik kembali tidak dihitung lagi.

## Laporan {#reports}

Setiap pemain bisa menulis `/report <player> <reason>` di obrolan: sekali per menit, dengan paling banyak tiga laporan terbuka per pemain. Admin melihatnya di *Moderasi* dan mendapat pemberitahuan. `allowPlayerReports` mematikannya.

![Laporan tentang seorang pemain](../../assets/client/moderation.png)

## Whitelist {#whitelist}

Jika `useWhitelist` menyala, hanya pemain di dalam daftar yang boleh bergabung. Sebuah entri adalah UserId, alamat IP, atau rentang seperti `192.0.2.*`. `whitelistMessage` adalah yang dibaca pemain lain: cantumkan Discord-mu di sana.

![Whitelist](../../assets/client/whitelist.png)

!!! tip "Jangan sampai kamu sendiri terkunci di luar"
    Masukkan dirimu ke daftar sebelum menyalakannya.

## Nama {#names}

| Pengaturan | Yang dilakukannya |
| --- | --- |
| `bannedNames` | Pemain dengan teks seperti itu di namanya tidak bisa bergabung. |
| `reservedNames` | Nama yang tidak boleh dipakai siapa pun, misalnya `Admin` atau `Moderator`. Nama yang mirip seperti `Adm1n` juga termasuk. `*` mewakili apa saja. Admin yang punya peran boleh memakainya. |
| `uniquePlayerNames` | Tidak ada dua pemain dengan nama yang sama. Pemain kedua mendapat nomor. |

Tidak ada yang dihalangi bergabung karena nama yang dilindungi: namanya menjadi `Player` ditambah nomor. Nama `PalDefender` dan `SYSTEM` selalu terpakai.

## Obrolan {#chat}

- **Pesan pribadi**: `/w <player> <message>` dan `/r <message>`. Admin bisa membacanya di riwayat. `allowWhispers` mematikannya.
- **Siapa yang menerima sebuah baris**: Palworld mengirim setiap baris ke semua game dan baru menyembunyikannya di sana. Dengan `hideChatFromOthers`, obrolan guild, obrolan sekitar, dan pesan pribadi hanya dikirim kepada yang dituju.
- **Kata-kata**: pesan yang berisi salah satu dari `bannedChatWords` tidak dikirim.
- **Nama PalDefender**: `chatSenderName` adalah nama yang dipakainya untuk menulis.
- **Obrolan di jendela**: dengan `shareChatHistory`, setiap pemain yang punya klien bisa membaca obrolan global yang sudah lewat.

## Di-kick tanpa sebab? {#false}

Lag dan mod lain bisa terlihat seperti kecurangan. Jika seorang pemain terus tertangkap padahal bermain jujur:

1. Lihat di *Pemain mencurigakan* atau di log pemeriksaan mana penyebabnya.
2. Cari sakelarnya di [pengaturan](settings.md#checks), lalu matikan, atau longgarkan batasnya.
3. Beri tahu kami di [Discord](https://discord.gg/bdTxPbwSEW), sertakan baris-baris dari log.
