# Zona dan aturan pemain

**Zona** adalah bagian peta dengan aturannya sendiri. **Aturan pemain** melarang pemain melakukan hal tertentu, di mana saja atau di beberapa zona. Cara termudah untuk membuat keduanya adalah lewat jendela. Berkasnya untuk yang suka mengedit sendiri.

## Zona {#zones}

![Sebuah zona dan aturannya](../../assets/client/zones.png)

| Aturan | Yang dilakukannya |
| --- | --- |
| *Tidak ada yang bisa membangun* | Yang sudah berdiri di sana tetap ada. |
| *Lindungi bangunan milik orang lain* | Pemain tidak bisa merusak bangunan Guild lain. |
| PvP | Sama seperti di bagian lain server, dilarang di sini, atau hanya boleh di sini. Ini hanya berpengaruh di server yang PvP-nya menyala. |
| Siapa yang boleh masuk | Tidak seorang pun, atau hanya pemain dengan level tertentu. Yang lain diperingatkan, lalu kehilangan HP atau dikeluarkan dengan teleport. |
| Pesan | Apa yang dibaca pemain saat masuk dan keluar. |

Cara menggambarnya ada di halaman tentang [peta](../client/map.md#zones). Sebuah server punya paling banyak 100 zona. Pemain di dungeon dan pertarungan arena dikecualikan.

Beberapa ide:

- **Tempat spawn yang aman**: tidak ada yang bisa membangun, PvP dilarang.
- **Arena**: PvP hanya di sini.
- **Tempat untuk pemula**: hanya sampai level 20.
- **Area event tertutup**: tertutup sampai kamu mematikan zonanya.

??? note "Berkas Zones.json"
    PalDefender membacanya lagi dalam beberapa detik setelah ada perubahan. Koordinatnya sama dengan koordinat peta di game. Area bersudut memakai `"Corners": [[x, y], [x, y], [x, y]]`, bukan `Center` dan `Radius`.

    ```json
    {
      "Zones": [
        {
          "Zone": 1,
          "Name": "Spawn",
          "Enabled": true,
          "Color": 0,
          "Center": [120, -340],
          "Radius": 60,
          "Rules": {
            "NoBuilding": true,
            "NoRaiding": false,
            "Pvp": "Forbidden",
            "Closed": false,
            "MinLevel": 0,
            "MaxLevel": 20,
            "Penalty": "Damage",
            "Percent": 5,
            "EverySeconds": 2,
            "GraceSeconds": 5,
            "EnterText": "Welcome!",
            "LeaveText": ""
          }
        }
      ]
    }
    ```

    - `Pvp` adalah `AsServer`, `Forbidden`, atau `OnlyHere`.
    - `Penalty` adalah `Damage` (mengurangi HP sebanyak `Percent` setiap `EverySeconds`), `SendOut` (mengeluarkan pemain dengan teleport), atau `Warn`. Hukuman dimulai setelah `GraceSeconds`.

## Aturan pemain {#player-rules}

![Aturan tentang senjata](../../assets/client/player-rules.png)

Sebuah aturan melarang salah satu dari ini:

| Apa | Perlu diketahui |
| --- | --- |
| Bangunan | Yang sudah dibangun pemain sebelumnya tetap ada. |
| Mempelajari Teknologi | Jika kamu mau, pemain juga kehilangan yang sudah dipelajari sebelumnya. Itu tidak kembali saat aturannya dihapus. |
| Bertarung dengan senjata | Senjatanya masih bisa ditembakkan, tetapi tidak menghasilkan damage. |
| Menyembelih Pal | |
| Mengubah nama mereka sendiri | |
| Mengganti nama Pal | |

Untuk tiga yang pertama, kamu memilih bendanya dari daftar, atau melarang semuanya. Aturan bisa berlaku hanya di beberapa zona, kecuali untuk teknologi dan nama. Aturan juga bisa mengecualikan peran: buat peran tanpa izin apa pun, hanya supaya beberapa pemain boleh melakukan lebih dari yang lain.

??? note "Berkas PlayerRules.json"
    ```json
    {
      "Rules": [
        {
          "Rule": 1,
          "Name": "No rockets at the market",
          "Enabled": true,
          "Forbids": "Attack",
          "Everything": false,
          "Things": ["Launcher*", "SkyGrenadeLauncher*"],
          "Zones": [1],
          "ExceptRoles": ["Sheriff"]
        }
      ]
    }
    ```

    - `Forbids` adalah `Build`, `Learn`, `Attack`, `Butcher`, `Rename`, atau `RenamePals`.
    - `Things` berisi id, dan `*` mewakili huruf apa pun. Senjata punya satu id untuk tiap kualitasnya.
    - `Zones` berisi nomor zona. Kosong berarti di mana saja.
    - `"AlsoLearned": true` juga mencabut teknologi yang sudah dipelajari pemain sebelumnya. Aturan seperti itu harus menyebutkan teknologinya.

## Aturan dan admin {#bypass}

Aturan juga berlaku untuk admin. Dengan `Zones.Bypass` atau `Rules.Bypass`, admin bisa mematikannya untuk diri sendiri dengan `/bypass` di obrolan, dan menyalakannya lagi dengan cara yang sama. Setiap kali admin bergabung, bypass kembali mati.
