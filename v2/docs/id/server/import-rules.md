# Aturan impor

Aturan ini menentukan Pal mana yang boleh dibawa pemain ke servermu dari Palbox global, dan seberapa kuat Pal itu boleh.

| Berkas di `PalDefender/Pals/ImportRules` | Kegunaannya |
| --- | --- |
| `Default.json` | Aturan untuk semua Pal |
| `Anubis.json` | Aturan untuk satu Pal. Nama berkasnya adalah [id Pal itu](https://paldeck.cc/pals). |
| `ExampleDefault.json`, `ExampleOverride.json` | Contoh. PalDefender tidak membacanya. |

## Sebuah contoh {#example}

```json
{
    "PalSelectionMode": "AllowAllExceptBanned",
    "BannedPalIDs": ["JetDragon"],
    "MaxValueLimitAction": "ClampToMaxValues",
    "DisallowedPassivesAction": "RemoveFromPal",
    "DisallowedPassives": ["Legend", "Vampire"],
    "MaxLevel": 50,
    "MaxRank": 5,
    "PalSouls": { "Health": 20, "Attack": 20, "Defense": 20, "CraftSpeed": 20 },
    "IVs": { "Health": 100, "AttackMelee": 100, "AttackShot": 100, "Defense": 100 }
}
```

Di sini semua Pal kecuali Jetragon boleh masuk. Yang terlalu kuat diturunkan, dan dua Skill Pasif dilepas.

## Semua kolom {#fields}

| Kolom | Yang dilakukannya |
| --- | --- |
| `PalSelectionMode` | `AllowAllExceptBanned` mengizinkan semua kecuali `BannedPalIDs`. `AllowOnlyListed` hanya mengizinkan `AllowedPalIDs`. Hanya di `Default.json`. |
| `AllowedPalIDs`, `BannedPalIDs` | Daftar untuk aturan itu. Hanya di `Default.json`. |
| `MaxValueLimitAction` | Apa yang terjadi pada Pal yang melebihi batas: `BlockImport` menolaknya, `ClampToMaxValues` menurunkannya. |
| `MaxLevel`, `MaxRank`, `PalSouls`, `IVs` | Batasnya, paling tinggi 255 |
| `DisallowedPassives` | Skill Pasif yang tidak kamu inginkan |
| `DisallowedPassivesAction` | `BlockImport` menolak Pal itu, `RemoveFromPal` melepas Skill Pasifnya. |
| `ConditionMode` | Dengan `RequirePalCaptureCount`, pemain baru boleh membawa Pal setelah cukup banyak menangkap jenisnya. `None` tidak mensyaratkan apa pun. |
| `RequiredCaptureCount` | Berapa jumlahnya |
| `AllowGenderNone` | Apakah Pal tanpa gender boleh masuk |
| `BanIfPalIsImpossible` | Menganggap Pal yang tidak mungkin ada sebagai cheat |
| `Disabled` | `true` mematikan aturan ini |

Server baru tidak melarang Pal apa pun. Berkas dari versi lama tetap melarang yang sudah dilarangnya.
