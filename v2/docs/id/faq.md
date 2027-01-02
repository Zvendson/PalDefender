# FAQ

## Umum {#general}

??? question "Apakah pemainku harus memasang sesuatu?"
    Tidak. PalDefender berjalan di server. Pemain bergabung seperti biasa, di Steam, Xbox, PlayStation, dan Mac. Hanya admin yang ingin memakai jendela yang memasang klien.

??? question "Versi 1.10.2 atau versi 2?"
    Pilih 1.10.2 jika servermu harus berjalan lancar. Pilih versi 2 jika kamu ingin jendela admin, peran, atau event dan tidak keberatan dengan bug.

??? question "Berapa biayanya?"
    Gratis. Jika kamu menyukainya, kamu bisa mendukung kami di [Ko-fi](https://ko-fi.com/T6T014OZZB).

??? question "Apakah bisa dipakai dengan crossplay?"
    Bisa. PalDefender memperlakukan pemain dari semua platform dengan sama. Satu-satunya perbedaan: peran hanya bisa diberikan kepada akun untuk pemain Steam. Pemain lain memakai kata sandi sekali pakai atau kata sandi sendiri.

??? question "Apakah bisa dipakai di mode pemain tunggal, atau saat aku menjadi host dari dalam game?"
    Tidak. PalDefender membutuhkan server dedicated.

??? question "Apakah server jadi lebih lambat?"
    Seharusnya tidak terasa. Riwayat dan berkas ditulis terpisah dari jalannya game, jadi server tidak menunggu disk. Hanya log terperinci, misalnya `logAllDamage`, yang banyak menulis.

??? question "Apakah bisa dipakai bersama UE4SS dan mod lain?"
    Bisa, PalDefender berjalan berdampingan dengan UE4SS di Windows. Jika ada yang rusak, jalankan server dengan PalDefender saja dulu, lalu tambahkan mod satu per satu.

??? question "Apakah PalDefender mengumpulkan data?"
    PalDefender memberi tahu kami bahwa sebuah server berjalan, beserta versi dan jumlah pemainnya. Nama, id, alamat IP, atau obrolan tidak pernah dikirim. Lihat [apa yang dikirim](server/index.md#privacy).

## Pemasangan {#installing}

??? question "Dari mana aku tahu bahwa PalDefender berjalan?"
    Konsol menampilkan `PalDefender Anti Cheat v2.0.0 loaded!`, dan ada folder `PalDefender` di sebelah program server.

??? question "Folder PalDefender tidak ada."
    Di Windows, pastikan kedua berkas, `PalDefender.dll` dan `d3d9.dll`, ada di `Pal/Binaries/Win64` dan tidak dipindahkan antivirus. Di Linux, periksa path lengkap di `LD_PRELOAD` dan pastikan server boleh menulis ke `Pal/Binaries/Linux`.

??? question "Server crash saat dijalankan."
    1. Keluarkan semua mod lain dan coba lagi.
    2. Pastikan PalDefender adalah versi terbaru dan cocok dengan versi game.
    3. Di Windows, pasang [Visual C++ Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist).
    4. Ganti nama folder `PalDefender` dan jalankan lagi. Jika sekarang berhasil, penyebabnya adalah salah satu berkasmu.
    5. Tanyakan di [Discord](https://discord.gg/bdTxPbwSEW), sertakan `Report.txt` dari `PalDefender/Crashes`.

??? question "Palworld diperbarui. Sekarang bagaimana?"
    Cari versi baru PalDefender sebelum memperbarui server. Versi lama mungkin tidak berjalan dengan game yang baru, dan secara bawaan server lalu berhenti daripada berjalan tanpa perlindungan. Klien juga membutuhkan versi baru.

??? question "Host-ku tidak mengizinkanku mengunggah berkas DLL."
    Tanyakan kepada layanan dukungannya apakah mod diizinkan. Di [mitra](partnerships.md) kami, kamu bisa mengakses semua file servermu.

## Admin dan peran {#admins}

??? question "Aku kehilangan kata sandi pertama untuk pemilik."
    Selama server belum punya pemilik, kata sandi baru dibuat setiap kali server dijalankan. Lihat di konsol, di log, atau di `PalDefender/AdminClientOwnerPassword.txt`.

??? question "Orang lain menjadi pemilik, atau aku kehilangan kunciku."
    Hentikan server, hapus pemilik yang salah atau yang lama di bagian `Admins` dalam `PalDefender/AdminClient.json`, lalu jalankan server. Tanpa pemilik, server membuat kata sandi sekali pakai yang baru.

??? question "Perintah adminku ditolak karena sebuah whitelist."
    Kata sandi admin bawaan game hanya berlaku dari alamat di `adminIPs`. Tambahkan alamatmu di `Config.json` lalu tulis `/reloadcfg` lewat RCON, atau mulai ulang server. Kamu juga bisa mematikan `useAdminWhitelist`, tetapi siapa pun yang tahu kata sandinya akan menjadi admin. Lebih baik beri dirimu sebuah [peran](server/roles.md).

??? question "Apakah admin tanpa klien bisa memakai perintah?"
    Bisa. Dengan sebuah peran, admin menulis perintah di obrolan. Jika perannya meminta kata sandi, admin masuk dengan `/login`.

??? question "Kenapa sebuah perintah bilang bahwa peranku tidak mengizinkannya?"
    Setiap perintah membutuhkan izin. [Daftar perintah](server/commands.md) menyebutkan izin yang mana, dan pemilik bisa mencentangnya di peranmu.

??? question "Id mana yang kupakai untuk pemain?"
    UserId, misalnya `steam_76561190000000000`. `/iwantplayerlist` menampilkan id di daftar pemain dalam game. Di jendela, kamu cukup mengklik namanya.

## Cheat dan ban {#cheats}

??? question "Aku tidak sengaja mem-ban seseorang."
    Cabut ban-nya di halaman *Daftar ban*, atau tulis `/unban <player>`. Untuk ban IP, tulis `/unbanip <address>`.

??? question "Aku mem-ban diriku sendiri."
    Cabut lewat RCON, atau hentikan server dan hapus entrimu di `PalDefender/Banlist.json`.

??? question "Seorang pemain jujur di-kick."
    Lag dan mod bisa terlihat seperti kecurangan. Lihat apa yang terdeteksi, lalu matikan atau longgarkan pemeriksaan itu, lihat [di-kick tanpa sebab](server/moderation.md#false). Tolong beri tahu kami juga.

??? question "Bagaimana caranya hanya mengamati, tanpa menghukum siapa pun?"
    Matikan `shouldWarnCheaters`, `shouldKickCheaters`, `shouldBanCheaters`, dan `shouldIPBanCheaters`. PalDefender tetap memblokir cheat dan mencatatnya di log.

??? question "Bagaimana cara mencobanya?"
    Tulis `/imcheater`. Perintah ini menunjukkan apa yang dilakukan servermu terhadap pemain curang. Sebagai admin, kamu hanya diberi tahu.

??? question "Apakah admin juga bisa tertangkap?"
    Cheat-nya dihentikan, tetapi admin tidak pernah di-kick atau di-ban oleh pemeriksaan. Admin lain diberi tahu. Sebuah peran bisa diizinkan memakai cheat tertentu, lihat [cheat untuk admin](server/roles.md#cheats).

## Dunia {#world}

??? question "Sebuah markas hancur. Bisakah dikembalikan?"
    Jika admin yang menghancurkannya: bisa, dengan [satu klik](server/bases.md#put-back). Jika penyebabnya raid atau pemain itu sendiri: hanya jika seseorang sudah menyimpannya sebelumnya. Jika tidak, kamu membutuhkan cadangan dunia.

??? question "Bisakah aku memindahkan markas?"
    Bisa. Simpan markas itu, dirikan [salinannya](server/bases.md#copy) di tempat baru, lalu hancurkan yang lama. Pal tidak ikut dalam salinan.

??? question "Bagaimana cara melarang teknologi atau senjata?"
    Dengan [aturan pemain](server/zones-and-rules.md#player-rules).

??? question "Kenapa event-ku tidak berjalan?"
    Lihat daftar di halaman *Event*: di sana tertulis kapan event berjalan berikutnya dan bagaimana hasil terakhirnya. Sering kali pemain yang online terlalu sedikit, atau event-nya sudah berakhir. *Jalankan sekarang* mencobanya langsung.

??? question "Waktu event-ku salah."
    Di jendela, kamu mengetik waktu menurut PC-mu sendiri. Di berkas `Events.json`, waktu harian mengikuti jam server, yang sering kali UTC.

??? question "Templat atau pemanggilanku tidak berfungsi."
    Berkasnya harus JSON yang valid, berada di folder yang benar, dan id-nya harus persis. Log menyebutkan apa yang salah. Lihat [templat](server/pal-templates.md#help) dan [pemanggilan](server/summons.md#check).

## Jendela {#client}

??? question "Tombol pintas tidak berfungsi. Kenapa?"
    Jendela terbuka di server yang menjalankan PalDefender dengan klien admin dinyalakan, dan hanya jika kamu admin di sana atau server menerima kata sandi. Di tempat lain, tombol itu tetap milik game. Lihat [masuk](client/sign-in.md#no-window).

??? question "Apakah saya harus memasukkan kata sandi setiap kali?"
    Tidak. Klien membuat kuncinya sendiri di PC ini, dan server mengingatnya. Setelah itu kamu langsung masuk saat bergabung.

??? question "Saya memakai game Steam dan versi aplikasi Xbox."
    Klien berjalan di keduanya. Bagi server, itu dua akun berbeda, jadi masing-masing punya kunci sendiri dan butuh undangan sendiri.

??? question "Bisakah pemain melihat bahwa saya memakainya?"
    Jendela ini hanya digambar di PC-mu. Apa yang kamu lakukan dengannya dijalankan oleh server, dan PalDefender menuliskannya ke riwayat, yang bisa dibaca admin lain.

??? question "Game diperbarui dan jendelanya hilang."
    Klien hanya berjalan di versi game yang dikenalnya. Ambil versi klien terbaru; PalDefenderClient.log di samping game menyebutkan versi mana yang dikenalnya.

??? question "Bisakah dipakai dengan kontroler?"
    Ya, lihat [kontroler](client/settings.md#controller).

??? question "Apakah ada jendela untuk konsol PlayStation atau Xbox?"
    Tidak, konsol tidak bisa menjalankan mod. Admin di sana memakai perintah di obrolan.

??? question "Di mana pengaturan saya?"
    Di PalDefenderClient.json, di sebelah PalDefenderClient.dll. Hapus berkas itu untuk mulai dari awal.

## Program {#programs}

??? question "REST API menjawab 401 atau 403."
    `401`: token tidak dikenal. Periksa baris `Authorization: Bearer <token>`, dan pastikan berkasnya tidak bernama `TokenExample.json`. `403`: token tidak punya izinnya, dan jawabannya menyebutkan izin yang dibutuhkan.

??? question "Programku berhenti berfungsi sejak versi 2.0."
    Alamat-alamatnya sudah berubah. Lihat [pindah dari versi 1](api/moving.md).

??? question "Huruf menjadi rusak lewat RCON."
    Kirim perintahnya sebagai Base64, lihat [RCON](server/rcon.md#base64), atau pakai [REST API](api/index.md).

??? question "Tidak ada yang sampai ke Discord."
    Periksa alamat webhook, dan apakah pengumuman yang dibutuhkannya sudah menyala. Lihat [Discord](server/logs-and-discord.md#discord). Log menyebutkan kenapa Discord menolak sebuah pesan.

## Bantuan {#help}

??? question "Di mana aku bisa mendapat bantuan?"
    Di [Discord](https://discord.gg/bdTxPbwSEW) kami. Sebutkan versi PalDefender dan game, apa yang kamu lakukan dan apa yang terjadi, lalu sertakan berkas terbaru dari `PalDefender/Logs`.

??? question "Di mana aku melaporkan kesalahan atau cheat baru?"
    Di [GitHub](https://github.com/Ultimeit/PalDefender/issues). Jika orang lain bisa menyalahgunakannya, sebaiknya tulis pesan pribadi kepada moderator di Discord.
