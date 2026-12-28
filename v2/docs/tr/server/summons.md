# Çağrılar

Çağrı; yeri, özel güçleri ve ödülleri olan bir bosstur. PalDefender kimin ne kadar hasar verdiğini sayar ve en iyi savaşçılara vaat ettiğiniz ödülleri verir.

![Dosyadan bir çağrı](../../assets/client/summon.mp4)

## Üç adımda {#steps}

1. `PalDefender/Pals/Templates` içinde boss için bir [şablon](pal-templates.md) oluşturun.
2. Çağrıyı `PalDefender/Pals/Summons` içine kaydedin, örneğin `ArenaBoss.json` olarak.
3. Onu `/summon ArenaBoss` ile, pencerenin *Yaratıcı > Çağrılar* sayfasından veya bir [etkinlikle](events.md) başlatın.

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

`/getpos`, durduğunuz yerin koordinatlarını gösterir.

## Boss {#boss}

| Alan | Varsayılan | Ne yaptığı |
| --- | --- | --- |
| `PalTemplate` | zorunlu | Bossun şablonu. İçindeki `HP`, bossun canıdır. |
| `X`, `Y`, `Z` | zorunlu | Nerede belirdiği |
| `BossBattleName` | Pal | Mesajlardaki, günlükteki ve Discord'daki adı |
| `Uncapturable` | `false` | Kimse onu yakalayamaz. |
| `CapturableAtHealthPercent` | `15` | Yalnızca canı bu orana veya altına düştüğünde yakalanabilir. |
| `DisableAI` | `false` | Yerinde durur. |
| `SpawnScale` | `1` | Boyutu |
| `DamageTakenMultiplier` | `1` | Ne kadar hasar aldığı. `0.5` yarısı demektir. |
| `DamageDealtMultiplier` | `1` | Ne kadar hasar verdiği |
| `DisableStatuses` | yok | Üzerinde işe yaramayan etkiler, örneğin `Poison`, `Burn`, `Freeze`, `Electrical`, `Stun`, `Sleep` |
| `DisableDamageMeter` | `false` | Hasarı saymaz. `Default` o zaman çevrimiçi herkese verilir. |
| `Rewards` | yok | Oyuncuların aldıkları |

## Ödüller {#rewards}

Boss öldüğünde veya yakalandığında, hasar veren her oyuncu bir sıra alır. PalDefender o sıranın ödülünü arar, örneğin `"1"`; yoksa `"Default"` değerini kullanır. O ana kadar ayrılmış olanlar hiçbir şey almaz.

![Bir boss savaşı başlıyor](../../assets/client/boss-battle.mp4)

Bir kayıt tam olarak tek bir şey verir:

| Kayıt | Örnek |
| --- | --- |
| Eşya | `{ "ItemID": "Money", "Count": 5000 }` |
| Yumurta | `{ "EggID": "PalEgg_Dark_05", "PalTemplate": "RaidReward", "Level": 50 }` |
| Deneyim | `{ "EXP": 15000 }` |
| Teknoloji Puanları | `{ "TechnologyPoints": 2 }` |
| Antik teknoloji puanı | `{ "AncientTechnologyPoints": 1 }` |

- Sayı yerine bir aralık da yazılabilir: `{ "Min": 100, "Max": 250 }`.
- `"Chance": 30`, kaydı 100 durumun 30'unda verir; her oyuncu için ayrı zar atılır.

## Şansa bağlı ganimet {#pools}

`Drops`, her kayıt için ayrı ayrı zar atar. `Pools` ile bir ödül bir gruptan da seçilebilir:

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

| `Mode` | Ne verir |
| --- | --- |
| `OneOf` | Tek bir kayıt. `Weight` her birinin ne kadar olası olduğunu söyler: 5, 1'den beş kat daha sık çıkar. |
| `Pick` | `Weight` değerine göre `Rolls` kadar kayıt. `"Unique": false` ile aynı kayıt birden fazla çıkabilir. |
| `All` | Her kayıt |
| `Independent` | Her kayıt kendi `Chance` değerine göre |

Grubun `Chance` değeri, grubun ne sıklıkla bir şey verdiğini belirler. Yazılmazsa her zaman verir. Bir kaydın kendi `Unique` değeri de olabilir; örneğin başka hiçbir şeyin iki kez çıkmadığı bir grupta iki kez çıkabilen para için.

## Kontrol etme {#check}

- Önce şablonu deneyin: `/givemepal_j ArenaAnubis`
- Günlük, hataları ve bulundukları yerde işe yaramayan alanları da yazar, örneğin `Drops` içindeki `Weight`.
- `HealthMultiplier` ve `HPMultiplier` artık yok. Canı şablondaki `HP` ile ayarlayın.
- Boss çok mu çabuk yeniliyor? Önce `HP` değerini yükseltin, ardından `DamageTakenMultiplier` değerini düşürün.
