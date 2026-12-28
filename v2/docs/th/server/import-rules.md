# กฎการนำเข้า

กฎเหล่านี้กำหนดว่าผู้เล่นนำพาลตัวใดจากกล่องพาลส่วนกลางมายังเซิร์ฟเวอร์ของคุณได้ และพาลเหล่านั้นแข็งแกร่งได้แค่ไหน

| ไฟล์ใน `PalDefender/Pals/ImportRules` | ใช้ทำอะไร |
| --- | --- |
| `Default.json` | กฎสำหรับพาล ทุกตัว |
| `Anubis.json` | กฎสำหรับพาลหนึ่งชนิด ชื่อไฟล์คือ [id ของพาล](https://paldeck.cc/pals) |
| `ExampleDefault.json`, `ExampleOverride.json` | ตัวอย่าง PalDefender ไม่อ่านไฟล์เหล่านี้ |

## ตัวอย่าง {#example}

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

ในตัวอย่างนี้ นำเข้าได้ทุกตัวยกเว้น Jetragon ค่าที่แรงเกินไปจะถูกลดลง และสกิลติดตัวสองอย่างจะถูกเอาออก

## ฟิลด์ทั้งหมด {#fields}

| ฟิลด์ | สิ่งที่ทำ |
| --- | --- |
| `PalSelectionMode` | `AllowAllExceptBanned` อนุญาตทั้งหมดยกเว้น `BannedPalIDs` ส่วน `AllowOnlyListed` อนุญาตเฉพาะ `AllowedPalIDs` ใช้ได้เฉพาะใน `Default.json` |
| `AllowedPalIDs`, `BannedPalIDs` | รายการสำหรับโหมดนี้ ใช้ได้เฉพาะใน `Default.json` |
| `MaxValueLimitAction` | สิ่งที่เกิดกับพาลที่เกินขีดจำกัด: `BlockImport` ปฏิเสธ ส่วน `ClampToMaxValues` ลดค่าลง |
| `MaxLevel`, `MaxRank`, `PalSouls`, `IVs` | ขีดจำกัด สูงสุด 255 |
| `DisallowedPassives` | สกิลติดตัวที่คุณไม่ต้องการ |
| `DisallowedPassivesAction` | `BlockImport` ปฏิเสธพาลตัวนั้น ส่วน `RemoveFromPal` เอาสกิลติดตัวออก |
| `ConditionMode` | `RequirePalCaptureCount` ให้ผู้เล่นนำพาลเข้ามาได้หลังจากจับชนิดเดียวกันครบจำนวนแล้วเท่านั้น `None` ไม่กำหนดเงื่อนไข |
| `RequiredCaptureCount` | ต้องจับกี่ตัว |
| `AllowGenderNone` | พาลที่ไม่มีเพศเข้ามาได้หรือไม่ |
| `BanIfPalIsImpossible` | ถือว่าพาลที่ไม่มีทางมีอยู่จริงเป็นการโกง |
| `Disabled` | `true` ปิดกฎเหล่านี้ |

เซิร์ฟเวอร์ใหม่ไม่แบนพาลตัวใด ไฟล์จากเวอร์ชันเก่าจะยังแบนตามที่ตั้งไว้เดิม
