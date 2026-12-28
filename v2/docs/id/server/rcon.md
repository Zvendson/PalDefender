# RCON

PalDefender menambahkan [perintahnya](commands.md) ke RCON milik game. Program RCON apa pun bisa dipakai.

## Menyalakannya {#turn-it-on}

RCON adalah bagian dari Palworld sendiri. Di `PalWorldSettings.ini`, atur `RCONEnabled=True`, tentukan `AdminPassword`, lalu mulai ulang server. Port-nya `25575` kecuali kamu mengubah `RCONPort`.

!!! danger "Jangan pernah membuka port RCON ke internet"
    RCON tidak terenkripsi, dan siapa pun yang tahu kata sandinya boleh melakukan segalanya. Pakai di mesin itu sendiri, di jaringan rumahmu, atau lewat VPN.

## Memakainya {#use-it}

- Kirim perintah tanpa garis miring: `kick steam_76561190000000000 "Spamming"`
- `getrconcmds` menampilkan daftar semua perintah dan berapa kata yang dibutuhkan masing-masing.
- Setiap perintah mengirim tepat satu jawaban. `version` dan beberapa lainnya menjawab dalam JSON.
- RCON boleh melakukan segalanya. Peran hanya berlaku di obrolan, jendela, dan REST API.

## Huruf yang sampai dalam keadaan rusak {#base64}

Beberapa program RCON merusak huruf seperti `ä`, `я`, atau `漢`. Kirim perintah seperti itu sebagai Base64. PalDefender mengenalinya dengan sendirinya dan juga menjawab dalam Base64. Perintah biasa tetap berfungsi pada saat yang sama.

`RCONbase64` hampir tidak pernah dibutuhkan: ini untuk program yang mengirim teks sangat pendek dalam Base64 yang bukan perintah.

## Lebih baik: REST API {#better-the-rest-api}

Untuk alatmu sendiri, [REST API](../api/index.md) adalah pilihan yang lebih baik. Ada token untuk tiap program, izin, dan jawaban yang bisa dibaca program.
