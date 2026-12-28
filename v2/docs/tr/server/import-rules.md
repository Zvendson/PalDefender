# İçe aktarma kuralları

Bu kurallar, oyuncuların küresel Pal Kutusu'ndan sunucunuza hangi Pal'ları getirebileceğini ve bunların ne kadar güçlü olabileceğini belirler.

| `PalDefender/Pals/ImportRules` içindeki dosya | Ne işe yarar |
| --- | --- |
| `Default.json` | Tüm Pal'lar için kurallar |
| `Anubis.json` | Tek bir Pal için kurallar. Dosyanın adı [Pal'ın kimliğidir](https://paldeck.cc/pals). |
| `ExampleDefault.json`, `ExampleOverride.json` | Örnekler. PalDefender bunları okumaz. |

## Bir örnek {#example}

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

Burada Jetragon dışında her şey gelebilir. Fazla güçlü olanlar düşürülür ve iki Pasif Yetenek kaldırılır.

## Tüm alanlar {#fields}

| Alan | Ne yaptığı |
| --- | --- |
| `PalSelectionMode` | `AllowAllExceptBanned`, `BannedPalIDs` dışındakilerin hepsine izin verir. `AllowOnlyListed` yalnızca `AllowedPalIDs` içindekilere izin verir. Yalnızca `Default.json` içinde kullanılır. |
| `AllowedPalIDs`, `BannedPalIDs` | Bunun için listeler. Yalnızca `Default.json` içinde kullanılır. |
| `MaxValueLimitAction` | Sınırların üzerindeki bir Pal'a ne olacağı: `BlockImport` reddeder, `ClampToMaxValues` düşürür. |
| `MaxLevel`, `MaxRank`, `PalSouls`, `IVs` | Sınırlar, en fazla 255 |
| `DisallowedPassives` | İstemediğiniz Pasif Yetenekler |
| `DisallowedPassivesAction` | `BlockImport` Pal'ı reddeder, `RemoveFromPal` Pasif Yetenekleri kaldırır. |
| `ConditionMode` | `RequirePalCaptureCount`, bir oyuncunun bir Pal'ı ancak o türden yeterince yakaladıktan sonra getirmesine izin verir. `None` hiçbir şart koymaz. |
| `RequiredCaptureCount` | Bunun kaç tane olduğu |
| `AllowGenderNone` | Cinsiyeti olmayan Pal'ların gelip gelemeyeceği |
| `BanIfPalIsImpossible` | Var olması mümkün olmayan bir Pal'ı hile sayar |
| `Disabled` | `true` bu kuralları kapatır |

Yeni bir sunucu hiçbir Pal'ı yasaklamaz. Eski bir sürümden kalan dosya, yasakladıklarını korur.
