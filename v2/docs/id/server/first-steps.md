# Langkah pertama

PalDefender melindungi servermu sejak pertama kali dijalankan. Langkah-langkah ini butuh sekitar sepuluh menit dan memberimu kendali atasnya.

## 1. Jadilah pemilik {#1-become-the-owner}

Selama server belum punya pemilik, kata sandi sekali pakai ditampilkan di konsol setiap kali server dijalankan:

```text
[AdminClient] This server has no owner yet. To become the owner, join it with the PalDefender Client, press Insert
[AdminClient] and enter this one-time password: XXXX-XXXX-XXXX-XXXX
```

Kata sandinya juga ada di berkas `PalDefender/AdminClientOwnerPassword.txt`.

1. [Pasang PalDefender Client](../client/installation.md) di game-mu.
2. Bergabunglah ke servermu lalu tekan `Insert`.
3. Masukkan kata sandinya. Sekarang kamu pemiliknya, dan sejak itu kamu otomatis masuk saat bergabung.

!!! warning "Rahasiakan"
    Siapa pun yang pertama memasukkan kata sandi ini menjadi pemilik. Setelah dipakai, kata sandinya tidak berlaku lagi. Sampai saat itu, kata sandi baru dibuat setiap kali server dijalankan.

Tidak ingin memakai jendela? Masuk dengan `/AdminPassword` bawaan game dan pakai [perintah](commands.md) di obrolan. Tambahkan dulu alamat IP-mu ke `adminIPs`, lihat langkah berikutnya.

## 2. Lihat pengaturannya {#2-look-at-the-settings}

Buka *Pengaturan server* di jendela, atau `PalDefender/Config.json` di editor. Lihat dulu yang berikut ini:

| Pengaturan | Alasan |
| --- | --- |
| `language` | Bahasa yang dipakai PalDefender untuk berbicara dengan pemainmu |
| `MOTD` | Apa yang dibaca pemain saat bergabung |
| `shouldKickCheaters`, `shouldBanCheaters` | Apa yang terjadi pada pemain curang |
| `useWhitelist` | Apakah hanya pemain di dalam daftar yang boleh bergabung |
| `adminIPs`, `useAdminWhitelist` | Dari alamat IP mana kata sandi admin bawaan game berlaku |
| `PalWebhooks` | Tempat Discord-mu ikut membaca |

Jendela langsung menyimpan perubahan. Setelah mengubah berkasnya, tulis `/reloadcfg`.

![Pengaturan server di jendela](../../assets/client/server-settings.png)

## 3. Ajak stafmu {#3-bring-in-your-staff}

Di halaman *Admin*, *Undang seseorang* membuat kata sandi sekali pakai untuk sebuah peran. Moderator dan viewer punya peran masing-masing, dan kamu bisa mengubahnya atau membuat yang baru. Lihat [peran](roles.md).

## 4. Bentuk duniamu {#4-shape-your-world}

- Lindungi tempat spawn atau pasar dengan sebuah [zona](zones-and-rules.md).
- Larang senjata, bangunan, atau teknologi dengan [aturan pemain](zones-and-rules.md#player-rules).
- Rencanakan bos untuk akhir pekan dengan [event](events.md).
- Kabari Discord tentang apa yang terjadi dengan [webhook](logs-and-discord.md#discord).

## 5. Ketahui cara mengembalikan sesuatu {#5-know-how-to-go-back}

- Apa yang diberikan dan dihapus admin bisa [diurungkan](../client/moderation.md#undo).
- Markas yang dihancurkan admin bisa [dikembalikan](bases.md).
- PalDefender tidak menggantikan cadangan duniamu. Tetap simpan cadangan dari game atau host-mu.
