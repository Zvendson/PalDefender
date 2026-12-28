# Pemanggilan

Pemanggilan adalah bos dengan tempat, kekuatan khusus, dan hadiah. PalDefender menghitung siapa menghasilkan berapa damage, dan memberi petarung terbaik apa yang kamu janjikan.

![Pemanggilan dari sebuah berkas](../../assets/client/summon.mp4)

## Dalam tiga langkah {#steps}

1. Buat [templat](pal-templates.md) untuk bosnya di `PalDefender/Pals/Templates`.
2. Simpan pemanggilannya di `PalDefender/Pals/Summons`, misalnya sebagai `ArenaBoss.json`.
3. Mulai dengan `/summon ArenaBoss`, di halaman *Kreatif > Pemanggilan* di jendela, atau lewat [event](events.md).

```json
{
    "PalTemplate": "ArenaAnubis",
    "BossBattleName": "Arena Anubis",
    "X": 230,
    "Y": -486,
    "Z": 4097,
    "SpawnScale": 1.5,
    "DamageTakenMultiplier": 0.75,
    "DisableStatuses": ["Poison", "Burn", "Freeze"],
    "Rewards": {
        "1": { "Drops": [ { "ItemID": "Money", "Count": 50000 }, { "AncientTechnologyPoints": 3 } ] },
        "2": { "Drops": [ { "EXP": { "Min": 10000, "Max": 20000 } } ] },
        "Default": { "Drops": [ { "ItemID": "Money", "Count": 1000, "Chance": 75 } ] }
    }
}
```

`/getpos` menampilkan koordinat tempatmu berdiri.

## Bosnya {#boss}

| Kolom | Bawaan | Yang dilakukannya |
| --- | --- | --- |
| `PalTemplate` | wajib | Templat bosnya. `HP` di dalamnya adalah HP bos. |
| `X`, `Y`, `Z` | wajib | Tempat bos muncul |
| `BossBattleName` | Pal itu | Namanya di pesan, log, dan Discord |
| `Uncapturable` | `false` | Tidak ada yang bisa menangkapnya. |
| `CapturableAtHealthPercent` | `15` | Bos hanya bisa ditangkap saat HP-nya tinggal sebesar bagian ini atau kurang. |
| `DisableAI` | `false` | Bos diam di tempat. |
| `SpawnScale` | `1` | Ukurannya |
| `DamageTakenMultiplier` | `1` | Seberapa besar damage yang diterimanya. `0.5` berarti setengah. |
| `DamageDealtMultiplier` | `1` | Seberapa besar damage yang diberikannya |
| `DisableStatuses` | tidak ada | Efek yang tidak mempan padanya, misalnya `Poison`, `Burn`, `Freeze`, `Electrical`, `Stun`, `Sleep` |
| `DisableDamageMeter` | `false` | Tidak menghitung damage. `Default` lalu diberikan kepada semua yang online. |
| `Rewards` | tidak ada | Apa yang didapat pemain |

## Hadiah {#rewards}

Saat bos mati atau tertangkap, setiap pemain yang memberikan damage mendapat peringkat. PalDefender mencari hadiah untuk peringkat itu, misalnya `"1"`, dan jika tidak ada memakai `"Default"`. Yang sudah keluar saat itu tidak mendapat apa pun.

![Pertarungan bos dimulai](../../assets/client/boss-battle.mp4)

Satu entri memberikan tepat satu hal:

| Entri | Contoh |
| --- | --- |
| Item | `{ "ItemID": "Money", "Count": 5000 }` |
| Telur | `{ "EggID": "PalEgg_Dark_05", "PalTemplate": "RaidReward", "Level": 50 }` |
| Pengalaman | `{ "EXP": 15000 }` |
| Poin Teknologi | `{ "TechnologyPoints": 2 }` |
| Poin Teknologi Kuno | `{ "AncientTechnologyPoints": 1 }` |

- Sebagai ganti angka, rentang juga bisa dipakai: `{ "Min": 100, "Max": 250 }`.
- `"Chance": 30` memberikan entri itu dalam 30 dari 100 kasus, diundi untuk tiap pemain.

## Hadiah acak {#pools}

`Drops` mengundi setiap entri secara terpisah. Dengan `Pools`, hadiah juga bisa dipilih dari sebuah kelompok:

```json
"1": {
    "Drops": [ { "ItemID": "Money", "Count": 10000 } ],
    "Pools": [
        {
            "Mode": "OneOf",
            "Chance": 35,
            "Entries": [
                { "ItemID": "AncientArmor", "Weight": 5 },
                { "ItemID": "AncientHelmet", "Weight": 5 },
                { "EggID": "PalEgg_Dark_05", "PalTemplate": "RaidReward", "Weight": 1 }
            ]
        },
        {
            "Mode": "Pick",
            "Rolls": 2,
            "Unique": false,
            "Entries": [
                { "ItemID": "Money", "Count": 5000, "Weight": 3 },
                { "ItemID": "AssaultRifleBullet", "Count": 100, "Weight": 1 }
            ]
        }
    ]
}
```

| `Mode` | Yang diberikan |
| --- | --- |
| `OneOf` | Satu entri. `Weight` menentukan seberapa besar peluang masing-masing: 5 muncul lima kali lebih sering daripada 1. |
| `Pick` | Entri sebanyak `Rolls`, menurut `Weight`. Dengan `"Unique": false`, satu entri boleh muncul lebih dari sekali. |
| `All` | Setiap entri |
| `Independent` | Setiap entri menurut `Chance` masing-masing |

`Chance` milik kelompok menentukan seberapa sering kelompok itu memberi sesuatu. Tanpa itu, selalu. Sebuah entri juga bisa punya `Unique` sendiri, misalnya untuk uang yang boleh muncul dua kali di kelompok yang isi lainnya hanya boleh sekali.

## Memeriksanya {#check}

- Coba templatnya dulu: `/givemepal_j ArenaAnubis`
- Log menyebutkan kesalahan, dan juga kolom yang tidak berpengaruh di tempatnya, misalnya `Weight` di dalam `Drops`.
- `HealthMultiplier` dan `HPMultiplier` sudah tidak ada. Atur `HP` di templat.
- Bosnya terlalu cepat kalah? Naikkan `HP` dulu, lalu turunkan `DamageTakenMultiplier`.
