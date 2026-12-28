# Server

PalDefender berjalan di dalam server dedicated-mu. PalDefender melihat setiap permintaan dari game pemain, dan menghentikan apa yang akan diloloskan oleh game itu sendiri. Pemain tidak membutuhkan apa pun untuk itu.

- Baru di sini? [Pasang PalDefender](installation.md), lalu ikuti [langkah pertama](first-steps.md).
- Datang dari versi 1? Baca [apa yang berubah di 2.0](upgrade.md).

## Apa yang terjadi pada pemain curang {#what-happens-to-cheaters}

PalDefender memblokir cheat dan mencatatnya di log. Selebihnya terserah kamu: peringatan, kick, ban, atau ban IP. [Pengaturan](settings.md#punishments) yang menentukan, dan secara bawaan pemain curang diperingatkan dan di-kick, bukan di-ban.

- Setiap pemeriksaan punya sakelarnya sendiri. Awalnya semuanya menyala.
- Beberapa pemeriksaan hanya memblokir dan mencatat, karena lag bisa terlihat seperti cheat: stamina, damage di atas yang mungkin, memancing, Pal milik orang lain, nama palsu, permintaan yang cacat, hadiah, dan skill serangan.
- Admin tidak pernah di-kick atau di-ban karena cheat. Cheat-nya tetap dihentikan, dan admin lain diberi tahu. Sebuah peran bisa mengizinkan cheat tertentu, lihat [cheat untuk admin](roles.md#cheats).
- *Pemain mencurigakan* di jendela menampilkan siapa yang tertangkap, dan karena apa.

![Pemain mencurigakan di jendela admin](../../assets/client/suspects.png)

## Apa yang diperiksa PalDefender {#what-paldefender-checks}

| Bidang | Apa yang dihentikan |
| --- | --- |
| Item | Membuat item dari ketiadaan, menggandakannya, mengambilnya dari inventaris atau peti orang lain |
| Pals | Status dan skill yang mustahil, memunculkan Pal, mengambil atau menjual Pal milik orang lain, Pal Sphere terlarang |
| Damage | Damage dan pembunuhan palsu, amunisi yang mustahil, serangan ke pemain tanpa PvP |
| Pergerakan | Terbang tanpa Pal, stamina tanpa batas, memungut benda dari jauh |
| Bangunan | Membongkar bangunan milik orang lain, membangun di tepi markas untuk menggandakan item |
| Kemajuan | Teknologi tanpa poin, resep yang belum terbuka, operasi tanpa dokter |
| Pasar loak | Membeli dengan item milik orang lain, mengubah pasar loak milik guild lain |
| Identitas | Permintaan atas nama pemain lain, mengganti nama orang lain, bergabung dua kali dengan satu akun |
| Stabilitas | Permintaan dengan nilai yang membuat server crash |

[Pengaturan](settings.md#checks) memuat daftar setiap pemeriksaan beserta sakelarnya.

## Apa lagi yang bisa dilakukan {#what-else-it-does}

- [Perintah](commands.md) di obrolan dan lewat RCON
- [Peran](roles.md) yang menentukan apa yang boleh dilakukan tiap admin
- [Ban dengan batas waktu, peringatan, laporan, whitelist, dan nama](moderation.md)
- [Zona dan aturan pemain](zones-and-rules.md)
- [Event](events.md) yang berjalan dengan sendirinya
- [Markas tersimpan](bases.md) dan daftar markas tidak aktif
- [Templat Pal](pal-templates.md) dan [pemanggilan](summons.md) dengan hadiah untuk petarung terbaik
- [Log, riwayat, dan Discord](logs-and-discord.md)
- Menyimpan dunia sebelum server berhenti, juga saat `Ctrl+C`, `docker stop`, dan `systemctl stop`

## Apa yang dikirim PalDefender {#privacy}

Setiap 10 detik PalDefender memberi tahu `pallink.net` bahwa server berjalan: id dunia, negara dari bahasa sistem, versi PalDefender dan Palworld, platform, lama berjalan, serta jumlah pemain yang online, jumlah maksimum pemain, dan jumlah pemain yang dikenal. Nama, id, atau alamat IP pemain, obrolan, dan data simpanan tidak pernah dikirim.

Webhook Discord hanya dipakai jika kamu mengaturnya. Laporan crash tetap di servermu.
