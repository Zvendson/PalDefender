# การอัญเชิญ

การอัญเชิญคือบอสที่มีตำแหน่ง พลังพิเศษ และรางวัล PalDefender นับว่าใครสร้างความเสียหายเท่าไร แล้วให้สิ่งที่คุณสัญญาไว้แก่นักสู้ที่ทำได้ดีที่สุด

![การอัญเชิญจากไฟล์](../../assets/client/summon.mp4)

## สามขั้นตอน {#steps}

1. สร้าง [เทมเพลต](pal-templates.md) สำหรับบอสใน `PalDefender/Pals/Templates`
2. บันทึกการอัญเชิญใน `PalDefender/Pals/Summons` เช่น ตั้งชื่อว่า `ArenaBoss.json`
3. เริ่มด้วย `/summon ArenaBoss` ที่หน้า *ครีเอทีฟ > การอัญเชิญ* ในหน้าต่าง หรือด้วย [อีเวนต์](events.md)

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

`/getpos` แสดงพิกัดของจุดที่คุณยืนอยู่

## บอส {#boss}

| ฟิลด์ | ค่าเริ่มต้น | สิ่งที่ทำ |
| --- | --- | --- |
| `PalTemplate` | ต้องใส่ | เทมเพลตของบอส ค่า `HP` ในเทมเพลตคือพลังชีวิตของบอส |
| `X`, `Y`, `Z` | ต้องใส่ | ตำแหน่งที่บอสปรากฏ |
| `BossBattleName` | ชื่อพาล | ชื่อของบอสในข้อความ ล็อก และ Discord |
| `Uncapturable` | `false` | ไม่มีใครจับได้ |
| `CapturableAtHealthPercent` | `15` | จับได้เฉพาะเมื่อพลังชีวิตเหลือไม่เกินสัดส่วนนี้ |
| `DisableAI` | `false` | ยืนอยู่กับที่ |
| `SpawnScale` | `1` | ขนาด |
| `DamageTakenMultiplier` | `1` | ได้รับความเสียหายมากแค่ไหน `0.5` คือครึ่งหนึ่ง |
| `DamageDealtMultiplier` | `1` | สร้างความเสียหายมากแค่ไหน |
| `DisableStatuses` | ไม่มี | เอฟเฟกต์ที่ไม่มีผลกับบอส เช่น `Poison`, `Burn`, `Freeze`, `Electrical`, `Stun`, `Sleep` |
| `DisableDamageMeter` | `false` | ไม่นับความเสียหาย แล้ว `Default` จะให้กับทุกคนที่ออนไลน์ |
| `Rewards` | ไม่มี | สิ่งที่ผู้เล่นได้รับ |

## รางวัล {#rewards}

เมื่อบอสตายหรือถูกจับ ผู้เล่นทุกคนที่สร้างความเสียหายจะได้อันดับ PalDefender จะหารางวัลของอันดับนั้น เช่น `"1"` ถ้าไม่มีจะใช้ `"Default"` คนที่ออกไปก่อนหน้านั้นจะไม่ได้อะไร

![การต่อสู้กับบอสเริ่มขึ้น](../../assets/client/boss-battle.mp4)

หนึ่งรายการให้ของได้อย่างเดียวเท่านั้น:

| รายการ | ตัวอย่าง |
| --- | --- |
| ไอเทม | `{ "ItemID": "Money", "Count": 5000 }` |
| ไข่ | `{ "EggID": "PalEgg_Dark_05", "PalTemplate": "RaidReward", "Level": 50 }` |
| ค่าประสบการณ์ | `{ "EXP": 15000 }` |
| แต้มเทคโนโลยี | `{ "TechnologyPoints": 2 }` |
| แต้มเทคโนโลยีโบราณ | `{ "AncientTechnologyPoints": 1 }` |

- ใช้ช่วงแทนตัวเลขได้ด้วย: `{ "Min": 100, "Max": 250 }`
- `"Chance": 30` ให้รายการนั้น 30 ครั้งจาก 100 ครั้ง โดยสุ่มแยกสำหรับผู้เล่นแต่ละคน

## ของรางวัลแบบสุ่ม {#pools}

`Drops` สุ่มแต่ละรายการแยกกัน ส่วน `Pools` ให้รางวัลเลือกจากกลุ่มได้ด้วย:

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

| `Mode` | สิ่งที่ให้ |
| --- | --- |
| `OneOf` | หนึ่งรายการ `Weight` บอกว่าแต่ละรายการมีโอกาสแค่ไหน: 5 ออกบ่อยเป็นห้าเท่าของ 1 |
| `Pick` | จำนวนรายการตาม `Rolls` โดยสุ่มตาม `Weight` ถ้าใส่ `"Unique": false` รายการเดียวกันอาจออกได้มากกว่าหนึ่งครั้ง |
| `All` | ทุกรายการ |
| `Independent` | แต่ละรายการตาม `Chance` ของตัวเอง |

`Chance` ของกลุ่มบอกว่ากลุ่มจะให้ของบ่อยแค่ไหน ถ้าไม่ใส่คือให้ทุกครั้ง แต่ละรายการมี `Unique` ของตัวเองได้ด้วย เช่น สำหรับเงินที่ออกซ้ำได้ในกลุ่มที่อย่างอื่นออกซ้ำไม่ได้

## การตรวจสอบ {#check}

- ลองเทมเพลตก่อน: `/givemepal_j ArenaAnubis`
- ล็อกจะบอกข้อผิดพลาด รวมถึงฟิลด์ที่ไม่มีผลในตำแหน่งที่ใส่ไว้ เช่น `Weight` ใน `Drops`
- `HealthMultiplier` และ `HPMultiplier` ไม่มีแล้ว ให้ตั้ง `HP` ในเทมเพลตแทน
- บอสตายเร็วเกินไปใช่ไหม เพิ่ม `HP` ก่อน แล้วค่อยลด `DamageTakenMultiplier`
