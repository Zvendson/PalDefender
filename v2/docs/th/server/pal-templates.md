# เทมเพลตพาล

เทมเพลตอธิบายพาลหนึ่งตัวในไฟล์เดียว: สายพันธุ์ เลเวล สกิล สกิลติดตัว และอื่น ๆ ใช้เพื่อให้พาล เสก ใส่ลงในไข่ หรือเป็นบอสของ [การอัญเชิญ](summons.md)

!!! tip "ง่ายกว่าเขียนเอง"
    [paldeck.cc/creator](https://paldeck.cc/creator) สร้างไฟล์เหล่านี้ให้คุณ ส่วนในหน้าต่าง *ให้พาล* ทำแบบเดียวกันได้โดยไม่ต้องใช้ไฟล์

## วิธีใช้ {#use}

1. บันทึกไฟล์ใน `PalDefender/Pals/Templates` เช่น ตั้งชื่อว่า `ArenaAnubis.json` จะใช้โฟลเดอร์ย่อยข้างในก็ได้
2. ทดลอง: `/givemepal_j ArenaAnubis`
3. ใช้งาน: `/givepal_j`, `/spawnpal_j`, `/giveegg_j` การอัญเชิญ หรือ [REST API](../api/index.md)

`/exportpals <player>` บันทึกพาลของผู้เล่นเป็นเทมเพลต ใช้เป็นจุดเริ่มต้นที่ดีสำหรับเทมเพลตของคุณเอง

## ตัวอย่างสั้น ๆ {#example}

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

ต้องมีแค่ `PalID` สิ่งที่คุณไม่ใส่จะใช้ค่าเริ่มต้นของเกม

## ฟิลด์ทั้งหมด {#fields}

| ฟิลด์ | คืออะไร |
| --- | --- |
| `PalID` | [id ของพาล](https://paldeck.cc/pals) ซึ่งมักไม่ตรงกับชื่อ |
| `UniqueNPCID` | id ของ NPC สำหรับเสก NPC |
| `Nickname` | ชื่อเฉพาะของมัน |
| `SkinId` | สกิน `/getskinids` แสดงรายการสกิน |
| `Gender` | `Male`, `Female` หรือ `None` |
| `Level`, `Exp` | เลเวลและค่าประสบการณ์ |
| `Shiny` | `true` ทำให้เป็นพาลหายาก |
| `PartnerSkillLevel` | เลเวลของสกิลพาร์ตเนอร์ อย่างน้อย 1 |
| `CondensedPals` | จำนวน พาลที่ถูกใช้ควบแน่นรวมเข้ากับตัวนี้ |
| `FriendshipPoints` | ค่าความเชื่อใจ |
| `HP`, `SP`, `MP`, `Shield` | พลังชีวิต สตามินา มานา และโล่ `HP` ยังเป็นพลังชีวิตสูงสุดของพาลที่เสกขึ้นมาด้วย |
| `Hunger`, `MaxHunger`, `SAN` | ความอิ่มและค่าสติ |
| `CraftSpeed`, `Support` | ความเร็วในการทำงานและการสนับสนุน |
| `PalSouls` | โซล: `Health`, `Attack`, `Defense`, `CraftSpeed` |
| `IVs` | พรสวรรค์: `Health`, `AttackMelee`, `AttackShot`, `Defense` |
| `ActiveSkills` | [สกิล](https://paldeck.cc/skills) ที่ใช้อยู่ |
| `LearntSkills` | สกิลอื่นที่เรียนรู้แล้ว |
| `Passives` | [สกิลติดตัว](https://paldeck.cc/passives) ในเกมปกติมีได้สี่อย่าง |
| `ExtraWorkSuitabilities` | เลเวลงานเพิ่มเติม เช่น `"Mining": 2` |
| `DisableWorkPreferences` | รายการงานที่ Pal ตัวนี้ไม่ทำ |
| `PhysicalHealth` | `Healthful`, `MinorInjury`, `Severe`, `Dying` |
| `WorkerSick` | `None`, `Cold`, `Sprain`, `Bulimia`, `GastricUlcer`, `Fracture`, `Weakness`, `DepressionSprain`, `DisturbingElement` |

ชนิดของงานคือ `EmitFlame`, `Watering`, `Seeding`, `GenerateElectricity`, `Handcraft`, `Collection`, `Deforest`, `Mining`, `OilExtraction`, `ProductMedicine`, `Cool`, `Transport`, `MonsterFarm`

## ใช้ไม่ได้ใช่ไหม {#help}

- ไฟล์ต้องเป็น JSON ที่ถูกต้อง: ไม่มีคอมเมนต์ และไม่มีจุลภาคหลังรายการสุดท้าย
- ตรวจสอบ id ทีละตัวอักษร
- ล็อกจะบอกว่าไฟล์ผิดตรงไหน
