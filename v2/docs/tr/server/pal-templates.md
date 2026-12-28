# Pal şablonları

Şablon, bir Pal'ı bir dosyada tanımlar: türü, seviyesi, becerileri, Pasif Yetenekleri ve daha fazlası. Onu vermek, çağırmak, bir yumurtaya koymak veya bir [çağrının](summons.md) bossu yapmak için kullanın.

!!! tip "Elle yazmaktan daha kolay"
    [paldeck.cc/creator](https://paldeck.cc/creator) bu dosyaları sizin için hazırlar. Penceredeki *Pal ver* ise aynısını hiç dosya olmadan yapar.

## Nasıl kullanılır {#use}

1. Dosyayı `PalDefender/Pals/Templates` içine kaydedin, örneğin `ArenaAnubis.json` olarak. İçindeki klasörler de çalışır.
2. Deneyin: `/givemepal_j ArenaAnubis`
3. Kullanın: `/givepal_j`, `/spawnpal_j`, `/giveegg_j`, bir çağrı veya [REST API](../api/index.md).

`/exportpals <player>`, bir oyuncunun Pal'larını şablon olarak kaydeder; kendi şablonlarınız için iyi bir başlangıçtır.

## Küçük bir örnek {#example}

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

Yalnızca `PalID` zorunludur. Yazmadığınız her şey oyunun varsayılan değerini alır.

## Tüm alanlar {#fields}

| Alan | Ne olduğu |
| --- | --- |
| `PalID` | [Pal'ın kimliği](https://paldeck.cc/pals). Çoğu zaman adından farklıdır. |
| `UniqueNPCID` | NPC çağırmak için NPC'nin kimliği |
| `Nickname` | Kendine ait bir ad |
| `SkinId` | Bir görünüm. `/getskinids` hepsini listeler. |
| `Gender` | `Male`, `Female` veya `None` |
| `Level`, `Exp` | Seviye ve deneyim |
| `Shiny` | `true`, Pal'ı Şanslı yapar |
| `PartnerSkillLevel` | Ortak becerisinin seviyesi, en az 1 |
| `CondensedPals` | İçine kaç Pal'ın yoğunlaştırıldığı |
| `FriendshipPoints` | Güveni |
| `HP`, `SP`, `MP`, `Shield` | Can, dayanıklılık, mana ve kalkan. `HP`, çağrılan bir Pal'ın azami canıdır da. |
| `Hunger`, `MaxHunger`, `SAN` | Tokluk ve akıl sağlığı |
| `CraftSpeed`, `Support` | Çalışma hızı ve destek |
| `PalSouls` | Pal Ruhları: `Health`, `Attack`, `Defense`, `CraftSpeed` |
| `IVs` | Potansiyel: `Health`, `AttackMelee`, `AttackShot`, `Defense` |
| `ActiveSkills` | Kullandığı [beceriler](https://paldeck.cc/skills) |
| `LearntSkills` | Bildiği diğer beceriler |
| `Passives` | [Pasif Yetenekleri](https://paldeck.cc/passives), normal oyunda dört tane |
| `ExtraWorkSuitabilities` | Ek çalışma seviyeleri, örneğin `"Mining": 2` |
| `DisableWorkPreferences` | Yapmadığı işlerin listesi |
| `PhysicalHealth` | `Healthful`, `MinorInjury`, `Severe`, `Dying` |
| `WorkerSick` | `None`, `Cold`, `Sprain`, `Bulimia`, `GastricUlcer`, `Fracture`, `Weakness`, `DepressionSprain`, `DisturbingElement` |

İş türleri şunlardır: `EmitFlame`, `Watering`, `Seeding`, `GenerateElectricity`, `Handcraft`, `Collection`, `Deforest`, `Mining`, `OilExtraction`, `ProductMedicine`, `Cool`, `Transport`, `MonsterFarm`.

## Çalışmıyor mu? {#help}

- Dosya geçerli JSON olmalıdır: yorum olmamalı, son kayıttan sonra virgül bulunmamalıdır.
- Kimlikleri harf harf kontrol edin.
- Dosyada neyin yanlış olduğu günlükte yazar.
