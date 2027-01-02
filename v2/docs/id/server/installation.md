# Memasang PalDefender

Kamu membutuhkan server dedicated Palworld di Windows atau Linux 64-bit. Jika masih mencari, lihat [mitra](../partnerships.md) kami.

!!! warning "Versi 2 masih beta"
    Versi ini masih bisa punya bug. Coba dulu di salinan servermu, dan beri tahu kami apa yang tidak berfungsi. Versi stabilnya adalah 1.10.2, dan punya [wiki sendiri](https://zvendson.github.io/PalDefender/).

Unduh beta terbaru versi 2 dari [GitHub Releases](https://github.com/Zvendson/PalDefender/releases).

## Windows {#windows}

1. Hentikan server.
2. Ekstrak `PalDefender_Windows.zip`. Isinya `PalDefender.dll` dan `d3d9.dll`.
3. Taruh kedua berkas di `Pal/Binaries/Win64`, di sebelah `PalServer-Win64-Shipping.exe`.
4. Jalankan server seperti biasa.

```text
Palworld_Server/
├── PalServer.exe
└── Pal/
    ├── Binaries/
    │   └── Win64/
    │       ├── PalServer-Win64-Shipping.exe
    │       ├── PalDefender.dll      <- put here
    │       ├── d3d9.dll             <- put here
    │       └── PalDefender/         <- made at the first start
    │           ├── Config.json
    │           ├── AdminClient.json
    │           ├── Logs/
    │           ├── Pals/
    │           └── RESTAPI/
    └── Saved/
```

## Linux {#linux}

Kamu membutuhkan `libcurl4` untuk Discord dan heartbeat (`sudo apt install libcurl4` di Debian dan Ubuntu). Tanpa itu, semua yang lain tetap berfungsi. Server ARM tidak didukung.

1. Hentikan server.
2. Ekstrak `PalDefender_Linux.zip` dan taruh `PalDefender.so` di `Pal/Binaries/Linux`.
3. Pastikan pengguna yang menjalankan server boleh menulis ke folder itu.
4. Jalankan server dengan PalDefender dimuat lebih dulu. Path-nya harus lengkap:

```sh
LD_PRELOAD="/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so" ./PalServer.sh
```

Dengan systemd, tambahkan ini ke bagian `[Service]` pada unit:

```ini
Environment="LD_PRELOAD=/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so"
```

!!! tip "Docker"
    Jika server dijalankan oleh skrip shell, pakai `exec`. Hanya dengan begitu `docker stop` sampai ke server, dan PalDefender menyimpan dunia sebelum server berakhir.

## Server Windows di Linux {#windows-server-on-linux}

Versi Windows juga berjalan lewat Wine atau Proton. Ikuti langkah-langkah untuk Windows. Penyiapan Wine atau Proton menjadi urusanmu sendiri.

## Apakah sudah berjalan? {#is-it-running}

Konsol memberitahukannya saat server dijalankan:

```text
PalDefender Anti Cheat v2.0.0 loaded!
```

`PalDefender failed to run on this server.` biasanya berarti PalDefender tidak bisa membuat foldernya. Periksa apakah server boleh menulis di sebelah berkas itu. Secara bawaan server lalu berhenti, supaya tidak pernah berjalan tanpa perlindungan.

## Memperbarui {#update}

1. Baca catatan rilis versi baru. Untuk pindah dari versi 1, baca [halaman ini](upgrade.md).
2. Hentikan server dan buat salinan folder `PalDefender`.
3. Ganti berkas-berkasnya dengan yang baru dan jalankan server.

Pembaruan tidak pernah mengubah pengaturan yang kamu buat. Pengaturan baru ditambahkan dengan nilai bawaannya.

## Buang {#remove}

Hentikan server dan hapus `PalDefender.dll` dan `d3d9.dll`, atau keluarkan lagi `LD_PRELOAD`. Folder `PalDefender` berisi pengaturan, ban, dan riwayatmu. Hapus folder itu hanya jika kamu tidak membutuhkannya lagi.
