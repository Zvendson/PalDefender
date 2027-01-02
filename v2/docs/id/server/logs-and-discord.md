# Log, riwayat, dan Discord

## Berkas log {#logs}

PalDefender menulis ke `PalDefender/Logs`. [Pengaturan](settings.md#logs) yang diawali `log` menentukan apa saja. Serangan terhadap Pal hasil pemanggilan dicatat di `Logs/SummonDamage`.

## Riwayat {#history}

Riwayat menyimpan apa yang dilakukan pemain: bergabung, obrolan, perintah, penangkapan, pembuatan item, pembangunan, kematian, perdagangan, dan apa yang dilakukan admin. Bacalah di halaman *Riwayat* di jendela. Datanya ada di `PalDefender/History.db`, sebuah database SQLite.

![Riwayat satu pemain](../../assets/client/history.png)

| Pengaturan | Yang dilakukannya |
| --- | --- |
| `keepHistory` | Menyimpan riwayat. |
| `keepHistoryDays` | Berapa hari. `0` berarti selamanya. |
| `recordPositions` | Juga menyimpan di mana pemain berada, untuk jejak dan peta panas. |
| `keepPositionsDays` | Berapa hari data itu disimpan. 32 pemain yang bergerak sepanjang hari memakan sekitar 6 MB per hari. |

Kata sandi dihilangkan dari perintah sebelum perintah itu ditulis.

## Discord {#discord}

PalDefender bisa menulis ke kanal di Discord-mu.

1. Di Discord, buka pengaturan kanal, lalu *Integrations* (Integrasi) dan *Webhooks* (Webhook), dan buat yang baru.
2. Salin alamatnya.
3. Taruh di `PalWebhooks` dalam `Config.json`, atau di *Pengaturan server > Webhook Discord* di jendela.

```json
"PalWebhooks": {
    "webhookURL_Chat": "https://discord.com/api/webhooks/...",
    "webhookURL_AntiCheats": "https://discord.com/api/webhooks/..."
}
```

| Webhook | Yang dibutuhkan |
| --- | --- |
| `webhookURL_Deaths` | `announcePlayerDeaths` atau `logPlayerDeaths` |
| `webhookURL_JoinLeave` | `announceConnections` |
| `webhookURL_Oilrig` | `announceOpenOilrigBoxes`, `announceHelicopterKills` |

[Yang lain](settings.md#webhooks) tidak membutuhkan apa-apa lagi. Tidak ada yang sampai? Log menyebutkan kenapa Discord menolak sebuah pesan.

!!! warning "Perlakukan alamat ini seperti kata sandi"
    Siapa pun yang memilikinya bisa menulis ke kanalmu. Jendela tidak pernah menampilkannya, hanya apakah sudah diatur.

## Saat server crash {#crashes}

PalDefender menulis sebuah folder ke `PalDefender/Crashes` dengan `Report.txt`: apa yang crash, versinya, mod yang dimuat, dan baris-baris terakhir log. Id pemain, alamat IP, dan kata sandi tidak disertakan.

Untuk mendapat bantuan, kirim `Report.txt` di [Discord](https://discord.gg/bdTxPbwSEW) atau [GitHub](https://github.com/Zvendson/PalDefender/issues). `Dump.dmp` adalah sebagian isi memori server. Kirim hanya kepada orang yang kamu percaya.
