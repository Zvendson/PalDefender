# Event

Event melakukan sesuatu dengan sendirinya pada waktu yang kamu pilih, juga saat tidak ada admin yang online: bos setiap malam, pesan setiap jam, hadiah di hari libur.

![Event di sebuah server](../../assets/client/events.png)

## Membuat event {#make}

Buka *Event* di jendela lalu tekan *Event baru*. Ada tiga hal yang ditanyakan:

1. **Nama.**
2. **Kapan berjalan**: sekali, berulang-ulang, atau pada jam tertentu di hari-hari tertentu dalam seminggu. Setiap waktu tepat sampai ke detik. Event yang berulang bisa punya waktu mulai dan waktu berakhir.
3. **Apa yang dilakukan**: hingga 10 langkah, misalnya menulis di obrolan, menampilkan pengumuman, menjalankan [pemanggilan](summons.md), memunculkan Pal, atau memberi item, Pal, atau kit kepada semua yang online.

![Bos untuk akhir pekan di bulan Januari](../../assets/client/event-form.png)

*Jalankan sekarang* langsung mencoba sebuah event.

!!! tip "Jam siapa yang dipakai?"
    Kamu mengetik waktu menurut PC-mu sendiri. Jika server berada di zona waktu lain, jendela mengonversinya dan menunjukkan jam berapa itu di server.

## Perlu diketahui {#rules}

- Event bisa menunggu sampai cukup banyak pemain online. Jika terlalu sedikit, giliran itu dilewati.
- Event yang memunculkan sesuatu berjalan paling sering setiap 10 menit dan membutuhkan setidaknya satu pemain online, supaya Pal tidak menumpuk.
- Jika server sedang mati, giliran yang terlewat dijalankan belakangan selama terlambat kurang dari 10 menit.
- Kamu hanya bisa membuat event yang melakukan hal-hal yang diizinkan peranmu sendiri. `Events.Manage` dibutuhkan untuk membuatnya, `Events.View` untuk melihatnya.
- Sebuah server punya paling banyak 50 event.

## Ide {#ideas}

| Event | Kapan | Langkah |
| --- | --- | --- |
| Bos malam hari | Setiap hari pukul 20.00 | Pengumuman, lalu pemanggilan |
| Peringatan mulai ulang | Setiap hari, 10 menit sebelum server dimulai ulang | Pengumuman |
| Aturan | Setiap 2 jam | Satu baris di obrolan |
| Hadiah musim dingin | Sekali, pada 24 Desember | Kit untuk semua yang online |
| Akhir pekan ganda | Setiap 30 menit, dari Jumat sampai Minggu | Pengalaman untuk semua yang online |

??? note "Berkas Events.json"
    PalDefender membacanya lagi dalam hitungan detik. `Schedule` punya sebuah `Rhythm`:

    | `Rhythm` | Kolom lain |
    | --- | --- |
    | `Once` | `At`: detik sejak 1970 |
    | `Every` | `Minutes` dan `Seconds` di antara dua giliran, totalnya minimal 10 detik |
    | `Daily` | `MinuteOfDay` dan `Seconds` menurut jam server (`1200` adalah pukul 20.00), dan `Days`: 1 untuk Minggu, 2 untuk Senin, 4 untuk Selasa, dan seterusnya, dijumlahkan. 127 berarti setiap hari. |

    `Every` dan `Daily` boleh punya `From` dan `Until`, keduanya dalam detik sejak 1970. Untuk `Every`, `From` adalah giliran pertama.
