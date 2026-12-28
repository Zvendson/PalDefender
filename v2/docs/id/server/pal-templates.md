# Templat Pal

Templat menggambarkan satu Pal dalam sebuah berkas: spesies, level, skill, Skill Pasif, dan lainnya. Pakai untuk memberi Pal itu, memunculkannya, memasukkannya ke telur, atau sebagai bos sebuah [pemanggilan](summons.md).

!!! tip "Lebih mudah daripada menulis sendiri"
    [paldeck.cc/creator](https://paldeck.cc/creator) membuatkan berkas ini untukmu. Di jendela, dialog *Beri Pal* melakukan hal yang sama tanpa berkas apa pun.

## Cara memakainya {#use}

1. Simpan berkasnya di `PalDefender/Pals/Templates`, misalnya sebagai `ArenaAnubis.json`. Folder di dalamnya juga bisa dipakai.
2. Cobalah: `/givemepal_j ArenaAnubis`
3. Pakailah: `/givepal_j`, `/spawnpal_j`, `/giveegg_j`, sebuah pemanggilan, atau [REST API](../api/index.md).

`/exportpals <player>` menyimpan Pal milik seorang pemain sebagai templat, awal yang bagus untuk templatmu sendiri.

## Contoh kecil {#example}

```json
{
    "PalID": "Anubis",
    "Nickname": "Arena Anubis",
    "Level": 50,
    "PartnerSkillLevel": 1,
    "HP": 3500,
    "SAN": 100,
    "PalSouls": { "Health": 10, "Attack": 10, "Defense": 10, "CraftSpeed": 0 },
    "IVs": { "Health": 80, "AttackMelee": 80, "AttackShot": 80, "Defense": 80 },
    "ActiveSkills": ["SandTornado", "Unique_Anubis_GroundPunch", "RockLance"],
    "Passives": ["Legend", "CraftSpeed_up3"],
    "ExtraWorkSuitabilities": { "Mining": 2 }
}
```

Hanya `PalID` yang wajib. Yang tidak kamu isi memakai nilai bawaan game.

## Semua kolom {#fields}

| Kolom | Artinya |
| --- | --- |
| `PalID` | [Id Pal itu](https://paldeck.cc/pals). Sering berbeda dari namanya. |
| `UniqueNPCID` | Id sebuah NPC, untuk memunculkannya |
| `Nickname` | Nama tersendiri |
| `SkinId` | Sebuah skin. `/getskinids` menampilkan daftarnya. |
| `Gender` | `Male`, `Female`, atau `None` |
| `Level`, `Exp` | Level dan pengalaman |
| `Shiny` | `true` menjadikannya Pal Langka |
| `PartnerSkillLevel` | Level skill partner, minimal 1 |
| `CondensedPals` | Berapa Pal yang sudah dipadatkan ke dalamnya |
| `FriendshipPoints` | Tingkat kepercayaannya |
| `HP`, `SP`, `MP`, `Shield` | HP, stamina, mana, dan perisai. `HP` juga menjadi HP maksimum Pal yang dimunculkan. |
| `Hunger`, `MaxHunger`, `SAN` | Makanan dan kewarasan |
| `CraftSpeed`, `Support` | Kecepatan kerja dan dukungan |
| `PalSouls` | Jiwa: `Health`, `Attack`, `Defense`, `CraftSpeed` |
| `IVs` | Talenta: `Health`, `AttackMelee`, `AttackShot`, `Defense` |
| `ActiveSkills` | [Skill](https://paldeck.cc/skills) yang dipakainya |
| `LearntSkills` | Skill lain yang dikuasainya |
| `Passives` | [Skill Pasif](https://paldeck.cc/passives) miliknya, empat di game biasa |
| `ExtraWorkSuitabilities` | Level kerja tambahan, misalnya `"Mining": 2` |
| `DisableWorkPreferences` | Daftar pekerjaan yang tidak dilakukannya |
| `PhysicalHealth` | `Healthful`, `MinorInjury`, `Severe`, `Dying` |
| `WorkerSick` | `None`, `Cold`, `Sprain`, `Bulimia`, `GastricUlcer`, `Fracture`, `Weakness`, `DepressionSprain`, `DisturbingElement` |

Jenis pekerjaannya adalah `EmitFlame`, `Watering`, `Seeding`, `GenerateElectricity`, `Handcraft`, `Collection`, `Deforest`, `Mining`, `OilExtraction`, `ProductMedicine`, `Cool`, `Transport`, `MonsterFarm`.

## Tidak berfungsi? {#help}

- Berkasnya harus JSON yang valid: tanpa komentar, tanpa koma setelah entri terakhir.
- Periksa id-nya huruf demi huruf.
- Log menyebutkan apa yang salah dengan berkas itu.
